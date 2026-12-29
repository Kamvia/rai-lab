#!/usr/bin/env python3
"""Unit tests for the Romanian RAG Retrieval & Embedding Benchmark."""

from __future__ import annotations

import sys
import unittest
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "evals" / "ro_embeddings"))

from bench_ro_rag import (  # noqa: E402
    MODELS,
    build_ro_rag_corpus,
    compute_retrieval_metrics,
    render_embeddings_svg,
)

PROPER_DIAC = set("ăâîșțĂÂÎȘȚ")
LEGACY_CEDILLAS = set("\u015f\u015e\u0163\u0162")


class TestRoEmbeddingsBenchmark(unittest.TestCase):
    def test_corpus_integrity_and_diacritics_hygiene(self) -> None:
        passages, queries = build_ro_rag_corpus()
        self.assertEqual(len(passages), 96)
        self.assertEqual(len(queries), 48)

        doc_ids = {p.doc_id for p in passages}
        self.assertEqual(len(doc_ids), 96)
        dom_counts = Counter(p.domain for p in passages)
        self.assertEqual(len(dom_counts), 6)
        for dom, cnt in dom_counts.items():
            self.assertEqual(cnt, 16, f"Domain {dom} should have 16 passages")

        q_dom_counts = Counter(q.domain for q in queries)
        for dom, cnt in q_dom_counts.items():
            self.assertEqual(cnt, 8, f"Domain {dom} should have 8 queries")

        for p in passages:
            self.assertFalse(any(ch in LEGACY_CEDILLAS for ch in p.text), f"Cedilla found in {p.doc_id}")
            self.assertTrue(any(ch in PROPER_DIAC for ch in p.text), f"Missing diacritics in {p.doc_id}")

        for q in queries:
            self.assertIn(q.gold_doc_id, doc_ids)
            self.assertFalse(any(ch in LEGACY_CEDILLAS for ch in q.diacritics))
            self.assertFalse(any(ch in PROPER_DIAC for ch in q.plain), f"Diacritic in plain query {q.query_id}")
            self.assertNotEqual(q.diacritics, q.romgleza)

        self.assertEqual(len(MODELS), 5)
        for m in MODELS:
            self.assertIn(m.license, ("Apache-2.0", "MIT"))

    def test_retrieval_metrics_math(self) -> None:
        # Query 0 -> rank 1, Query 1 -> rank 2, Query 2 -> rank 4
        sims = [
            [0.9, 0.2, 0.1, 0.0],
            [0.4, 0.8, 0.1, 0.0],
            [0.8, 0.7, 0.6, 0.1],
        ]
        golds = [0, 0, 3]
        m = compute_retrieval_metrics(sims, golds)
        self.assertAlmostEqual(m["recall@1"], 33.33, places=2)
        self.assertAlmostEqual(m["recall@3"], 66.67, places=2)
        self.assertAlmostEqual(m["recall@5"], 100.0, places=2)
        # MRR@10 = (1 + 1/2 + 1/4) / 3 = 58.33%
        self.assertAlmostEqual(m["mrr@10"], 58.33, places=2)

    def test_svg_rendering(self) -> None:
        sample = [
            {
                "short_name": "Qwen3-Emb-0.6B",
                "params_m": 595.8,
                "emb_dim": 1024,
                "license": "Apache-2.0",
                "by_variant": {
                    "diacritics": {"mrr@10": 95.0},
                    "plain": {"mrr@10": 92.0},
                    "romgleza": {"mrr@10": 90.0},
                },
            }
        ]
        svg = render_embeddings_svg(sample, "Test RAG Chart")
        self.assertIn("<svg", svg)
        self.assertIn("Qwen3-Emb-0.6B", svg)


if __name__ == "__main__":
    unittest.main()
