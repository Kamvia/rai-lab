#!/usr/bin/env python3
"""Overnight Stateful Optimization Graph Runner for dgx-02 (adaptive ablations on Romanian Wikipedia).

Runs sequential hill-climbing architecture/hyperparameter ablations on the exact same
Romanian Wikipedia `train.bin` / `val.bin` / `val_plain.bin` shard as dgx-01, keeping only
strict improvements in `val_nats_per_byte` and updating `opt_graph.svg` + `ledger.jsonl`.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

from pipeline.graph_runner import OptimizationGraph


def main() -> None:
    data_dir = Path("/work/data/rowiki_bpe32k")
    out_root = Path("/work/results/dgx02_opt_graph")
    trainer = Path("/work/overnight/train_rai100m.py")

    # 8 systematic SOTA architecture & recipe trials (~42M proxy, ~100M tokens each on GB10)
    candidates: list[tuple[str, dict[str, Any]]] = [
        ("t1-baseline-wsd-lr8e4", {"n_layer": 8, "n_embd": 512, "n_head": 8, "n_kv_head": 4, "ffn_hidden": 1536, "seq_len": 1024, "batch_size": 8, "grad_accum": 4, "steps": 2500, "lr": 8e-4, "wd": 0.1, "schedule": "wsd", "qk_norm": True}),
        ("t2-cosine-lr8e4", {"n_layer": 8, "n_embd": 512, "n_head": 8, "n_kv_head": 4, "ffn_hidden": 1536, "seq_len": 1024, "batch_size": 8, "grad_accum": 4, "steps": 2500, "lr": 8e-4, "wd": 0.1, "schedule": "cosine", "qk_norm": True}),
        ("t3-wsd-lr12e4", {"n_layer": 8, "n_embd": 512, "n_head": 8, "n_kv_head": 4, "ffn_hidden": 1536, "seq_len": 1024, "batch_size": 8, "grad_accum": 4, "steps": 2500, "lr": 1.2e-3, "wd": 0.1, "schedule": "wsd", "qk_norm": True}),
        ("t4-no-qknorm-ablation", {"n_layer": 8, "n_embd": 512, "n_head": 8, "n_kv_head": 4, "ffn_hidden": 1536, "seq_len": 1024, "batch_size": 8, "grad_accum": 4, "steps": 2500, "lr": 8e-4, "wd": 0.1, "schedule": "wsd", "qk_norm": False}),
        ("t5-deep12L-narrow512", {"n_layer": 12, "n_embd": 512, "n_head": 8, "n_kv_head": 4, "ffn_hidden": 1536, "seq_len": 1024, "batch_size": 8, "grad_accum": 4, "steps": 2500, "lr": 7e-4, "wd": 0.1, "schedule": "wsd", "qk_norm": True}),
        ("t6-wide640-8L", {"n_layer": 8, "n_embd": 640, "n_head": 10, "n_kv_head": 2, "ffn_hidden": 1792, "seq_len": 1024, "batch_size": 8, "grad_accum": 4, "steps": 2500, "lr": 7e-4, "wd": 0.1, "schedule": "wsd", "qk_norm": True}),
        ("t7-ctx2048-wsd", {"n_layer": 8, "n_embd": 512, "n_head": 8, "n_kv_head": 4, "ffn_hidden": 1536, "seq_len": 2048, "batch_size": 4, "grad_accum": 4, "steps": 2500, "lr": 8e-4, "wd": 0.1, "schedule": "wsd", "qk_norm": True}),
        ("t8-rai100m-long-wd015", {"n_layer": 12, "n_embd": 768, "n_head": 12, "n_kv_head": 4, "ffn_hidden": 2048, "seq_len": 1024, "batch_size": 8, "grad_accum": 4, "steps": 4000, "lr": 6e-4, "wd": 0.15, "schedule": "wsd", "qk_norm": True}),
    ]

    def eval_trial(label: str, p: dict[str, Any]) -> tuple[float, dict[str, Any]]:
        trial_dir = out_root / "trials" / label
        cmd = [
            sys.executable, str(trainer),
            "--data-dir", str(data_dir),
            "--out-dir", str(trial_dir),
            "--n-layer", str(p["n_layer"]),
            "--n-embd", str(p["n_embd"]),
            "--n-head", str(p["n_head"]),
            "--n-kv-head", str(p["n_kv_head"]),
            "--ffn-hidden", str(p["ffn_hidden"]),
            "--seq-len", str(p["seq_len"]),
            "--batch-size", str(p["batch_size"]),
            "--grad-accum", str(p["grad_accum"]),
            "--steps", str(p["steps"]),
            "--lr", str(p["lr"]),
            "--weight-decay", str(p["wd"]),
            "--schedule", str(p["schedule"]),
            "--eval-interval", "500",
            "--sample-interval", "1250",
            "--compile",
            "--seed", "42",
        ]
        if not p["qk_norm"]:
            cmd.append("--no-qk-norm")
        subprocess.run(cmd, check=True)
        summary = json.loads((trial_dir / "summary.json").read_text(encoding="utf-8"))
        return float(summary["best_val_nats_per_byte"]), summary

    graph = OptimizationGraph(
        out_root,
        objective_name="val_nats_per_byte (Romanian Wikipedia BPE-32k, dgx-02)",
        lower_is_better=True,
        target_value=0.65,
        patience=8,
    )
    summary = graph.run(candidates, eval_trial)
    print("OVERALL GRAPH SUMMARY:", json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
