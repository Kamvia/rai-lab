#!/usr/bin/env python3
# File: tests/test_tokenization_examples.py
"""Unit tests for the tokenization examples renderer (no downloads)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "benchmarks"))

from tokenization_examples import (  # noqa: E402
    CATEGORY_TITLES,
    EXAMPLES,
    _bytes_to_unicode,
    _decode_bytes,
    render_piece,
    same_text,
    slug,
)

B2U = _bytes_to_unicode()


def byte_level(text_bytes: bytes) -> str:
    return "".join(B2U[b] for b in text_bytes)


class TestTokenizationExamples(unittest.TestCase):
    def test_byte_level_pieces(self) -> None:
        self.assertEqual(render_piece(byte_level(" casă".encode()), True), "·casă")
        whole = "Ș".encode()
        self.assertEqual(render_piece(byte_level(whole[:1]), True), "‹C8›")
        self.assertEqual(render_piece(byte_level(whole[1:]), True), "‹98›")
        self.assertEqual(render_piece(byte_level(b"\n\t"), True), "↵→")

    def test_sentencepiece_pieces(self) -> None:
        self.assertEqual(render_piece("▁țara", False), "·țara")
        self.assertEqual(render_piece("<0xC8>", False), "‹C8›")

    def test_clitic_unit_piece(self) -> None:
        self.assertEqual(render_piece("\ue000s-a\ue001", True), "⟦s-a⟧")

    def test_partial_utf8(self) -> None:
        self.assertEqual(_decode_bytes("aș".encode()[:2]), "a‹C8›")

    def test_same_text_ignores_st_form_only(self) -> None:
        self.assertTrue(same_text("Şi ţara", "Și țara"))
        self.assertFalse(same_text("a  b", "a b"))

    def test_examples_cover_every_category(self) -> None:
        self.assertEqual(set(EXAMPLES), set(CATEGORY_TITLES))
        self.assertGreaterEqual(sum(len(v) for v in EXAMPLES.values()), 100)
        clitic = [t for k, v in EXAMPLES.items() if k.startswith("clitics") for t in v]
        self.assertGreaterEqual(len(clitic), 150)
        self.assertEqual(len(clitic), len(set(clitic)))
        self.assertIn("S\u2013a dus.", EXAMPLES["clitics_variants"])
        self.assertEqual(slug("roen-ent-64k (clitic units)"), "roen-ent-64k-clitic-units")


if __name__ == "__main__":
    unittest.main()
