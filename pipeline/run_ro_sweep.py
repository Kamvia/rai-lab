#!/usr/bin/env python3
"""Run an automated hill-climbing Optimization Graph for Romanian LM training on GPU.

Executes candidate configurations against `training/tiny_lm.py`, converts validation
cross-entropy into tokenizer-agnostic `val_nats_per_byte` (so different vocab sizes
and tokenizers compare apples-to-apples!), keeps only strict improvements, and writes
a live SVG optimization graph (`graph.svg`), append-only `ledger.jsonl`, and `best.json`.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

from pipeline.graph_runner import OptimizationGraph


def main() -> None:
    work = Path("/w")
    out_root = work / "results" / "ro_sweep"
    corpus_jsonl = work / "data" / "raw" / "creanga_wikisource.jsonl"

    candidates: list[tuple[str, dict[str, Any]]] = [
        ("utf8-bytes-4L", {"tokenizer": "utf8-bytes", "vocab_size": 256, "n_layer": 4, "n_head": 4, "n_embd": 192, "block_size": 128, "batch_size": 32, "steps": 800, "lr": 2e-3, "dropout": 0.1}),
        ("bpe1024-4L-lr2e3", {"tokenizer": "bpe", "vocab_size": 1024, "n_layer": 4, "n_head": 4, "n_embd": 192, "block_size": 128, "batch_size": 32, "steps": 800, "lr": 2e-3, "dropout": 0.1}),
        ("bpe1024-4L-drop02", {"tokenizer": "bpe", "vocab_size": 1024, "n_layer": 4, "n_head": 4, "n_embd": 192, "block_size": 128, "batch_size": 32, "steps": 800, "lr": 1.5e-3, "dropout": 0.2}),
        ("bpe2048-6L-drop02", {"tokenizer": "bpe", "vocab_size": 2048, "n_layer": 6, "n_head": 6, "n_embd": 252, "block_size": 192, "batch_size": 32, "steps": 800, "lr": 1.2e-3, "dropout": 0.2}),
        ("bpe1024-6L-drop025", {"tokenizer": "bpe", "vocab_size": 1024, "n_layer": 6, "n_head": 6, "n_embd": 252, "block_size": 192, "batch_size": 32, "steps": 900, "lr": 1.2e-3, "dropout": 0.25}),
    ]

    def eval_candidate(label: str, p: dict[str, Any]) -> tuple[float, dict[str, Any]]:
        ckpt_dir = out_root / "trials" / label
        cmd = [
            sys.executable,
            str(work / "training" / "tiny_lm.py"),
            "train",
            "--data", str(corpus_jsonl),
            "--out", str(ckpt_dir),
            "--tokenizer", str(p["tokenizer"]),
            "--vocab-size", str(p["vocab_size"]),
            "--n-layer", str(p["n_layer"]),
            "--n-head", str(p["n_head"]),
            "--n-embd", str(p["n_embd"]),
            "--block-size", str(p["block_size"]),
            "--batch-size", str(p["batch_size"]),
            "--steps", str(p["steps"]),
            "--lr", str(p["lr"]),
            "--dropout", str(p["dropout"]),
            "--eval-interval", "100",
            "--seed", "42",
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
        m = json.loads((ckpt_dir / "metrics.json").read_text(encoding="utf-8"))
        bpt = float(m["tokenizer"]["val_bytes_per_token"])
        best_val = float(m["best_val_loss"])
        nats_per_byte = best_val / bpt
        return nats_per_byte, {
            "best_val_loss": best_val,
            "val_bytes_per_token": bpt,
            "best_step": m["training"]["best_step"],
            "params": m["parameter_count"],
            "runtime_sec": m["training"]["runtime_seconds"],
            "tok_per_sec": m["training"]["tokens_per_second"],
        }

    graph = OptimizationGraph(
        out_root,
        objective_name="val_nats_per_byte (tokenizer-agnostic)",
        lower_is_better=True,
        target_value=1.25,
        patience=5,
    )
    summary = graph.run(candidates, eval_candidate)
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
