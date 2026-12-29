"""Offline tests for the vendor-neutral SOTA experiment tracker adapter."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from trackers.sota_tracker import ExperimentTracker


class TrackerTests(unittest.TestCase):
    def test_jsonl_tracker_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run1"
            tracker = ExperimentTracker(
                out,
                project="rai-ro",
                run_name="rai-100m-smoke",
                config={"n_layer": 12, "lr": 1e-3},
                backend="jsonl",
            )
            tracker.log(0, {"train_loss": 7.0, "val_loss": 7.1})
            tracker.log(100, {"train_loss": 3.2, "val_loss": 3.4, "tok_s": 250000})
            tracker.log_text("diacritics", 100, "Când pleacă trenul?", "La 07:51.")
            tracker.finish({"best_val_loss": 3.4})

            rows = [
                json.loads(line)
                for line in (out / "metrics.jsonl").read_text(encoding="utf-8").splitlines()
            ]
            self.assertEqual([r["event"] for r in rows], ["run_start", "metrics", "metrics", "sample", "run_end"])
            self.assertEqual(rows[0]["config"]["n_layer"], 12)
            self.assertEqual(rows[2]["step"], 100)
            self.assertEqual(rows[3]["prompt"], "Când pleacă trenul?")
            self.assertEqual(rows[4]["summary"]["best_val_loss"], 3.4)

    def test_invalid_backend_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                ExperimentTracker(Path(tmp), backend="unknown")


if __name__ == "__main__":
    unittest.main()
