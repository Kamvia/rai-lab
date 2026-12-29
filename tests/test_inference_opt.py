#!/usr/bin/env python3
"""Unit tests for Issue #9 inference optimization cost model, Markdown & SVG rendering."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmarks"))
from inference_opt_bench import (
    PREFIX_QUESTIONS,
    ROMANIAN_PROMPTS,
    build_markdown,
    enrich_rows,
    eur_per_million_tokens,
    render_svg,
)


class TestInferenceOptBench(unittest.TestCase):
    def test_workload_sizes(self) -> None:
        self.assertEqual(len(ROMANIAN_PROMPTS), 16)
        self.assertEqual(len(PREFIX_QUESTIONS), 16)

    def test_cost_math_and_speedup(self) -> None:
        # At 100 tok/s -> 360,000 tok/h -> 1M tokens takes 2.7778 h -> * 0.35 EUR = 0.9722 EUR
        self.assertAlmostEqual(eur_per_million_tokens(100.0, 0.35), 0.9722, places=4)
        self.assertEqual(eur_per_million_tokens(0.0, 0.35), 0.0)

        rows = enrich_rows(
            [
                {
                    "case_id": "hf_transformers_bf16_c1",
                    "label": "HF transformers bf16 (c=1)",
                    "model": "OpenLLM-Ro/RoLlama3.1-8b-Instruct",
                    "concurrency": 1,
                    "output_tok_per_sec": 15.0,
                    "per_stream_tpot_ms": 66.7,
                    "status": "ok",
                    "sample_output": "Banca Națională a României emite leul.",
                },
                {
                    "case_id": "vllm_bf16_c16",
                    "label": "vLLM bf16 8B (c=16)",
                    "model": "OpenLLM-Ro/RoLlama3.1-8b-Instruct",
                    "concurrency": 16,
                    "output_tok_per_sec": 150.0,
                    "per_stream_tpot_ms": 106.7,
                    "status": "ok",
                    "sample_output": "Banca Națională a României emite leul.",
                },
                {
                    "case_id": "vllm_fp8",
                    "label": "vllm_fp8",
                    "model": "OpenLLM-Ro/RoLlama3.1-8b-Instruct",
                    "concurrency": "-",
                    "status": "unsupported_on_sm121",
                    "error": "kernel not available",
                },
            ]
        )
        self.assertEqual(rows[0]["speedup_vs_hf_bf16"], 1.0)
        self.assertEqual(rows[1]["speedup_vs_hf_bf16"], 10.0)
        self.assertLess(rows[1]["eur_per_1m_tok_selfhosted"], rows[0]["eur_per_1m_tok_selfhosted"])

        report = {
            "gpu": "NVIDIA GB10",
            "compute_capability": "121",
            "total_mem_gb": 130.7,
            "vllm_version": "20260926",
            "torch_version": "2.13.0+cu130",
            "results": rows,
        }
        md = build_markdown(report)
        self.assertIn("10.00×", md)
        self.assertIn("unsupported_on_sm121", md)
        svg = render_svg(rows, "NVIDIA GB10")
        self.assertIn("<svg", svg)
        self.assertIn("150.0 tok/s", svg)


if __name__ == "__main__":
    unittest.main()
