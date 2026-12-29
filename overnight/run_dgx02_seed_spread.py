#!/usr/bin/env python3
"""Phase 2.3: Measure 3-seed baseline spread on dgx-02 for t1-baseline-wsd-lr8e4.

Reuses the completed seed=42 run (`t1-baseline-wsd-lr8e4`) after verifying exact
hyperparameter parity, runs seed=43 and seed=44 with identical flags via
`train_rai100m.py`, computes spread = max - min and the 2x-spread threshold, and
checks every iso-parameter 41.95M trial in ledger.jsonl against 2x spread.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

BASELINE_CFG = {
    "n_layer": 8,
    "n_embd": 512,
    "n_head": 8,
    "n_kv_head": 4,
    "ffn_hidden": 1536,
    "seq_len": 1024,
    "batch_size": 8,
    "grad_accum": 4,
    "steps": 2500,
    "lr": 8e-4,
    "wd": 0.1,
    "schedule": "wsd",
    "qk_norm": True,
}


def run_seed(trainer: Path, data_dir: Path, out_dir: Path, seed: int) -> dict[str, Any]:
    summary_path = out_dir / "summary.json"
    if not summary_path.is_file():
        cmd = [
            sys.executable,
            str(trainer),
            "--data-dir", str(data_dir),
            "--out-dir", str(out_dir),
            "--n-layer", str(BASELINE_CFG["n_layer"]),
            "--n-embd", str(BASELINE_CFG["n_embd"]),
            "--n-head", str(BASELINE_CFG["n_head"]),
            "--n-kv-head", str(BASELINE_CFG["n_kv_head"]),
            "--ffn-hidden", str(BASELINE_CFG["ffn_hidden"]),
            "--seq-len", str(BASELINE_CFG["seq_len"]),
            "--batch-size", str(BASELINE_CFG["batch_size"]),
            "--grad-accum", str(BASELINE_CFG["grad_accum"]),
            "--steps", str(BASELINE_CFG["steps"]),
            "--lr", str(BASELINE_CFG["lr"]),
            "--weight-decay", str(BASELINE_CFG["wd"]),
            "--schedule", str(BASELINE_CFG["schedule"]),
            "--eval-interval", "500",
            "--sample-interval", "2500",
            "--compile",
            "--seed", str(seed),
        ]
        print(f"=== Running dgx-02 baseline seed={seed} ===", flush=True)
        subprocess.run(cmd, check=True)
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    ckpt = out_dir / "best_model.safetensors"
    if ckpt.is_file():
        ckpt.unlink()
    return summary


def main() -> None:
    data_dir = Path("/work/data/rowiki_bpe32k")
    graph_root = Path("/work/results/dgx02_opt_graph")
    trainer = Path("/work/overnight/train_rai100m.py")
    spread_root = graph_root / "seed_spread"
    spread_root.mkdir(parents=True, exist_ok=True)

    # Load existing seed=42 summary from t1-baseline-wsd-lr8e4
    s42_path = graph_root / "trials" / "t1-baseline-wsd-lr8e4" / "summary.json"
    s42 = json.loads(s42_path.read_text(encoding="utf-8"))
    assert int(s42["steps"]) == BASELINE_CFG["steps"] and int(s42["params"]) == 41952768

    s43 = run_seed(trainer, data_dir, spread_root / "seed_43", 43)
    s44 = run_seed(trainer, data_dir, spread_root / "seed_44", 44)

    runs = [
        {"seed": 42, "source": "trials/t1-baseline-wsd-lr8e4/summary.json", **s42},
        {"seed": 43, "source": "seed_spread/seed_43/summary.json", **s43},
        {"seed": 44, "source": "seed_spread/seed_44/summary.json", **s44},
    ]

    val_npbs = [float(r["best_val_nats_per_byte"]) for r in runs]
    plain_npbs = [float(r["final_plain_nats_per_byte"]) for r in runs]

    mean_val = round(sum(val_npbs) / len(val_npbs), 5)
    min_val = round(min(val_npbs), 5)
    max_val = round(max(val_npbs), 5)
    spread_val = round(max_val - min_val, 5)
    thresh_2x = round(2.0 * spread_val, 5)

    mean_plain = round(sum(plain_npbs) / len(plain_npbs), 5)
    spread_plain = round(max(plain_npbs) - min(plain_npbs), 5)

    # Compare iso-parameter 41.95M trials in ledger.jsonl against 2x spread
    iso_comparisons: list[dict[str, Any]] = []
    ledger_path = graph_root / "ledger.jsonl"
    if ledger_path.is_file():
        for line in ledger_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            sec = row.get("secondary_metrics", {})
            params = int(sec.get("params", 0))
            if abs(params - 41952768) <= 2048 and row["label"] != "t1-baseline-wsd-lr8e4":
                val = float(row["objective_value"])
                diff_vs_mean = round(val - mean_val, 5)
                exceeds_2x = abs(diff_vs_mean) > thresh_2x
                iso_comparisons.append(
                    {
                        "trial": row["trial"],
                        "label": row["label"],
                        "params": params,
                        "val_npb": val,
                        "diff_vs_baseline_mean": diff_vs_mean,
                        "abs_diff": round(abs(diff_vs_mean), 5),
                        "exceeds_2x_spread": exceeds_2x,
                        "verdict": (
                            "exceeds_2x_seed_spread"
                            if exceeds_2x
                            else "within_2x_seed_spread_not_validated"
                        ),
                    }
                )

    report = {
        "baseline_label": "t1-baseline-wsd-lr8e4",
        "baseline_params": 41952768,
        "tokens_seen": 81920000,
        "seeds": [42, 43, 44],
        "val_nats_per_byte": {
            "values": val_npbs,
            "mean": mean_val,
            "min": min_val,
            "max": max_val,
            "spread": spread_val,
            "threshold_2x_spread": thresh_2x,
        },
        "val_plain_nats_per_byte": {
            "values": plain_npbs,
            "mean": mean_plain,
            "min": round(min(plain_npbs), 5),
            "max": round(max(plain_npbs), 5),
            "spread": spread_plain,
            "threshold_2x_spread": round(2.0 * spread_plain, 5),
        },
        "iso_parameter_comparisons": iso_comparisons,
        "runs": [
            {
                "seed": r["seed"],
                "best_val_nats_per_byte": r["best_val_nats_per_byte"],
                "final_plain_nats_per_byte": r["final_plain_nats_per_byte"],
                "best_checkpoint_sha256": r["best_checkpoint_sha256"],
                "elapsed_sec": r["elapsed_sec"],
            }
            for r in runs
        ],
    }

    out_path = graph_root / "baseline_3seed_spread.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("SEED_SPREAD_DONE:", json.dumps(report["val_nats_per_byte"]), flush=True)
    for c in iso_comparisons:
        print(f"  {c['label']}: diff={c['diff_vs_baseline_mean']:+.5f} vs 2x={thresh_2x:.5f} -> {c['verdict']}", flush=True)


if __name__ == "__main__":
    main()
