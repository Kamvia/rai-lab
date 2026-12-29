#!/usr/bin/env python3
"""Stdlib-only unit tests for overnight LR schedules, nats/byte math, and 2x seed-spread gating."""

from __future__ import annotations

import ast
import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load_compute_lr():
    src = (ROOT / "overnight" / "train_rai100m.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    fn_node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "compute_lr")
    mod = ast.Module(body=[fn_node], type_ignores=[])
    ns = {"math": math}
    exec(compile(mod, "train_rai100m.py", "exec"), ns)  # noqa: S102
    return ns["compute_lr"]


class TestOvernightMath(unittest.TestCase):
    def test_wsd_and_cosine_lr_schedules(self) -> None:
        compute_lr = _load_compute_lr()
        # WSD: linear warmup -> stable plateau -> linear decay over last 15% down to 5% peak
        self.assertAlmostEqual(compute_lr(0, 1000, 1e-3, 100, "wsd"), 0.0)
        self.assertAlmostEqual(compute_lr(50, 1000, 1e-3, 100, "wsd"), 5e-4)
        self.assertAlmostEqual(compute_lr(100, 1000, 1e-3, 100, "wsd"), 1e-3)
        self.assertAlmostEqual(compute_lr(849, 1000, 1e-3, 100, "wsd"), 1e-3)
        self.assertLess(compute_lr(950, 1000, 1e-3, 100, "wsd"), 1e-3)
        self.assertAlmostEqual(compute_lr(1000, 1000, 1e-3, 100, "wsd"), 5e-5, places=7)

        # Cosine: peak after warmup -> decays smoothly to 10% peak at final step
        self.assertAlmostEqual(compute_lr(100, 1000, 1e-3, 100, "cosine"), 1e-3)
        self.assertAlmostEqual(compute_lr(1000, 1000, 1e-3, 100, "cosine"), 1e-4, places=7)

    def test_nats_per_byte_and_two_x_spread_rule(self) -> None:
        val_loss = 2.3261
        bpt = 4.240
        npb = round(val_loss / bpt, 5)
        self.assertAlmostEqual(npb, 0.54861, places=4)

        seeds = [0.7059, 0.7071, 0.7048]
        spread = round(max(seeds) - min(seeds), 5)
        self.assertAlmostEqual(spread, 0.0023, places=5)
        # Gap must strictly exceed 2 * spread (0.0046)
        self.assertFalse(0.0040 > 2 * spread)
        self.assertTrue(0.0154 > 2 * spread)

    def test_validation_seed_decoupled_from_training_seed(self) -> None:
        import re

        for rel in ("overnight/train_rai100m.py", "overnight/tokenizer_ablation_rtx.py"):
            src = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn("eval_seed", src, msg=f"{rel} must define a fixed eval_seed")
            self.assertNotIn("args.seed +", src, msg=f"{rel} couples eval seed to training seed")
            self.assertIsNone(
                re.search(r"(?<!eval_)\bseed\s*\+\s*(?:100|200)\b", src),
                msg=f"{rel} couples eval seed to training seed",
            )


if __name__ == "__main__":
    unittest.main()
