#!/usr/bin/env python3
"""Unit tests for overnight/muon_optimizer.py (Newton-Schulz orthogonalization & hybrid AdamW partitioning)."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "overnight"))

from muon_optimizer import (  # noqa: E402
    build_muon_adamw_optimizer,
    classify_muon_param_names,
    moonlight_rms_scale,
    zeropower_via_newtonschulz5,
)

HAS_TORCH = importlib.util.find_spec("torch") is not None


class TestMuonOptimizer(unittest.TestCase):
    def test_param_partitioning_keeps_embed_head_and_1d_on_adamw(self) -> None:
        shapes = [
            ("tok_emb.weight", (64000, 768)),
            ("blocks.0.mixer.wq.weight", (768, 768)),
            ("blocks.0.mixer.dw_conv.weight", (768, 1, 4)),
            ("blocks.0.norm1.weight", (768,)),
            ("blocks.0.mlp.w_gate_up.weight", (4096, 768)),
            ("blocks.0.mlp.router.weight", (8, 768)),
            ("lm_head.weight", (64000, 768)),
        ]
        muon_n, adam_d, adam_nd = classify_muon_param_names(shapes)
        self.assertEqual(muon_n, ["blocks.0.mixer.wq.weight", "blocks.0.mlp.w_gate_up.weight"])
        self.assertEqual(
            adam_d,
            ["tok_emb.weight", "blocks.0.mixer.dw_conv.weight", "blocks.0.mlp.router.weight", "lm_head.weight"],
        )
        self.assertEqual(adam_nd, ["blocks.0.norm1.weight"])
        self.assertAlmostEqual(moonlight_rms_scale(768, 2048), 0.2 * (2048**0.5), places=6)

    @unittest.skipUnless(HAS_TORCH, "PyTorch not installed in stdlib-only CI")
    def test_newton_schulz_orthogonalizes_and_step_reduces_loss(self) -> None:
        import torch
        import torch.nn as nn

        torch.manual_seed(42)
        mat = torch.randn(32, 64)
        ortho = zeropower_via_newtonschulz5(mat, steps=5)
        self.assertEqual(ortho.shape, mat.shape)
        # Quintic 5-step Newton-Schulz maps singular values into ~[0.68, 1.15] by design
        sv = torch.linalg.svdvals(ortho)
        self.assertGreater(float(sv.min().item()), 0.65)
        self.assertLess(float(sv.max().item()), 1.25)

        class TinyNet(nn.Module):
            def __init__(self) -> None:
                super().__init__()
                self.tok_emb = nn.Embedding(32, 24)
                self.hidden = nn.Linear(24, 24, bias=False)
                self.norm = nn.LayerNorm(24)
                self.lm_head = nn.Linear(24, 32, bias=False)

            def forward(self, x: torch.Tensor) -> torch.Tensor:
                return self.lm_head(self.norm(torch.relu(self.hidden(self.tok_emb(x)))))

        net = TinyNet()
        opt = build_muon_adamw_optimizer(net, muon_lr=0.02, adamw_lr=3e-3, weight_decay=0.01)
        x = torch.randint(0, 32, (8, 16))
        y = torch.randint(0, 32, (8, 16))
        loss0 = float(nn.functional.cross_entropy(net(x).view(-1, 32), y.view(-1)).item())
        for _ in range(20):
            opt.zero_grad(set_to_none=True)
            loss = nn.functional.cross_entropy(net(x).view(-1, 32), y.view(-1))
            loss.backward()
            opt.step()
        loss1 = float(nn.functional.cross_entropy(net(x).view(-1, 32), y.view(-1)).item())
        self.assertLess(loss1, loss0 * 0.85)


if __name__ == "__main__":
    unittest.main()
