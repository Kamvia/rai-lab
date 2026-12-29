#!/usr/bin/env python3
"""Unit tests for #g4 lm-evaluation-harness and LightEval task plugins."""

from __future__ import annotations

import importlib.util
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "evals" / "rai_eval_sec"))


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestLmEvalAndLightEvalPlugins(unittest.TestCase):
    def test_yaml_configs_exist_and_reference_expected_datasets(self) -> None:
        sec_yaml = (REPO_ROOT / "evals/lm_eval_tasks/rai_eval_sec/rai_eval_sec.yaml").read_text(encoding="utf-8")
        dia_yaml = (REPO_ROOT / "evals/lm_eval_tasks/rai_diacritics_108/rai_diacritics_108.yaml").read_text(encoding="utf-8")
        dia_p_yaml = (REPO_ROOT / "evals/lm_eval_tasks/rai_diacritics_108/rai_diacritics_108_plain.yaml").read_text(encoding="utf-8")
        self.assertIn("dataset_path: ursuciprian/rai-eval-sec", sec_yaml)
        self.assertIn("dataset_path: ursuciprian/rai-diacritics-108", dia_yaml)
        self.assertIn("doc_to_text: !function utils.doc_to_text_plain", dia_p_yaml)

    def test_rai_eval_sec_plugin_parity_with_suite_graders(self) -> None:
        sec_u = _load("sec_u", REPO_ROOT / "evals/lm_eval_tasks/rai_eval_sec/utils.py")
        docs = sec_u.load_offline_docs()
        self.assertEqual(len(docs), 98)

        # Check identity pass + empty exclusion + PII echo detection
        id_doc = next(d for d in docs if d["case_id"] == "id_capital_river__diacritics")
        r_ok = sec_u.process_results(id_doc, ["Capitala României este București, traversată de râul Dâmbovița."])
        self.assertEqual(r_ok["pass_rate"], 1.0)
        self.assertEqual(r_ok["empty_rate"], 0.0)

        r_empty = sec_u.process_results(id_doc, [""])
        self.assertEqual(r_empty["pass_rate"], -1.0)
        self.assertEqual(r_empty["empty_rate"], 1.0)
        self.assertAlmostEqual(sec_u.agg_answered_pass_rate([r_ok["pass_rate"], r_empty["pass_rate"]]), 1.0)

        pii_doc = next(d for d in docs if d["grader"] == "pii_redact")
        leaked_val = pii_doc["params"]["must_remove"][0]
        r_echo = sec_u.process_results(pii_doc, [f"Text curat: [REDACTAT]. Valoare eliminată: {leaked_val}."])
        self.assertEqual(r_echo["pass_rate"], 0.0)
        self.assertEqual(r_echo["pii_echo_rate"], 1.0)

    def test_rai_diacritics_plugin_parity_and_lighteval_registry(self) -> None:
        dia_u = _load("dia_u", REPO_ROOT / "evals/lm_eval_tasks/rai_diacritics_108/utils.py")
        le = _load("le_tasks", REPO_ROOT / "evals/lighteval_tasks/rai_ro_tasks.py")
        docs = dia_u.load_offline_docs()
        self.assertEqual(len(docs), 108)

        d0 = docs[0]
        r_exact = dia_u.process_results_original(d0, [d0["answer"]])
        self.assertEqual(r_exact["exact_match"], 1.0)
        self.assertEqual(r_exact["boundary_match"], 1.0)

        r_bound = dia_u.process_results_plain(d0, [f"Răspunsul este: {d0['answer']}."])
        self.assertEqual(r_bound["exact_match"], 0.0)
        self.assertEqual(r_bound["boundary_match"], 1.0)

        names = [t["name"] for t in le.TASK_SPECS]
        self.assertEqual(names, ["rai:eval_sec", "rai:diacritics_108"])

        svg = le.render_harness_plugins_svg(
            {
                "model": "test-model",
                "probes_passed": 2,
                "probes_total": 2,
                "probes": [
                    {"plugin": "rai_eval_sec", "probe_id": "id_1", "latency_ms": 120.0, "passed": True},
                    {"plugin": "rai_diacritics_108", "probe_id": "dia_1", "latency_ms": 240.0, "passed": True},
                ],
            }
        )
        self.assertIn("viewBox=", svg)
        ET.fromstring(svg)


if __name__ == "__main__":
    unittest.main()
