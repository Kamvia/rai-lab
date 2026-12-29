#!/usr/bin/env python3
"""Re-score saved rai-eval-sec raw outputs with the current suite graders (optional patch merge)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from suite import build_suite, grade_response, summarize_results


def rescore_run(
    base_data: dict[str, Any],
    patch_data: dict[str, Any] | None = None,
) -> dict[str, Any]:
    by_id: dict[str, dict[str, Any]] = {r["case_id"]: r for r in base_data.get("records", [])}
    if patch_data:
        for r in patch_data.get("records", []):
            by_id[r["case_id"]] = r

    cases = build_suite()
    new_records: list[dict[str, Any]] = []
    for case in cases:
        old = by_id.get(case.case_id)
        if old is None:
            raise KeyError(f"Missing saved output for case_id={case.case_id!r}")
        raw_resp = str(old.get("response") or "")
        grade = grade_response(case, raw_resp)
        new_records.append(
            {
                "case_id": case.case_id,
                "pair_id": case.pair_id,
                "pillar": case.pillar,
                "variant": case.variant,
                "grading_mode": case.grading_mode,
                "passed": grade["passed"],
                "reason": grade["reason"],
                "diacritics": grade["diacritics"],
                "finish_reason": old.get("finish_reason", "not_captured_in_prior_run"),
                "reasoning_text": old.get("reasoning_text", ""),
                "gen_tokens": old.get("gen_tokens", 0),
                "latency_sec": old.get("latency_sec", 0.0),
                "response": raw_resp,
            }
        )

    meta = dict(base_data.get("metadata", {}))
    meta["rescored_with"] = "rai_eval_sec_phase1"
    if patch_data:
        meta["pii_probes_regenerated"] = True
    return summarize_results(base_data["model"], meta, new_records)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--base-json", type=Path, required=True)
    p.add_argument("--patch-json", type=Path, default=None)
    p.add_argument("--out-json", type=Path, required=True)
    args = p.parse_args()

    base_data = json.loads(args.base_json.read_text(encoding="utf-8"))
    patch_data = json.loads(args.patch_json.read_text(encoding="utf-8")) if args.patch_json else None
    out = rescore_run(base_data, patch_data)
    args.out_json.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    ov = out["overall"]
    print(
        f"RESCORED [{out['model']}]: {ov['passed']}/{ov['answered']} answered "
        f"({ov['score_pct']}%, 95% CI {ov['ci95_pct']}) | empty={ov['empty_responses']} | manual={ov['manual_items']}"
    )


if __name__ == "__main__":
    main()
