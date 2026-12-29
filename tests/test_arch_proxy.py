#!/usr/bin/env python3
"""Unit tests for Matched-Compute Architecture Proxy Ablation (Dense vs Hybrid-SWA vs Hybrid-ShortConv)."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "overnight"))

from arch_proxy_ablation import (  # noqa: E402
    ArchConfig,
    analytical_kv_state_mb,
    analytical_param_count,
    build_torch_model,
    default_arch_config,
    layer_pattern,
    render_arch_proxy_svg,
    verify_causal_invariance,
)

HAS_TORCH = importlib.util.find_spec("torch") is not None


class TestArchProxyAblation(unittest.TestCase):
    def test_layer_patterns_and_iso_parameter_parity(self) -> None:
        p_dense = layer_pattern("dense_gqa", 12)
        p_swa = layer_pattern("hybrid_swa_gqa", 12)
        p_conv = layer_pattern("hybrid_shortconv_gqa", 12)

        self.assertEqual(p_dense.count("full_gqa"), 12)
        self.assertEqual(p_swa.count("full_gqa"), 3)
        self.assertEqual(p_swa.count("swa_gqa"), 9)
        self.assertEqual(p_conv.count("full_gqa"), 4)
        self.assertEqual(p_conv.count("shortconv"), 8)

        c_dense = default_arch_config("dense_gqa")
        c_swa = default_arch_config("hybrid_swa_gqa")
        c_conv = default_arch_config("hybrid_shortconv_gqa")

        n_dense = analytical_param_count(c_dense)
        n_swa = analytical_param_count(c_swa)
        n_conv = analytical_param_count(c_conv)

        self.assertEqual(n_dense, 124_670_208)
        self.assertEqual(n_swa, n_dense)
        # Iso-parameter parity within 0.2%
        rel_diff = abs(n_conv - n_dense) / n_dense
        self.assertLess(rel_diff, 0.002)

    def test_kv_cache_savings_at_8k(self) -> None:
        c_dense = default_arch_config("dense_gqa")
        c_swa = default_arch_config("hybrid_swa_gqa")
        c_conv = default_arch_config("hybrid_shortconv_gqa")

        mb_dense = analytical_kv_state_mb(c_dense, context_len=8192, batch_size=16)
        mb_swa = analytical_kv_state_mb(c_swa, context_len=8192, batch_size=16)
        mb_conv = analytical_kv_state_mb(c_conv, context_len=8192, batch_size=16)

        sav_swa = 1.0 - (mb_swa / mb_dense)
        sav_conv = 1.0 - (mb_conv / mb_dense)
        self.assertGreater(sav_swa, 0.72)
        self.assertLess(sav_swa, 0.76)
        self.assertGreater(sav_conv, 0.66)
        self.assertLess(sav_conv, 0.67)

    def test_svg_rendering(self) -> None:
        arms = [
            {"arch": "dense_gqa", "final_val_bpb": 1.0159, "avg_tok_per_sec": 169600.0},
            {"arch": "hybrid_swa_gqa", "final_val_bpb": 1.0210, "avg_tok_per_sec": 165000.0},
            {"arch": "hybrid_shortconv_gqa", "final_val_bpb": 1.0180, "avg_tok_per_sec": 175000.0},
        ]
        kv8k = {
            "dense_gqa": {"measured_kv_state_mb": 1536.0, "decode_tpot_ms": 4.2},
            "hybrid_swa_gqa": {"measured_kv_state_mb": 420.0, "decode_tpot_ms": 2.1},
            "hybrid_shortconv_gqa": {"measured_kv_state_mb": 512.5, "decode_tpot_ms": 2.0},
        }
        svg = render_arch_proxy_svg(arms, kv8k)
        self.assertIn("<svg", svg)
        self.assertIn("Dense-GQA", svg)
        self.assertIn("Hybrid-ShortConv", svg)

    @unittest.skipUnless(HAS_TORCH, "PyTorch not installed in stdlib-only CI")
    def test_torch_param_match_and_strict_causal_invariance(self) -> None:
        for arch in ("dense_gqa", "hybrid_swa_gqa", "hybrid_shortconv_gqa"):
            cfg = ArchConfig(
                arch=arch,
                vocab_size=512,
                seq_len=32,
                n_layer=6,
                n_embd=128,
                n_head=4,
                n_kv_head=2,
                ffn_hidden=256,
                swa_window=8,
                conv_kernel=4,
            )
            model = build_torch_model(cfg)
            self.assertEqual(model.param_count(), analytical_param_count(cfg))
            diff = verify_causal_invariance(model, seq_len=24, cut=12)
            self.assertLess(diff, 1e-4, f"Causal leakage in {arch}: {diff}")


if __name__ == "__main__":
    unittest.main()
