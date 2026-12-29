#!/usr/bin/env python3
"""Unit tests for ADR 0002 Blackwell vocabulary-choice math & report generation."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmarks"))
from vocab_choice_blackwell import (
    ADR0005_SHAPES,
    CANDIDATE_TOKENIZERS,
    build_vocab_markdown,
    effective_words_per_sec,
    estimate_adr0005_params,
    render_vocab_svg,
)


class TestVocabChoiceBlackwell(unittest.TestCase):
    def test_effective_words_per_sec_and_param_counts(self) -> None:
        # 1500 tok/s at 1.50 tok/word = 1000 RO words/s
        self.assertAlmostEqual(effective_words_per_sec(1500.0, 1.5), 1000.0, places=2)
        self.assertEqual(effective_words_per_sec(0.0, 1.5), 0.0)

        p64 = estimate_adr0005_params(ADR0005_SHAPES[0], 65536)
        p128 = estimate_adr0005_params(ADR0005_SHAPES[0], 131072)
        self.assertEqual(p64["body_params"], p128["body_params"])
        self.assertEqual(p128["embed_params"], 2 * p64["embed_params"])
        self.assertGreater(p128["embed_share_pct"], p64["embed_share_pct"])

    def test_markdown_and_svg_rendering(self) -> None:
        fert = {
            name: {
                "vocab_actual": vpad,
                "tokens_per_word_ro": 1.45 - 0.02 * i,
                "bytes_per_token_ro": 4.5 + 0.1 * i,
                "words_per_1000_tokens": round(1000.0 / (1.45 - 0.02 * i), 1),
                "strip_diacritics_inflation_pct": 12.0,
                "normalizes_legacy_cedillas": True,
            }
            for i, (name, vpad) in enumerate(CANDIDATE_TOKENIZERS)
        }
        matrix = []
        for shape in ADR0005_SHAPES:
            for name, vpad in CANDIDATE_TOKENIZERS:
                matrix.append(
                    {
                        "shape": shape["name"],
                        "tokenizer": name,
                        "vocab_padded": vpad,
                        "fertility_tok_per_word": fert[name]["tokens_per_word_ro"],
                        "params": estimate_adr0005_params(shape, vpad),
                        "train": {
                            "status": "ok",
                            "train_tok_per_sec": 40000.0,
                            "train_words_per_sec": 28000.0,
                            "lm_head_ce_fwd_share_pct": 15.0,
                        },
                        "decode": {
                            "c1": {"decode_tok_per_sec": 80.0, "decode_words_per_sec": 55.0, "per_stream_tpot_ms": 12.5, "lm_head_share_pct": 18.0},
                            "c16": {"decode_tok_per_sec": 900.0, "decode_words_per_sec": 620.0, "per_stream_tpot_ms": 17.8, "lm_head_share_pct": 22.0},
                        },
                    }
                )
        rep = {
            "gpu": "NVIDIA GeForce RTX 5090",
            "compute_capability": "120",
            "total_mem_gb": 34.2,
            "torch_version": "2.10",
            "fertility": fert,
            "matrix": matrix,
        }
        md = build_vocab_markdown([rep])
        svg = render_vocab_svg([rep])
        self.assertIn("bpe-64k-ro70", md)
        self.assertIn("bpe-128k-ro70", md)
        self.assertIn("<svg", svg)
        self.assertIn("RTX 5090", svg)


if __name__ == "__main__":
    unittest.main()
