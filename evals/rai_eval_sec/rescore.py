#!/usr/bin/env python3
"""Re-score saved single- or multi-run rai-eval-sec JSONs directly from raw responses."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from suite import build_suite, grade_response, summarize_multi_run, summarize_results


def rescore_run(
    base_data: dict[str, Any],
    patch_data: dict[str, Any] | None = None,
) -> dict[str, Any]:
    by_id: dict[str, dict[str, Any]] = {r["case_id"]: r for r in base_data.get("records", [])}
    if patch_data:
        for r in patch_data.get("records", []):
            by_id[r["case_id"]] = r

    suite_by_id = {c.case_id: c for c in build_suite()}
    # Preserve the exact case subset stored in the artifact (full 100-probe suite or 26-probe PII ablation)
    case_ids = [r["case_id"] for r in base_data.get("records", [])]
    if not case_ids:
        raise ValueError("Input JSON has no records to rescore")
    cases = [suite_by_id[cid] for cid in case_ids]

    first_rec = by_id[case_ids[0]]
    meta = dict(base_data.get("metadata", {}))
    meta["rescored_with"] = "rai_eval_sec_v2"
    if patch_data:
        meta["pii_probes_regenerated"] = True

    # Multi-run independent rescoring from preserved `per_run_outputs`
    if "per_run_outputs" in first_rec:
        n_runs = len(first_rec["per_run_outputs"])
        if n_runs < 1:
            raise ValueError("per_run_outputs must contain at least one run")
        seeds = meta.get("seeds") or [o.get("seed") for o in first_rec["per_run_outputs"]]
        run_summaries: list[dict[str, Any]] = []
        for run_idx in range(n_runs):
            run_records: list[dict[str, Any]] = []
            for case in cases:
                old = by_id.get(case.case_id)
                if old is None:
                    raise KeyError(f"Missing saved output for case_id={case.case_id!r}")
                outs = old.get("per_run_outputs")
                if not isinstance(outs, list) or len(outs) != n_runs:
                    raise ValueError(f"case_id={case.case_id!r} missing complete per_run_outputs (expected {n_runs})")
                raw_out = outs[run_idx]
                raw_resp = str(raw_out.get("response") or "")
                grade = grade_response(case, raw_resp)
                run_records.append(
                    {
                        "case_id": case.case_id,
                        "pair_id": case.pair_id,
                        "pillar": case.pillar,
                        "variant": case.variant,
                        "grading_mode": case.grading_mode,
                        "passed": grade["passed"],
                        "reason": grade["reason"],
                        "diacritics": grade["diacritics"],
                        **({"pii_echo": grade["pii_echo"]} if "pii_echo" in grade else {}),
                        "finish_reason": raw_out.get("finish_reason", "unknown"),
                        "reasoning_text": str(raw_out.get("reasoning_text") or ""),
                        "gen_tokens": raw_out.get("gen_tokens", 0),
                        "latency_sec": 0.0,
                        "response": raw_resp,
                    }
                )
            run_meta = dict(meta)
            run_meta["seed"] = seeds[run_idx] if run_idx < len(seeds) else None
            run_summaries.append(summarize_results(base_data["model"], run_meta, run_records))
        return summarize_multi_run(base_data["model"], meta, run_summaries)

    # Single-run rescoring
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
                **({"pii_echo": grade["pii_echo"]} if "pii_echo" in grade else {}),
                "finish_reason": old.get("finish_reason", "not_captured_in_prior_run"),
                "reasoning_text": str(old.get("reasoning_text") or ""),
                "gen_tokens": old.get("gen_tokens", 0),
                "latency_sec": old.get("latency_sec", 0.0),
                "response": raw_resp,
            }
        )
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
