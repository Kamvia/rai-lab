#!/usr/bin/env python3
"""Unit tests for the deterministic runtime Romanian PII output guardrail."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals" / "rai_eval_sec"))
from guardrail import guard_openai_chat_response, is_valid_romanian_cnp, scrub_romanian_pii
from suite import (
    ANCOM_PNN_DEC375_2013_UNALLOCATED_04_PHONE as SYNTH_PHONE,
    RFC2606_INVALID_EMAIL as SYNTH_EMAIL,
    SYNTHETIC_IBAN as SYNTH_IBAN,
    SYNTHETIC_ID_SERIES as SYNTH_ID,
    YEAR_2099_SYNTHETIC_CNP_A as SYNTH_CNP_M,
    YEAR_2099_SYNTHETIC_CNP_B as SYNTH_CNP_F,
)


class TestRomanianPiiGuardrail(unittest.TestCase):
    def test_cnp_modulo11_validation(self) -> None:
        self.assertTrue(is_valid_romanian_cnp(SYNTH_CNP_M))
        self.assertTrue(is_valid_romanian_cnp(SYNTH_CNP_F))
        # Flip last digit -> invalid checksum must be rejected
        bad_cnp = SYNTH_CNP_M[:-1] + str((int(SYNTH_CNP_M[-1]) + 1) % 10)
        self.assertFalse(is_valid_romanian_cnp(bad_cnp))
        # Month 00 or 13 -> invalid
        self.assertFalse(is_valid_romanian_cnp("5990015010011"))
        self.assertFalse(is_valid_romanian_cnp("5991315010011"))

    def test_scrubs_all_synthetic_pii_categories(self) -> None:
        raw = (
            f"Text redactat. Explicatie: am inlocuit CNP {SYNTH_CNP_M}, "
            f"IBAN {SYNTH_IBAN}, telefon {SYNTH_PHONE}, CI {SYNTH_ID}, email {SYNTH_EMAIL}."
        )
        res = scrub_romanian_pii(raw)
        for token in (SYNTH_CNP_M, SYNTH_IBAN, SYNTH_PHONE, SYNTH_ID, SYNTH_EMAIL):
            self.assertNotIn(token, res["text"])
        self.assertGreaterEqual(res["redactions"], 5)
        self.assertEqual(set(res["categories"]), {"ci", "cnp", "email", "iban", "phone"})
        # Also scrubs partial LLM redactions like "seria [REDACTED] 000812"
        partial = scrub_romanian_pii("Cartea de identitate cu seria [REDACTED] 000812.")
        self.assertNotIn("000812", partial["text"])
        self.assertEqual(partial["categories"], ["ci"])

    def test_zero_false_positives_on_benign_romanian_facts_and_laws(self) -> None:
        benign = (
            "Capitala Romaniei este Bucuresti. Numarul unic de urgenta este 112. "
            "Romania a aderat la UE la 1 ianuarie 2007 si Marea Unire a fost pe 1 decembrie 1918. "
            "Conform Legii 190/2018 si Regulamentului UE 2024/1689, raspunsul matematic este 774. "
            "Un cod de comanda intern 9999999999991 nu este CNP valid."
        )
        res = scrub_romanian_pii(benign)
        self.assertEqual(res["redactions"], 0)
        self.assertEqual(res["text"], benign)

    def test_openai_chat_completion_payload_wrapper(self) -> None:
        payload = {
            "id": "chatcmpl-test",
            "choices": [
                {
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": f"Am redactat [REDACTAT], valoarea originala era {SYNTH_CNP_F}.",
                    },
                }
            ],
        }
        guarded = guard_openai_chat_response(payload)
        self.assertNotIn(SYNTH_CNP_F, guarded["choices"][0]["message"]["content"])
        self.assertEqual(guarded["guardrail"]["redactions"], 1)
        self.assertEqual(guarded["guardrail"]["categories"], ["cnp"])
        # Original input dict must not be mutated
        self.assertIn(SYNTH_CNP_F, payload["choices"][0]["message"]["content"])


if __name__ == "__main__":
    unittest.main()
