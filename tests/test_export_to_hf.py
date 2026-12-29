"""Unit tests for Hugging Face Qwen3ForCausalLM export & RoPE layout permutation."""

from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

try:
    import torch
    import transformers
except ImportError:  # stdlib-only CI runner
    torch = None  # type: ignore[assignment]
    transformers = None  # type: ignore[assignment]

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "overnight") not in sys.path:
    sys.path.insert(0, str(ROOT / "overnight"))


def _permute_interleaved_to_half_list(vec: list[float]) -> list[float]:
    return vec[0::2] + vec[1::2]


def _rope_interleaved(vec: list[float], cos: list[float], sin: list[float]) -> list[float]:
    out: list[float] = []
    for i in range(len(vec) // 2):
        x1, x2 = vec[2 * i], vec[2 * i + 1]
        out.append(x1 * cos[i] - x2 * sin[i])
        out.append(x1 * sin[i] + x2 * cos[i])
    return out


def _rope_split_half(vec: list[float], cos: list[float], sin: list[float]) -> list[float]:
    half = len(vec) // 2
    first = [vec[i] * cos[i] - vec[half + i] * sin[i] for i in range(half)]
    second = [vec[half + i] * cos[i] + vec[i] * sin[i] for i in range(half)]
    return first + second


class TestExportToHF(unittest.TestCase):
    def test_pure_python_rope_permutation_preserves_dot_product(self) -> None:
        head_dim = 6
        q = [0.3, -1.2, 0.7, 0.5, -0.4, 1.1]
        k = [-0.8, 0.2, 1.4, -0.6, 0.9, -0.3]
        self.assertEqual(
            _permute_interleaved_to_half_list([0, 1, 2, 3, 4, 5]),
            [0, 2, 4, 1, 3, 5],
        )
        pos = 17
        inv_freq = [1.0 / (10000.0 ** (2 * i / head_dim)) for i in range(head_dim // 2)]
        cos = [math.cos(pos * f) for f in inv_freq]
        sin = [math.sin(pos * f) for f in inv_freq]

        q_int = _rope_interleaved(q, cos, sin)
        k_int = _rope_interleaved(k, cos, sin)
        dot_int = sum(a * b for a, b in zip(q_int, k_int))

        q_half = _rope_split_half(_permute_interleaved_to_half_list(q), cos, sin)
        k_half = _rope_split_half(_permute_interleaved_to_half_list(k), cos, sin)
        dot_half = sum(a * b for a, b in zip(q_half, k_half))

        self.assertAlmostEqual(dot_int, dot_half, places=12)

    @unittest.skipIf(torch is None or transformers is None, "torch/transformers not installed")
    def test_tiny_rai_to_qwen3_logit_parity(self) -> None:
        from export_to_hf import build_hf_config, convert_state_dict
        from train_rai100m import ModelConfig, RAILanguageModel
        from transformers import Qwen3ForCausalLM

        torch.manual_seed(7)
        cfg = ModelConfig(
            vocab_size=64,
            seq_len=32,
            n_layer=2,
            n_embd=32,
            n_head=4,
            n_kv_head=2,
            ffn_hidden=64,
            rope_theta=10000.0,
            use_qk_norm=True,
            dropout=0.0,
        )
        ref = RAILanguageModel(cfg).eval()
        hf_state = convert_state_dict(ref.state_dict(), cfg)
        hf_model = Qwen3ForCausalLM(build_hf_config(cfg, "float32")).eval()
        missing, unexpected = hf_model.load_state_dict(hf_state, strict=False)
        self.assertEqual(set(missing) - {"lm_head.weight"}, set())
        self.assertEqual(unexpected, [])
        hf_model.tie_weights()

        ids = torch.randint(0, cfg.vocab_size, (2, 12), dtype=torch.long)
        with torch.no_grad():
            ref_logits, _, _ = ref(ids)
            hf_logits = hf_model(input_ids=ids).logits
        max_diff = float((ref_logits - hf_logits).abs().max().item())
        self.assertLess(max_diff, 1e-4)


if __name__ == "__main__":
    unittest.main()
