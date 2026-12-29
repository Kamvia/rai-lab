#!/usr/bin/env python3
"""Unit tests for pipeline/ro_corpus_audit.py (5-gate real corpus hygiene & zero-PII persistence)."""

from __future__ import annotations

import json
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "pipeline"))
sys.path.insert(0, str(REPO_ROOT / "evals" / "rai_eval_sec"))

from ro_corpus_audit import audit_text_documents, render_real_corpus_audit_svg  # noqa: E402
from sft_quality_gate import load_eval_contamination_index  # noqa: E402
from suite import RFC2606_INVALID_EMAIL, YEAR_2099_SYNTHETIC_CNP_A  # noqa: E402


class TestRoCorpusAudit(unittest.TestCase):
    def test_audit_counts_hygiene_and_never_stores_raw_pii(self) -> None:
        idx = load_eval_contamination_index()
        docs = [
            f"Aceasta este o şcoală din România cu contact {RFC2606_INVALID_EMAIL} și CNP {YEAR_2099_SYNTHETIC_CNP_A}.",
            "Aceasta este o propozitie lunga fara diacritice scrisa complet in ascii pentru a testa pragul minim de diacritice in limba romana contemporana.",
            "Aceasta este o propozitie lunga fara diacritice scrisa complet in ascii pentru a testa pragul minim de diacritice in limba romana contemporana.",
        ]
        meta = {
            "id": "synthetic_ro",
            "label": "Synthetic Test RO",
            "dataset": "local/test",
            "config": "default",
            "split": "train",
            "license": "Apache-2.0",
        }
        res = audit_text_documents(meta, docs, idx)
        self.assertEqual(res["docs_audited"], 3)
        self.assertEqual(res["cedilla_docs"], 1)
        self.assertEqual(res["pii_docs"], 1)
        self.assertGreaterEqual(res["pii_tokens_total"], 2)
        self.assertEqual(res["exact_dups"], 1)
        self.assertFalse(res["raw_text_stored"])
        # Hard guarantee: zero raw PII strings serialized in JSON output
        dumped = json.dumps(res)
        self.assertNotIn(YEAR_2099_SYNTHETIC_CNP_A, dumped)
        self.assertNotIn(RFC2606_INVALID_EMAIL, dumped)

        svg = render_real_corpus_audit_svg(
            {"docs_per_corpus": 3, "eval_items_indexed": idx["eval_item_count"], "corpora": [res]}
        )
        self.assertIn("viewBox=", svg)
        self.assertIn("#615ced", svg)
        ET.fromstring(svg)


if __name__ == "__main__":
    unittest.main()
