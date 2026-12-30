#!/usr/bin/env python3
# File: tests/test_ro_tokenizer_bakeoff_large.py
"""Unit tests for the large held-out Romanian + English tokenizer bake-off."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "benchmarks"))

from ro_tokenizer_bakeoff_large import RO_DOMAINS, load_sets, read_jsonl, render_markdown  # noqa: E402


class TestLargeTokenizerBakeoff(unittest.TestCase):
    def test_read_jsonl_skips_bad_rows_and_respects_limit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.jsonl"
            rows = [{"text": "abc"}, {"text": ""}, {"other": 1}, {"text": "defgh"}, {"text": "ij"}]
            path.write_text("\n".join(json.dumps(r) for r in rows) + "\n\n", encoding="utf-8")
            self.assertEqual(read_jsonl(path), ["abc", "defgh", "ij"])
            self.assertEqual(read_jsonl(path, limit=4), ["abc", "defgh"])

    def test_load_sets_requires_every_domain(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            en = root / "en.jsonl"
            en.write_text(json.dumps({"text": "hello world"}) + "\n", encoding="utf-8")
            with self.assertRaises(SystemExit):
                load_sets(root, en)
            for dom in RO_DOMAINS:
                (root / f"{dom}.jsonl").write_text(json.dumps({"text": "Țara și școala."}) + "\n", encoding="utf-8")
            self.assertEqual(sorted(load_sets(root, en)), sorted([*RO_DOMAINS, "en"]))

    def test_markdown_render(self) -> None:
        stats = {k: {"docs": 1, "chars": 100, "words": 20} for k in (*RO_DOMAINS, "en")}
        row = {
            "label": "roen-128k",
            "vocab_size": 128000,
            "ro_tok_per_word": 1.5888,
            "tokens_per_word": {k: 1.5 for k in (*RO_DOMAINS, "en")},
            "chars_per_token": {k: 4.0 for k in (*RO_DOMAINS, "en")},
            "lossy_docs": 0,
        }
        md = render_markdown([row], stats)
        self.assertIn("roen-128k", md)
        self.assertIn("RO_TOKENIZER_BAKEOFF_G2_REPORT.md", md)


if __name__ == "__main__":
    unittest.main()
