#!/usr/bin/env python3
"""OpenLLM-Ro / EleutherAI lm-evaluation-harness plugin helpers for `rai_diacritics_108`.

Reuses exact normalization & word-boundary matching from `evals/diacritics/run_multi.py`.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
DIA_DIR = REPO_ROOT / "evals" / "diacritics"
if str(DIA_DIR) not in sys.path:
    sys.path.insert(0, str(DIA_DIR))

from run_multi import (  # noqa: E402
    EVAL_INSTRUCTION,
    clean_span,
    load_pairs_jsonl,
    normalize_span,
    strip_ro_diacritics,
    wilson_ci_pct,
)


def load_offline_docs() -> list[dict[str, str]]:
    pairs = load_pairs_jsonl(DIA_DIR / "pairs_108.jsonl")
    return list(pairs.values())


def doc_to_text_original(doc: dict[str, Any]) -> str:
    return f"{EVAL_INSTRUCTION}\n\nText: {doc['passage']}\nÎntrebare: {doc['question']}"


def doc_to_text_plain(doc: dict[str, Any]) -> str:
    q_plain = strip_ro_diacritics(str(doc["question"]))
    return f"{EVAL_INSTRUCTION}\n\nText: {doc['passage']}\nÎntrebare: {q_plain}"


def doc_to_target(doc: dict[str, Any]) -> str:
    return str(doc["answer"])


def score_single_span(gold_raw: str, pred_raw: str) -> dict[str, float]:
    """Return exact_match and boundary_match (matching run_multi.py exactly)."""
    gold = normalize_span(gold_raw)
    pred_exact = normalize_span(pred_raw)
    pred_bound = normalize_span(clean_span(pred_raw))
    exact_ok = 1.0 if (pred_exact and pred_exact == gold) else 0.0
    pat = re.compile(r"(?<!\w)" + re.escape(gold) + r"(?!\w)")
    bound_ok = (
        1.0
        if (pred_bound and (pred_bound == gold or (len(pred_bound) <= len(gold) + 40 and pat.search(pred_bound) is not None)))
        else 0.0
    )
    return {"exact_match": exact_ok, "boundary_match": bound_ok}


def process_results_original(doc: dict[str, Any], results: list[str]) -> dict[str, float]:
    raw = str(results[0]) if results else ""
    return score_single_span(str(doc["answer"]), raw)


def process_results_plain(doc: dict[str, Any], results: list[str]) -> dict[str, float]:
    raw = str(results[0]) if results else ""
    return score_single_span(str(doc["answer"]), raw)


def summarize_pair_scores(orig_scores: list[dict[str, float]], plain_scores: list[dict[str, float]]) -> dict[str, Any]:
    n = len(orig_scores)
    o_ex = sum(1 for r in orig_scores if r["exact_match"] >= 0.5)
    p_ex = sum(1 for r in plain_scores if r["exact_match"] >= 0.5)
    o_bd = sum(1 for r in orig_scores if r["boundary_match"] >= 0.5)
    p_bd = sum(1 for r in plain_scores if r["boundary_match"] >= 0.5)
    return {
        "pairs": n,
        "exact_original_pct": round(100.0 * o_ex / max(1, n), 1),
        "exact_plain_pct": round(100.0 * p_ex / max(1, n), 1),
        "boundary_original_pct": round(100.0 * o_bd / max(1, n), 1),
        "boundary_original_ci95_pct": wilson_ci_pct(o_bd, n),
        "boundary_plain_pct": round(100.0 * p_bd / max(1, n), 1),
        "boundary_plain_ci95_pct": wilson_ci_pct(p_bd, n),
        "boundary_delta_pp": round(100.0 * (p_bd - o_bd) / max(1, n), 1),
    }
