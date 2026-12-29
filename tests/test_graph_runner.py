"""Tests for the iterative OptimizationGraph DAG runner and SVG renderer."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from pipeline.graph_runner import OptimizationGraph


class GraphRunnerTests(unittest.TestCase):
    def test_hill_climbing_keep_discard_and_svg_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "opt"
            graph = OptimizationGraph(
                out,
                objective_name="val_nats_per_byte",
                lower_is_better=True,
                target_value=1.40,
                patience=2,
            )
            scores = {"t1": 1.65, "t2": 1.52, "t3": 1.58, "t4": 1.48, "t5": 1.39, "t6": 1.35}
            summary = graph.run(
                [(k, {"lr": 1e-3}) for k in scores],
                lambda label, _p: (scores[label], {"tokens_per_sec": 200000}),
            )
            self.assertEqual(summary["stop_reason"], "target_reached")
            self.assertEqual(summary["trials_run"], 5)  # stopped early once t5 hit <= 1.40
            self.assertEqual(summary["best"]["label"], "t5")
            self.assertTrue((out / "graph.svg").is_file())
            self.assertIn("<svg", (out / "graph.svg").read_text(encoding="utf-8"))
            ledger_rows = [
                json.loads(line)
                for line in (out / "ledger.jsonl").read_text(encoding="utf-8").splitlines()
            ]
            self.assertEqual([r["decision"] for r in ledger_rows], ["keep", "keep", "discard", "keep", "keep"])


if __name__ == "__main__":
    unittest.main()
