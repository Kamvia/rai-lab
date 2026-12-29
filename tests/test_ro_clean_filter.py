#!/usr/bin/env python3
"""Unit tests for Ro-Clean-Filter (Issue #7)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "data"))
from ro_clean_filter import clean_romanian_text, filter_documents


GOOD_RO_ARTICLE = (
    "București este capitala și cel mai populat oraș al României, situat în sud-estul țării, "
    "pe malurile râului Dâmbovița. Orașul are o istorie documentată încă din anul 1459, din vremea "
    "domnitorului Vlad Țepeș, și a devenit reședință domnească permanentă a Țării Românești în secolul "
    "al XVII-lea. Astăzi reprezintă principalul centru politic, administrativ, economic, universitar și "
    "cultural al țării, găzduind Parlamentul, Guvernul, Academia Română și numeroase institute de cercetare, "
    "muzee, teatre și parcuri istorice precum Cișmigiu și Herăstrău. Populația metropolitană depășește "
    "două milioane de locuitori, iar economia locală combină servicii tehnologice, industrie și comerț."
)


class TestRoCleanFilter(unittest.TestCase):
    def test_cedillas_and_boilerplate_stripped(self) -> None:
        dirty = (
            "România este în Uniunea Europeană din 2007, cu oraşul Bucureşti şi judeţul Braşov. "
            "^ „copie arhivă”. Arhivat din original la 4 martie 2016. Accesat în 4 martie 2016. "
            "Wikimedia Commons conține materiale multimedia legate de România https://example.org/x"
        )
        cleaned, ced, rem = clean_romanian_text(dirty)
        self.assertGreaterEqual(ced, 4)
        self.assertGreaterEqual(rem, 2)
        self.assertNotIn("ş", cleaned)
        self.assertNotIn("ţ", cleaned)
        self.assertIn("orașul București și județul Brașov", cleaned)
        self.assertNotIn("copie arhivă", cleaned.lower())
        self.assertNotIn("https://", cleaned)

    def test_filter_pipeline_accounting_and_stub_rejection(self) -> None:
        bot_river_stub = (
            "Râul Valea Rea este un curs de apă, afluent al râului Siret. " * 6
            + "Administrația Națională Apelor Române - Cadastrul Apelor - București. "
            + "Institutul de Meteorologie și Hidrologie - Rîurile României - București 1971."
        )
        low_div_spam = ("România țară frumoasă oraș mare țară frumoasă ") * 25
        english_doc = ("This is a long English Wikipedia article without Romanian diacritics. " * 12)
        short_doc = "Prea scurt."

        kept, stats = filter_documents(
            [GOOD_RO_ARTICLE, GOOD_RO_ARTICLE, bot_river_stub, low_div_spam, english_doc, short_doc]
        )
        d = stats.as_dict()
        self.assertTrue(d["accounting_ok"])
        self.assertEqual(d["raw_seen"], 6)
        self.assertEqual(d["kept"], 1)
        self.assertEqual(d["dropped_duplicate"], 1)
        self.assertEqual(d["dropped_bot_stub"], 1)
        self.assertEqual(d["dropped_low_diversity"], 1)
        self.assertEqual(d["dropped_low_diacritics"], 1)
        self.assertEqual(d["dropped_short"], 1)
        self.assertEqual(len(kept), 1)


if __name__ == "__main__":
    unittest.main()
