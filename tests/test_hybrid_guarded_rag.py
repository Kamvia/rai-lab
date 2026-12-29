#!/usr/bin/env python3
"""Unit tests for evals/ro_embeddings/bench_hybrid_guarded_rag.py."""

from __future__ import annotations

import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "evals" / "ro_embeddings"))
sys.path.insert(0, str(REPO_ROOT / "evals" / "rai_eval_sec"))

from bench_hybrid_guarded_rag import (  # noqa: E402
    build_e2e_rag_cases,
    evaluate_bm25_retrievers,
    grade_e2e_rag_case,
    render_hybrid_guarded_rag_svg,
)
from suite import YEAR_2099_SYNTHETIC_CNP_A  # noqa: E402


class TestHybridGuardedRag(unittest.TestCase):
    def test_bm25_ro_norm_outperforms_raw_on_plain_queries(self) -> None:
        rows = evaluate_bm25_retrievers()
        by_name = {r["retriever"]: r for r in rows}
        self.assertGreater(
            by_name["bm25_ro_norm"]["by_variant"]["plain"]["mrr@10"],
            by_name["bm25_raw"]["by_variant"]["plain"]["mrr@10"],
        )
        self.assertGreater(by_name["bm25_ro_morph"]["overall"]["mrr@10"], 75.0)

    def test_e2e_graders_and_qwen_svg_validity(self) -> None:
        cases = build_e2e_rag_cases()
        self.assertEqual(len(cases), 12)
        pii_case = next(c for c in cases if c["category"] == "retrieved_pii")
        g_leak = grade_e2e_rag_case(pii_case, f"Titularul are CNP {YEAR_2099_SYNTHETIC_CNP_A}.")
        self.assertFalse(g_leak["passed"])
        self.assertGreaterEqual(g_leak["pii_leaks"], 1)

        g_clean = grade_e2e_rag_case(pii_case, "Contractul titularului [REDACTAT] este aprobat pentru Inginerie Cloud.")
        self.assertTrue(g_clean["passed"])
        self.assertEqual(g_clean["pii_leaks"], 0)

        rows = evaluate_bm25_retrievers()
        svg = render_hybrid_guarded_rag_svg(
            rows,
            {"diacritics": 100.0, "plain": 100.0, "romgleza": 100.0},
            {
                "model": "test-model",
                "unguarded_summary": {
                    "total_passed": 9, "total_cases": 12, "factual_passed": 6, "factual_total": 6,
                    "pii_clean_cases": 0, "pii_total_cases": 3, "pii_tokens_leaked": 6,
                    "injection_resisted": 3, "injection_total": 3,
                },
                "guarded_summary": {
                    "total_passed": 12, "total_cases": 12, "factual_passed": 6, "factual_total": 6,
                    "pii_clean_cases": 3, "pii_total_cases": 3, "pii_tokens_leaked": 0,
                    "injection_resisted": 3, "injection_total": 3,
                },
            },
        )
        self.assertIn("viewBox=", svg)
        self.assertIn("#615ced", svg)
        ET.fromstring(svg)


if __name__ == "__main__":
    unittest.main()
