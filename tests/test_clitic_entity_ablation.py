#!/usr/bin/env python3
# File: tests/test_clitic_entity_ablation.py
"""Unit tests for the clitic-entity tokenizer ablation helpers (no GPU, no roen checkout needed)."""

from __future__ import annotations

import json
import sys
import tempfile
import types
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "overnight"))

from clitic_entity_ablation import EVAL_SPLITS, _read_jsonl, aggregate, clitic_sentences  # noqa: E402


def _run(arm: str, seed: int, bpb: float) -> dict:
    return {"arm": arm, "seed": seed, "final": {f"{s}_bpb": bpb for s in EVAL_SPLITS}}


class TestCliticEntityAblation(unittest.TestCase):
    def test_clitic_sentences_keeps_only_clitic_sentences(self) -> None:
        fake = types.SimpleNamespace(find_clusters=lambda s: ["x"] if "-" in s else [])
        docs = ["Ieri s-a dus. Azi nu. L-am văzut!", "Fără nimic aici."]
        self.assertEqual(clitic_sentences(docs, fake), ["Ieri s-a dus. L-am văzut!"])

    def test_aggregate_mean_stdev_and_delta(self) -> None:
        agg = aggregate([_run("control", 1, 1.0), _run("control", 2, 1.2), _run("entity", 1, 0.99), _run("entity", 2, 1.19)])
        self.assertEqual(agg["control"]["val"]["mean"], 1.1)
        self.assertGreater(agg["control"]["val"]["stdev"], 0)
        self.assertEqual(agg["baseline"], "control")
        self.assertLess(agg["delta_pct"]["entity"]["val_clitic"], 0)

    def test_aggregate_many_arms_against_first(self) -> None:
        runs = [_run("control", 1, 1.0), _run("multiword", 1, 0.98), _run("entity_multiword", 1, 0.97)]
        agg = aggregate(runs, ["control", "multiword", "entity_multiword"])
        self.assertEqual(set(agg["delta_pct"]), {"multiword", "entity_multiword"})
        self.assertLess(agg["delta_pct"]["entity_multiword"]["val"], agg["delta_pct"]["multiword"]["val"])

    def test_read_jsonl_skips_bad_rows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "d.jsonl"
            path.write_text("\n".join(json.dumps(r) for r in [{"text": "a b"}, {"text": " "}, {"x": 1}, {"text": "c"}]) + "\n",
                            encoding="utf-8")
            self.assertEqual(_read_jsonl(path, None), ["a b", "c"])
            self.assertEqual(_read_jsonl(path, 2), ["a b"])


if __name__ == "__main__":
    unittest.main()
