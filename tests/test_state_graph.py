"""Tests for the stateful StateGraph execution engine (cycles, routing, fan-out, checkpoints)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from pipeline.state_graph import END, StateGraph, parallel_fan_out


class StateGraphTests(unittest.TestCase):
    def test_cyclic_routing_fan_out_and_checkpoint_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            ckpt = Path(tmp) / "ckpt"
            g = StateGraph(checkpoint_dir=ckpt)

            def propose(s):
                w = s.get("wave", 0) + 1
                return {"wave": w, "candidates": [("dgx-01", 1.5 - 0.1 * w), ("dgx-02", 1.48 - 0.1 * w)]}

            def run_parallel(s):
                res = parallel_fan_out(
                    s["candidates"],
                    lambda host, val: {"host": host, "score": round(val, 3)},
                )
                return {"results": res}

            def evaluate(s):
                best = s.get("best", 99.0)
                for r in s["results"]:
                    best = min(best, r["score"])
                return {"best": best}

            g.add_node("propose", propose)
            g.add_node("run_parallel", run_parallel)
            g.add_node("evaluate", evaluate)
            g.set_entry_point("propose")
            g.add_edge("propose", "run_parallel")
            g.add_edge("run_parallel", "evaluate")
            g.add_conditional_edges("evaluate", lambda s: END if s["best"] <= 1.25 else "propose")

            out = g.invoke({})
            self.assertEqual(out["wave"], 3)
            self.assertAlmostEqual(out["best"], 1.18)
            self.assertTrue((ckpt / "state.json").is_file())
            self.assertTrue((ckpt / "transitions.jsonl").is_file())

            # Checkpoint records clean termination
            loaded = g.load_checkpoint()
            assert loaded is not None
            self.assertEqual(loaded[0], END)


if __name__ == "__main__":
    unittest.main()
