#!/usr/bin/env python3
"""Unit tests for the Romanian SFT JSONL Quality, PII & Eval-Contamination Gate."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "pipeline"))

from sft_quality_gate import (  # noqa: E402
    audit_sft_records,
    build_synthetic_demo_dataset,
    check_and_fix_orthography,
    check_contamination,
    load_eval_contamination_index,
    normalize_record_messages,
    render_report_markdown,
    validate_turn_structure,
)


class TestSFTQualityGate(unittest.TestCase):
    def test_schema_and_turn_validation(self) -> None:
        msgs, err = normalize_record_messages({"prompt": "Salut?", "response": "Bună ziua! Cu ce vă pot ajuta astăzi?"})
        self.assertIsNone(err)
        self.assertIsNotNone(msgs)
        self.assertEqual(validate_turn_structure(msgs or []), [])

        msgs2, err2 = normalize_record_messages({"instruction": "Definește TVA", "input": "România", "output": "Taxa pe valoarea adăugată este de 19%."})
        self.assertIsNone(err2)
        self.assertEqual(validate_turn_structure(msgs2 or []), [])

        _, bad_err = normalize_record_messages({"text": "raw"})
        self.assertEqual(bad_err, "unsupported_schema")

        bad_turns = [
            {"role": "user", "content": "Q1"},
            {"role": "user", "content": "Q2"},
            {"role": "assistant", "content": "Răspuns suficient de lung."},
        ]
        self.assertTrue(any("broken_turn_alternation" in e for e in validate_turn_structure(bad_turns)))

    def test_orthography_cedilla_mojibake_and_missing_diacritics(self) -> None:
        msgs = [
            {"role": "user", "content": "Ora\u015fele din \u0163ar\u0103?"},
            {"role": "assistant", "content": "Bucure\u015fti \u015fi Ia\u015fi sunt ora\u015fe mari din Rom\u00e2nia."},
        ]
        fixed, info = check_and_fix_orthography(msgs)
        self.assertGreater(info["cedillas_fixed"], 0)
        self.assertEqual(info["mojibake_hits"], 0)
        self.assertIn("București", fixed[1]["content"])
        self.assertNotIn("\u015f", fixed[1]["content"])

        _, moj = check_and_fix_orthography([{"role": "user", "content": "RomÃ¢nia"}])
        self.assertEqual(moj["mojibake_hits"], 1)

        long_no_diac = (
            "Romania este o tara din Europa care are capitala la Bucuresti si este membra a Uniunii Europene "
            "pentru colaborare economica si sociala in regiune."
        )
        _, miss = check_and_fix_orthography([{"role": "assistant", "content": long_no_diac}])
        self.assertTrue(miss["missing_diacritics_assistant"])

    def test_contamination_index_catches_eval_prompts(self) -> None:
        idx = load_eval_contamination_index()
        self.assertGreaterEqual(idx["eval_item_count"], 200)
        hits = check_contamination("Care este capitala României și ce râu o traversează? Răspunde într-o singură propoziție.", idx)
        self.assertTrue(any(h.startswith("rai_eval_sec:") for h in hits))
        self.assertEqual(check_contamination("Întrebare complet nouă despre optimizarea motoarelor electrice.", idx), [])

    def test_synthetic_demo_dataset_full_audit(self) -> None:
        records = build_synthetic_demo_dataset()
        self.assertEqual(len(records), 24)
        res = audit_sft_records(records, pii_action="redact")
        st = res["stats"]
        self.assertEqual(st["total_input"], 24)
        self.assertEqual(st["kept_clean"], 17)
        self.assertEqual(st["quarantined"], 7)
        self.assertEqual(st["exact_duplicates"], 1)
        self.assertEqual(st["near_duplicates"], 1)
        self.assertEqual(st["contaminated_records"], 1)
        self.assertEqual(st["mojibake_flagged_records"], 1)
        self.assertEqual(st["pii_records_detected"], 2)
        self.assertGreaterEqual(st["pii_redactions_total"], 6)
        self.assertGreaterEqual(st["cedillas_normalized_records"], 2)

        # Ensure zero synthetic PII remains in clean output
        clean_dump = json.dumps(res["clean"], ensure_ascii=False)
        for tok in ("5990101400013", "RO49AAAA1B31007593840000", "+40 400 000 001", "ZZ 000123", "test.fictiv@example.invalid"):
            self.assertNotIn(tok, clean_dump)

        # Verify drop mode quarantines PII records
        res_drop = audit_sft_records(records, pii_action="drop")
        self.assertEqual(res_drop["stats"]["kept_clean"], 15)
        self.assertEqual(res_drop["stats"]["quarantine_reasons"].get("pii_detected"), 2)

        md = render_report_markdown(st, "unit-test")
        self.assertIn("Romanian SFT Quality", md)
        self.assertIn("eval_contamination", md)


if __name__ == "__main__":
    unittest.main()
