#!/usr/bin/env python3
"""Unit tests for Matched-Compute Architecture Proxy Ablation (Dense vs Hybrids vs Sparse-MoE)."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "overnight"))

from arch_proxy_ablation import (  # noqa: E402
    ArchConfig,
    analytical_active_param_count,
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
    def test_layer_patterns_and_iso_active_parameter_parity(self) -> None:
        self.assertEqual(layer_pattern("dense_gqa", 12).count("full_gqa"), 12)
        self.assertEqual(layer_pattern("hybrid_swa_gqa", 12).count("swa_gqa"), 9)
        self.assertEqual(layer_pattern("hybrid_shortconv_gqa", 12).count("shortconv"), 8)
        self.assertEqual(layer_pattern("sparse_moe_gqa", 12).count("moe_gqa"), 12)

        c_dense = default_arch_config("dense_gqa")
        c_swa = default_arch_config("hybrid_swa_gqa")
        c_conv = default_arch_config("hybrid_shortconv_gqa")
        c_moe = default_arch_config("sparse_moe_gqa")

        n_dense = analytical_param_count(c_dense)
        self.assertEqual(n_dense, 124_670_208)
        self.assertEqual(analytical_param_count(c_swa), n_dense)
        self.assertLess(abs(analytical_param_count(c_conv) - n_dense) / n_dense, 0.002)

        # Sparse-MoE has ~2.36x total params but iso-active params within 0.1% of Dense-GQA
        self.assertGreater(analytical_param_count(c_moe), 2 * n_dense)
        self.assertLess(abs(analytical_active_param_count(c_moe) - n_dense) / n_dense, 0.001)

    def test_kv_cache_savings_at_8k(self) -> None:
        mb_dense = analytical_kv_state_mb(default_arch_config("dense_gqa"), 8192, 16)
        mb_swa256 = analytical_kv_state_mb(default_arch_config("hybrid_swa_gqa", swa_window=256), 8192, 16)
        mb_swa64 = analytical_kv_state_mb(default_arch_config("hybrid_swa_gqa", swa_window=64), 8192, 16)
        mb_conv = analytical_kv_state_mb(default_arch_config("hybrid_shortconv_gqa"), 8192, 16)

        self.assertGreater(1.0 - mb_swa256 / mb_dense, 0.72)
        self.assertGreater(1.0 - mb_swa64 / mb_dense, 0.74)
        self.assertGreater(1.0 - mb_conv / mb_dense, 0.66)

    def test_svg_rendering(self) -> None:
        arms = [
            {"arch": "dense_gqa", "n_seeds": 3, "final_val_bpb": 1.0159, "val_bpb_std": 0.0010},
            {"arch": "hybrid_swa_gqa", "n_seeds": 3, "final_val_bpb": 1.0158, "val_bpb_std": 0.0011},
            {"arch": "hybrid_shortconv_gqa", "n_seeds": 3, "final_val_bpb": 1.0107, "val_bpb_std": 0.0009},
            {"arch": "sparse_moe_gqa", "n_seeds": 1, "final_val_bpb": 0.9950, "val_bpb_std": 0.0},
        ]
        kv8k = {
            "dense_gqa": {"measured_kv_state_mb": 1536.0, "decode_tpot_ms": 11.1},
            "hybrid_swa_gqa": {"measured_kv_state_mb": 420.0, "decode_tpot_ms": 6.4},
            "hybrid_shortconv_gqa": {"measured_kv_state_mb": 512.6, "decode_tpot_ms": 5.6},
            "sparse_moe_gqa": {"measured_kv_state_mb": 1536.0, "decode_tpot_ms": 13.5},
        }
        svg = render_arch_proxy_svg(arms, kv8k)
        self.assertIn("<svg", svg)
        self.assertIn("Sparse-MoE", svg)

    @unittest.skipUnless(HAS_TORCH, "PyTorch not installed in stdlib-only CI")
    def test_torch_param_match_decode_and_strict_causal_invariance(self) -> None:
        import torch

        for arch in ("dense_gqa", "hybrid_swa_gqa", "hybrid_shortconv_gqa", "sparse_moe_gqa"):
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
                moe_n_experts=4,
                moe_top_k=2,
                moe_expert_ffn=128,
            )
            model = build_torch_model(cfg)
            self.assertEqual(model.param_count(), analytical_param_count(cfg))
            diff = verify_causal_invariance(model, seq_len=24, cut=12)
            self.assertLess(diff, 1e-4, f"Causal leakage in {arch}: {diff}")
            # Verify c=1 and c=4 single-step MLP decode_step works cleanly
            for b in (1, 4):
                x = torch.randn(b, 1, cfg.n_embd)
                out = model.blocks[0].mlp.decode_step(x)
                self.assertEqual(tuple(out.shape), (b, 1, cfg.n_embd))


if __name__ == "__main__":
    unittest.main()
