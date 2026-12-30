#!/usr/bin/env python3
# File: overnight/clitic_entity_ablation.py
"""Clitic-entity tokenizer ablation: roen tokenizers trained on the same data, compared by the
proxy LM they produce.

Any number of arms, the first one being the baseline. An arm whose tokenizer directory holds
entities.json is used through roen's clitic EntityTokenizer, which replaces each clitic cluster
(s-a, l-am, într-o, ...) with one invariant unit plus small marker units (lossless; see
roen_tokenizer/clitics.py in the roen repository). Each arm trains the same iso-architecture proxy
LM; evaluation is in bits per byte on the same normalized text, so the arms are comparable despite
different token counts and vocabulary sizes.

Eval sets: val (general), val_plain (diacritics stripped), val_clitic (only sentences that
contain a hyphenated clitic form).

    # 1. shards (CPU): plain BPE, multi-word BPE, clitic units + multi-word, all 128k on the same 80M slice
    python3 overnight/clitic_entity_ablation.py prepare --roen-dir ROEN_REPO \\
        --arm control=ROEN_REPO/models/roen-bpe80m-128k --arm multiword=ROEN_REPO/models/roen-sb80m-128k \\
        --arm entity_multiword=ROEN_REPO/models/roen-ent-sb-128k \\
        --train-jsonl train.jsonl --val-jsonl val.jsonl --out-dir /data/clitic_entity
    # the original two-arm form still works:
    #   --control-tokenizer ROEN_REPO/models/roen-bpe80m-64k --entity-tokenizer ROEN_REPO/models/roen-ent-64k
    # 2. training (GPU), 3 seeds per arm
    python3 overnight/clitic_entity_ablation.py train --data-dir /data/clitic_entity --seeds 42 43 44 --compile
    # 3. report
    python3 overnight/clitic_entity_ablation.py report --data-dir /data/clitic_entity

CPU smoke test: add --tiny --device cpu --steps 20 to `train`.
"""

from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import math
import re
import statistics
import sys
import time
from pathlib import Path
from typing import Any

ARMS: tuple[str, ...] = ("control", "entity")  # names used by --control-tokenizer / --entity-tokenizer
ARM_NAME = re.compile(r"^[a-z][a-z0-9_-]{0,31}$")
EVAL_SPLITS: tuple[str, ...] = ("val", "val_plain", "val_clitic")
STRIP_DIACRITICS = str.maketrans("ăâîșțĂÂÎȘȚ", "aaistAAIST")
SENTENCE_SPLIT = re.compile(r"(?<=[.!?…])\s+")
RESERVED = ("\ue000", "\ue001")
EOS_TOKEN = "<|end_of_text|>"
MAX_UINT16 = 65535
MAX_UINT32 = 2**32 - 1


def _load_roen(roen_dir: Path) -> Any:
    path = roen_dir.resolve() / "roen_tokenizer"
    if not (path / "clitics.py").is_file():
        raise SystemExit(f"error: {path}/clitics.py not found; pass the roen repository root as --roen-dir")
    sys.path.insert(0, str(path))
    import clitics  # noqa: E402

    return clitics


def _read_jsonl(path: Path, max_chars: int | None) -> list[str]:
    if not path.is_file():
        raise SystemExit(f"error: file not found: {path}")
    out: list[str] = []
    total = 0
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            text = json.loads(line).get("text")
            if not isinstance(text, str) or not text.strip():
                continue
            out.append(text)
            total += len(text)
            if max_chars is not None and total >= max_chars:
                break
    return out


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class _Encoder:
    """Uniform encode_batch over a plain tokenizer.json or a clitic EntityTokenizer."""

    def __init__(self, model_dir: Path, clitics: Any, entity: bool) -> None:
        from tokenizers import Tokenizer

        if entity:
            self.etok = clitics.EntityTokenizer.from_dir(model_dir)
            self.tok = self.etok.tok
        else:
            self.etok = None
            self.tok = Tokenizer.from_file(str(model_dir / "tokenizer.json"))
        self.dtype = "uint16" if self.tok.get_vocab_size() <= MAX_UINT16 + 1 else "uint32"
        eos = self.tok.token_to_id(EOS_TOKEN)
        if eos is None:
            raise SystemExit(f"error: {model_dir} has no {EOS_TOKEN} token")
        self.eos_id = eos

    def encode_batch(self, texts: list[str]) -> list[list[int]]:
        if self.etok is not None:
            return self.etok.encode_batch(texts)
        return [e.ids for e in self.tok.encode_batch(texts, add_special_tokens=False)]


def _write_split(enc: _Encoder, docs: list[str], out_bin: Path) -> dict[str, Any]:
    import numpy as np

    n_bytes = n_tokens = 0
    with out_bin.open("wb") as fh:
        for i in range(0, len(docs), 256):
            batch = docs[i : i + 256]
            n_bytes += sum(len(d.encode("utf-8")) for d in batch)
            flat: list[int] = []
            for ids in enc.encode_batch(batch):
                flat.extend(ids)
                flat.append(enc.eos_id)
            arr = np.asarray(flat, dtype=np.uint64)
            limit = MAX_UINT16 if enc.dtype == "uint16" else MAX_UINT32
            if arr.size and int(arr.max()) > limit:
                raise SystemExit(f"error: token id exceeds {enc.dtype}")
            fh.write(arr.astype(enc.dtype).tobytes())
            n_tokens += len(flat)
    return {
        "docs": len(docs),
        "bytes": n_bytes,
        "tokens": n_tokens,
        "bytes_per_token": round(n_bytes / max(1, n_tokens), 6),
        "sha256": _sha256(out_bin),
    }


def clitic_sentences(docs: list[str], clitics: Any) -> list[str]:
    """Per document, only the sentences that contain a hyphenated clitic form (documents without any are dropped)."""
    out: list[str] = []
    for d in docs:
        kept = [s for s in SENTENCE_SPLIT.split(d) if clitics.find_clusters(s)]
        if kept:
            out.append(" ".join(kept))
    return out


def resolve_arms(args: argparse.Namespace) -> list[tuple[str, Path]]:
    """--arm NAME=DIR (repeatable, first = baseline) or the legacy --control/--entity-tokenizer pair."""
    arms: list[tuple[str, Path]] = []
    for spec in args.arm or []:
        if "=" not in spec:
            raise SystemExit(f"error: --arm expects NAME=DIR, got {spec!r}")
        name, path = spec.split("=", 1)
        arms.append((name, Path(path)))
    if args.control_tokenizer or args.entity_tokenizer:
        if arms or not (args.control_tokenizer and args.entity_tokenizer):
            raise SystemExit("error: use --arm, or both --control-tokenizer and --entity-tokenizer")
        arms = [("control", args.control_tokenizer), ("entity", args.entity_tokenizer)]
    if len(arms) < 2:
        raise SystemExit("error: need at least two arms")
    names = [a for a, _ in arms]
    if len(set(names)) != len(names) or not all(ARM_NAME.match(a) for a in names):
        raise SystemExit("error: arm names must be distinct, lower case, [a-z0-9_-], up to 32 characters")
    for name, path in arms:
        if not (path / "tokenizer.json").is_file():
            raise SystemExit(f"error: {path}/tokenizer.json not found (arm {name})")
    return arms


def prepare(args: argparse.Namespace) -> None:
    import shutil

    clitics = _load_roen(args.roen_dir)
    train = _read_jsonl(args.train_jsonl, args.max_train_chars)
    val = _read_jsonl(args.val_jsonl, args.max_val_chars)
    # identical normalized input for both arms; documents with reserved characters are dropped from both
    pua = getattr(clitics, "PUA", None)  # roen code-point units: Private Use Area-A is reserved too

    def reserved(d: str) -> bool:
        return any(c in d for c in RESERVED) or (pua is not None and pua.search(d) is not None)

    dropped = sum(1 for d in train + val if reserved(d))
    train = [clitics.normalize(d) for d in train if not reserved(d)]
    val = [clitics.normalize(d) for d in val if not reserved(d)]
    splits = {
        "train": train,
        "val": val,
        "val_plain": [d.translate(STRIP_DIACRITICS) for d in val],
        "val_clitic": clitic_sentences(val, clitics),
    }
    arms = resolve_arms(args)
    manifest_all: dict[str, Any] = {"dropped_reserved_docs": dropped, "arm_order": [a for a, _ in arms],
                                    "baseline": arms[0][0], "arms": {}}
    for arm, model_dir in arms:
        entity = (model_dir / "entities.json").is_file()
        enc = _Encoder(model_dir, clitics, entity=entity)
        arm_dir = args.out_dir / arm
        arm_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(model_dir / "tokenizer.json", arm_dir / "tokenizer.json")
        if entity:
            shutil.copyfile(model_dir / "entities.json", arm_dir / "entities.json")
        manifest: dict[str, Any] = {"arm": arm, "tokenizer_dir": str(model_dir), "vocab_size": enc.tok.get_vocab_size(),
                                    "entity": entity, "dtype": enc.dtype}
        for name, docs in splits.items():
            manifest[name] = _write_split(enc, docs, arm_dir / f"{name}.bin")
            print(f"[{arm}] {name}: {manifest[name]['tokens']:,} tokens, {manifest[name]['bytes_per_token']:.4f} bytes/token",
                  flush=True)
        (arm_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        manifest_all["arms"][arm] = manifest
    for name in splits:
        b = {manifest_all["arms"][a][name]["bytes"] for a, _ in arms}
        if len(b) != 1:
            raise SystemExit(f"error: arms disagree on bytes in {name}: {b}")
    (args.out_dir / "manifest.json").write_text(json.dumps(manifest_all, indent=2) + "\n", encoding="utf-8")


def _model_config(vocab_size: int, arch: str, tiny: bool) -> Any:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from arch_proxy_ablation import default_arch_config  # noqa: E402

    cfg = default_arch_config(arch, vocab_size=vocab_size, seq_len=1024)
    if tiny:
        cfg = dataclasses.replace(cfg, seq_len=128, n_layer=2, n_embd=128, n_head=4, n_kv_head=2, ffn_hidden=256)
    return cfg


def train_arm(arm_dir: Path, out_json: Path, args: argparse.Namespace, seed: int, steps: int | None = None) -> dict[str, Any]:
    import numpy as np
    import torch

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from arch_proxy_ablation import build_torch_model  # noqa: E402

    manifest = json.loads((arm_dir / "manifest.json").read_text(encoding="utf-8"))
    cfg = _model_config(int(manifest["vocab_size"]), args.arch, args.tiny)
    dtype = np.dtype(manifest.get("dtype", "uint16"))
    data = {s: np.memmap(arm_dir / f"{s}.bin", dtype=dtype, mode="r") for s in ("train", *EVAL_SPLITS)}
    for s, arr in data.items():
        if len(arr) <= cfg.seq_len + 1:
            raise SystemExit(f"error: {arm_dir / (s + '.bin')} is shorter than one training window")
    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise SystemExit("error: CUDA requested but not available; use --device cpu for a smoke test")
    torch.manual_seed(seed)
    if device.type == "cuda":
        torch.cuda.manual_seed_all(seed)
    base = build_torch_model(cfg).to(device)
    model = torch.compile(base) if args.compile else base
    decay = [p for p in base.parameters() if p.dim() >= 2]
    nodecay = [p for p in base.parameters() if p.dim() < 2]
    opt = torch.optim.AdamW(
        [{"params": decay, "weight_decay": args.weight_decay}, {"params": nodecay, "weight_decay": 0.0}],
        lr=args.lr, betas=(0.9, 0.95), fused=(device.type == "cuda"),
    )
    amp = torch.autocast(device.type, dtype=torch.bfloat16, enabled=(device.type == "cuda"))

    def sample(arr: Any, rng: Any) -> tuple[Any, Any]:
        starts = rng.integers(0, len(arr) - cfg.seq_len - 1, size=args.batch_size)
        x = np.stack([arr[s : s + cfg.seq_len] for s in starts]).astype(np.int64)
        y = np.stack([arr[s + 1 : s + 1 + cfg.seq_len] for s in starts]).astype(np.int64)
        return torch.from_numpy(x).to(device), torch.from_numpy(y).to(device)

    @torch.no_grad()
    def evaluate(split: str) -> float:
        model.eval()
        rng = np.random.default_rng(args.eval_seed)
        total = 0.0
        for _ in range(args.eval_batches):
            x, y = sample(data[split], rng)
            with amp:
                _, _, ce = model(x, y)
            total += float(ce.item())
        model.train()
        return total / args.eval_batches

    rng = np.random.default_rng(seed)
    n_steps = steps if steps is not None else args.steps
    warmup = max(1, int(n_steps * 0.05))
    tokens_per_step = args.batch_size * args.grad_accum * cfg.seq_len
    train_bpt = float(manifest["train"]["bytes_per_token"])
    history: list[dict[str, Any]] = []
    t0 = time.perf_counter()
    model.train()
    for step in range(1, n_steps + 1):
        if step <= warmup:
            scale = step / warmup
        else:
            progress = (step - warmup) / max(1, n_steps - warmup)
            scale = 0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * progress))
        for g in opt.param_groups:
            g["lr"] = args.lr * scale
        opt.zero_grad(set_to_none=True)
        train_ce = 0.0
        for _ in range(args.grad_accum):
            x, y = sample(data["train"], rng)
            with amp:
                _, loss, ce = model(x, y)
            (loss / args.grad_accum).backward()
            train_ce += float(ce.item()) / args.grad_accum
        torch.nn.utils.clip_grad_norm_(base.parameters(), 1.0)
        opt.step()
        if step == 1 or step % args.eval_interval == 0 or step == n_steps:
            rec: dict[str, Any] = {
                "step": step,
                "tokens_seen": step * tokens_per_step,
                "bytes_seen": round(step * tokens_per_step * train_bpt),
                "train_ce": round(train_ce, 4),
            }
            for split in EVAL_SPLITS:
                ce = evaluate(split)
                rec[f"{split}_bpb"] = round(ce / float(manifest[split]["bytes_per_token"]) / math.log(2), 5)
            rec["elapsed_sec"] = round(time.perf_counter() - t0, 1)
            history.append(rec)
            print(f"[{manifest['arm']} s={seed}] step {step}/{n_steps} | "
                  + " ".join(f"{s}={rec[s + '_bpb']:.4f}" for s in EVAL_SPLITS), flush=True)
    summary = {
        "arm": manifest["arm"],
        "seed": seed,
        "config": dataclasses.asdict(cfg),
        "params": base.param_count(),
        "steps": n_steps,
        "budget": args.budget,
        "lr": args.lr,
        "schedule": "warmup 5% + cosine to 10%",
        "tokens_per_step": tokens_per_step,
        "train_bytes_per_token": train_bpt,
        "device": str(device),
        "tiny": args.tiny,
        "final": history[-1],
        "history": history,
    }
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def data_arms(data_dir: Path) -> list[str]:
    """Arm names in the order prepare wrote them (legacy data dirs: control, entity)."""
    path = data_dir / "manifest.json"
    if path.is_file():
        m = json.loads(path.read_text(encoding="utf-8"))
        if "arm_order" in m:
            return list(m["arm_order"])
    return list(ARMS)


def train(args: argparse.Namespace) -> None:
    known = data_arms(args.data_dir)
    arms = args.arms or known
    unknown = [a for a in arms if a not in known]
    if unknown:
        raise SystemExit(f"error: unknown arms {unknown}; prepared: {known}")
    steps = {a: args.steps for a in arms}
    if args.budget == "bytes":
        # same text for every arm: --steps is the baseline's; an arm with more bytes per token needs fewer steps
        bpt = {a: float(json.loads((args.data_dir / a / "manifest.json").read_text(encoding="utf-8"))["train"]["bytes_per_token"])
               for a in known}
        base = known[0]
        steps = {a: max(1, round(args.steps * bpt[base] / bpt[a])) for a in arms}
    for a in arms:
        print(f"[{a}] {steps[a]} steps (budget: {args.budget})", flush=True)
    for seed in args.seeds:
        for arm in arms:
            train_arm(args.data_dir / arm, args.data_dir / "runs" / f"{arm}_s{seed}.json", args, seed, steps[arm])


def aggregate(runs: list[dict[str, Any]], order: list[str] | None = None) -> dict[str, Any]:
    """Mean and stdev of final bits per byte per arm and split; delta_pct[arm][split] is each arm
    against the baseline (the first arm of order; default: arms in the order runs first show them)."""
    if order is None:
        order = list(dict.fromkeys(r["arm"] for r in runs))
    out: dict[str, Any] = {}
    for arm in order:
        rows = [r for r in runs if r["arm"] == arm]
        if not rows:
            continue
        out[arm] = {"seeds": sorted(r["seed"] for r in rows)}
        for split in EVAL_SPLITS:
            vals = [r["final"][f"{split}_bpb"] for r in rows]
            out[arm][split] = {
                "mean": round(statistics.mean(vals), 5),
                "stdev": round(statistics.stdev(vals), 5) if len(vals) > 1 else 0.0,
            }
    present = [a for a in order if a in out]
    if len(present) >= 2:
        base = present[0]
        out["baseline"] = base
        out["delta_pct"] = {
            arm: {s: round(100 * (out[arm][s]["mean"] / out[base][s]["mean"] - 1), 3) for s in EVAL_SPLITS}
            for arm in present[1:]
        }
    return out


def report(args: argparse.Namespace) -> None:
    runs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((args.data_dir / "runs").glob("*.json"))]
    if not runs:
        raise SystemExit(f"error: no runs under {args.data_dir / 'runs'}")
    order = [a for a in data_arms(args.data_dir) if any(r["arm"] == a for r in runs)]
    order += [a for a in dict.fromkeys(r["arm"] for r in runs) if a not in order]
    agg = aggregate(runs, order)
    out = args.data_dir / "clitic_entity_summary.json"
    out.write_text(json.dumps({"aggregate": agg, "runs": len(runs)}, indent=2) + "\n", encoding="utf-8")
    width = max(len(a) for a in order)
    for arm in order:
        if arm in agg:
            print(f"{arm:{width}s} seeds={agg[arm]['seeds']} " + " ".join(
                f"{s}={agg[arm][s]['mean']:.4f}±{agg[arm][s]['stdev']:.4f}" for s in EVAL_SPLITS))
    for arm, deltas in agg.get("delta_pct", {}).items():
        print(f"{arm} vs {agg['baseline']} (bpb, negative is better): " + " ".join(f"{s} {v:+.3f}%" for s, v in deltas.items()))
    print(f"summary -> {out}")


def main() -> None:
    p = argparse.ArgumentParser(description="Clitic-entity tokenizer ablation")
    sub = p.add_subparsers(dest="cmd", required=True)
    pp = sub.add_parser("prepare", help="tokenize shards for every arm (CPU)")
    pp.add_argument("--roen-dir", type=Path, required=True, help="roen repository root (for roen_tokenizer/clitics.py)")
    pp.add_argument("--arm", action="append", default=None, metavar="NAME=DIR",
                    help="arm name and tokenizer directory; repeat; the first arm is the baseline")
    pp.add_argument("--control-tokenizer", type=Path, default=None, help="legacy two-arm form (with --entity-tokenizer)")
    pp.add_argument("--entity-tokenizer", type=Path, default=None)
    pp.add_argument("--train-jsonl", type=Path, required=True)
    pp.add_argument("--val-jsonl", type=Path, required=True)
    pp.add_argument("--max-train-chars", type=int, default=None)
    pp.add_argument("--max-val-chars", type=int, default=None)
    pp.add_argument("--out-dir", type=Path, required=True)
    tp = sub.add_parser("train", help="train every arm (or --arms)")
    tp.add_argument("--data-dir", type=Path, required=True)
    tp.add_argument("--arms", nargs="+", default=None, help="default: every prepared arm")
    tp.add_argument("--seeds", nargs="+", type=int, default=[42])
    tp.add_argument("--arch", default="dense_gqa", choices=("dense_gqa", "hybrid_swa_gqa", "hybrid_shortconv_gqa"))
    tp.add_argument("--steps", type=int, default=3600)
    tp.add_argument("--budget", choices=("steps", "bytes"), default="steps",
                    help="steps: every arm trains --steps (same compute; an arm with fewer tokens per byte sees more "
                         "text); bytes: every arm sees the same text, --steps being the baseline's")
    tp.add_argument("--lr", type=float, default=6e-4)
    tp.add_argument("--weight-decay", type=float, default=0.1)
    tp.add_argument("--batch-size", type=int, default=8)
    tp.add_argument("--grad-accum", type=int, default=4)
    tp.add_argument("--eval-interval", type=int, default=600)
    tp.add_argument("--eval-batches", type=int, default=25)
    tp.add_argument("--eval-seed", type=int, default=10042)
    tp.add_argument("--device", default="cuda")
    tp.add_argument("--compile", action="store_true")
    tp.add_argument("--tiny", action="store_true", help="2-layer 128-dim model for CPU smoke tests")
    rp = sub.add_parser("report", help="aggregate runs")
    rp.add_argument("--data-dir", type=Path, required=True)
    args = p.parse_args()
    if args.cmd == "train":
        if args.steps < 1 or args.batch_size < 1 or args.grad_accum < 1 or args.eval_batches < 1 or args.eval_interval < 1:
            raise SystemExit("error: --steps, --batch-size, --grad-accum, --eval-batches and --eval-interval must be positive")
    {"prepare": prepare, "train": train, "report": report}[args.cmd](args)


if __name__ == "__main__":
    main()
