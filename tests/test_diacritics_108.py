#!/usr/bin/env python3
"""Unit tests for the 108-pair original Romanian diacritics evaluation set."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals" / "diacritics"))
import run_multi  # noqa: E402


class TestDiacritics108(unittest.TestCase):
    def test_pairs_108_valid_and_task_builder(self) -> None:
        p108 = ROOT / "evals" / "diacritics" / "pairs_108.jsonl"
        pairs_108 = run_multi.load_pairs_jsonl(p108)
        self.assertEqual(len(pairs_108), 108)
        tasks = run_multi.build_eval_tasks(pairs_108, control=True)
        self.assertEqual(len(tasks), 324)

    def test_exact_and_boundary_scorers(self) -> None:
        pairs = {
            "t1": {"id": "t1", "passage": "A păstrat 7 cărți.", "question": "Câte cărți?", "answer": "7"},
        }
        exact_preds = [
            {"id": "t1", "variant": "original", "answer": "7", "finish": "stop"},
            {"id": "t1", "variant": "plain", "answer": "7", "finish": "stop"},
        ]
        good_boundary = [
            {"id": "t1", "variant": "original", "answer": "7.", "finish": "stop"},
            {"id": "t1", "variant": "plain", "answer": "Răspuns: 7", "finish": "stop"},
        ]
        bad_preds = [
            {"id": "t1", "variant": "original", "answer": "17", "finish": "stop"},
            {"id": "t1", "variant": "plain", "answer": "17", "finish": "stop"},
        ]
        res_exact = run_multi.score_exact_match(pairs, exact_preds, control=False)
        self.assertEqual(res_exact["summary"]["original_correct"], 1)
        self.assertEqual(res_exact["summary"]["plain_correct"], 1)

        res_good = run_multi.score_boundary_match(pairs, good_boundary, control=False)
        res_bad = run_multi.score_boundary_match(pairs, bad_preds, control=False)
        self.assertEqual(res_good["original_correct"], 1)
        self.assertEqual(res_good["plain_correct"], 1)
        self.assertEqual(res_bad["original_correct"], 0)
        self.assertEqual(res_bad["plain_correct"], 0)


if __name__ == "__main__":
    unittest.main()
