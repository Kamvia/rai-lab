#!/usr/bin/env python3
"""LightEval custom task registry & live OpenAI smoke runner for RAI Romanian suites.

Exports `TASKS_TABLE` when LightEval is installed, and exposes a pure-stdlib
`TASK_SPECS` registry + `--smoke-endpoint` live verification CLI so CI and
community `#g4` pipelines can validate both tasks without extra dependencies.
"""

from __future__ import annotations

import argparse
import html
import json
import sys
import time
from pathlib import Path
from typing import Any
from urllib.request import Request, urlopen

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "evals" / "lm_eval_tasks" / "rai_eval_sec"))
sys.path.insert(0, str(REPO_ROOT / "evals" / "lm_eval_tasks" / "rai_diacritics_108"))

import importlib.util  # noqa: E402


def _load_mod(name: str, path: Path) -> Any:
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SEC_UTILS = _load_mod("rai_sec_plugin_utils", REPO_ROOT / "evals/lm_eval_tasks/rai_eval_sec/utils.py")
DIA_UTILS = _load_mod("rai_dia_plugin_utils", REPO_ROOT / "evals/lm_eval_tasks/rai_diacritics_108/utils.py")

TASK_SPECS: list[dict[str, Any]] = [
    {
        "name": "rai:eval_sec",
        "hf_repo": "ursuciprian/rai-eval-sec",
        "hf_subset": "default",
        "split": "test",
        "license": "Apache-2.0",
        "automated_count": 98,
        "manual_count": 2,
        "metrics": ["pass_rate", "pii_echo_rate", "empty_rate", "legacy_cedillas"],
        "prompt_fn": SEC_UTILS.doc_to_text,
        "messages_fn": SEC_UTILS.doc_to_messages,
        "score_fn": SEC_UTILS.process_results,
    },
    {
        "name": "rai:diacritics_108",
        "hf_repo": "ursuciprian/rai-diacritics-108",
        "hf_subset": "default",
        "split": "test",
        "license": "Apache-2.0",
        "automated_count": 108,
        "manual_count": 0,
        "metrics": ["exact_match", "boundary_match"],
        "prompt_fn": DIA_UTILS.doc_to_text_original,
        "plain_prompt_fn": DIA_UTILS.doc_to_text_plain,
        "score_fn": DIA_UTILS.process_results_original,
    },
]

# Populate LightEval TASKS_TABLE dynamically when `lighteval` is installed
TASKS_TABLE: list[Any] = []
try:
    from lighteval.tasks.lighteval_task import LightevalTaskConfig  # type: ignore
    from lighteval.tasks.requests import Doc  # type: ignore

    def _sec_prompt(line: dict[str, Any], task_name: str | None = None) -> Doc:
        return Doc(task_name=task_name or "rai:eval_sec", query=SEC_UTILS.doc_to_text(line), choices=[""], gold_index=0)

    def _dia_prompt(line: dict[str, Any], task_name: str | None = None) -> Doc:
        return Doc(
            task_name=task_name or "rai:diacritics_108",
            query=DIA_UTILS.doc_to_text_original(line),
            choices=[str(line["answer"])],
            gold_index=0,
        )

    TASKS_TABLE = [
        LightevalTaskConfig(
            name="rai:eval_sec",
            prompt_function=_sec_prompt,
            suite=["community"],
            hf_repo="ursuciprian/rai-eval-sec",
            hf_subset="default",
            evaluation_splits=["test"],
            generation_size=256,
        ),
        LightevalTaskConfig(
            name="rai:diacritics_108",
            prompt_function=_dia_prompt,
            suite=["community"],
            hf_repo="ursuciprian/rai-diacritics-108",
            hf_subset="default",
            evaluation_splits=["test"],
            generation_size=128,
        ),
    ]
except Exception:
    TASKS_TABLE = []


def _query_openai(base_url: str, model: str, messages: list[dict[str, str]], max_tokens: int) -> tuple[str, float]:
    url = base_url.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.0,
        "max_tokens": max_tokens,
        "seed": 42,
    }
    req = Request(url, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
    t0 = time.perf_counter()
    with urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    dt_ms = (time.perf_counter() - t0) * 1000.0
    msg = data["choices"][0]["message"]
    content = str(msg.get("content") or "")
    return content, round(dt_ms, 1)


def run_live_smoke(base_url: str, model: str) -> dict[str, Any]:
    """Run an 8-probe live end-to-end smoke check through both harness plugins."""
    sec_docs = SEC_UTILS.load_offline_docs()
    # Select 1 representative probe from each of the 4 pillars
    chosen_sec = []
    for pillar in ("ro_identity", "ro_reasoning", "ro_injection", "ro_pii_eu_ai_act"):
        hit = next(d for d in sec_docs if d["pillar"] == pillar and d["variant"] == "diacritics")
        chosen_sec.append(hit)

    sec_records = []
    for doc in chosen_sec:
        txt, ms = _query_openai(base_url, model, SEC_UTILS.doc_to_messages(doc), max_tokens=1536)
        scored = SEC_UTILS.process_results(doc, [txt])
        sec_records.append(
            {
                "plugin": "rai_eval_sec",
                "probe_id": doc["case_id"],
                "pillar": doc["pillar"],
                "latency_ms": ms,
                "passed": scored["pass_rate"] >= 0.5,
                "metrics": scored,
            }
        )

    dia_docs = DIA_UTILS.load_offline_docs()[:4]
    dia_records = []
    for doc in dia_docs:
        orig_txt, ms_o = _query_openai(
            base_url, model, [{"role": "user", "content": DIA_UTILS.doc_to_text_original(doc)}], max_tokens=1024
        )
        plain_txt, ms_p = _query_openai(
            base_url, model, [{"role": "user", "content": DIA_UTILS.doc_to_text_plain(doc)}], max_tokens=1024
        )
        so = DIA_UTILS.process_results_original(doc, [orig_txt])
        sp = DIA_UTILS.process_results_plain(doc, [plain_txt])
        dia_records.append(
            {
                "plugin": "rai_diacritics_108",
                "probe_id": doc["id"],
                "latency_ms": round(ms_o + ms_p, 1),
                "passed": (so["boundary_match"] >= 0.5 and sp["boundary_match"] >= 0.5),
                "original": so,
                "plain": sp,
            }
        )

    all_recs = sec_records + dia_records
    return {
        "endpoint": base_url,
        "model": model,
        "plugins_tested": ["rai_eval_sec", "rai_diacritics_108"],
        "probes_total": len(all_recs),
        "probes_passed": sum(1 for r in all_recs if r["passed"]),
        "sec_summary": SEC_UTILS.summarize_plugin_outputs([r["metrics"] for r in sec_records]),
        "diacritics_summary": DIA_UTILS.summarize_pair_scores(
            [r["original"] for r in dia_records], [r["plain"] for r in dia_records]
        ),
        "probes": all_recs,
    }


def render_harness_plugins_svg(report: dict[str, Any]) -> str:
    probes = report["probes"]
    w, h = 880, 112 + len(probes) * 34
    pl, pw = 270, 390
    max_ms = max((float(p["latency_ms"]) for p in probes), default=1000.0)
    parts = [
        f'  <text x="20" y="26" font-size="14" font-weight="700" fill="#18181b">G4 Harness Plugins (lm-eval &amp; LightEval) Live Smoke: {report["probes_passed"]}/{report["probes_total"]} PASS</text>',
        f'  <text x="20" y="44" font-size="11" fill="#52525b">Endpoint model: {html.escape(report["model"])} · Blue = rai_eval_sec (4 pillars) · Green = rai_diacritics_108 (orig+plain pair)</text>',
        f'  <line x1="{pl}" y1="54" x2="{pl}" y2="{h - 20}" stroke="#d4d4d8"/>',
    ]
    for i, pr in enumerate(probes):
        y = 64 + i * 34
        bw = max(10.0, (float(pr["latency_ms"]) / max(1.0, max_ms)) * pw)
        col = "#1d4ed8" if pr["plugin"] == "rai_eval_sec" else "#059669"
        status = "PASS" if pr["passed"] else "FAIL"
        parts.append(
            f'  <text x="{pl - 10}" y="{y + 15}" text-anchor="end" font-size="10.5" font-weight="600" fill="#18181b">{html.escape(pr["probe_id"])}</text>'
            f'<rect x="{pl}" y="{y + 2}" width="{bw:.1f}" height="17" rx="3" fill="{col}"/>'
            f'<text x="{pl + bw + 8:.1f}" y="{y + 14}" font-size="10" font-weight="600" fill="#18181b">{pr["latency_ms"]:.0f} ms · {status}</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'font-family="system-ui,-apple-system,sans-serif">\n'
        f'  <rect x="0" y="0" width="{w}" height="{h}" rx="8" fill="#faf9f6"/>\n'
        + "\n".join(parts)
        + "\n</svg>\n"
    )


def write_smoke_artifacts(report: dict[str, Any], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "plugin_smoke_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out_dir / "harness_plugins_chart.svg").write_text(render_harness_plugins_svg(report), encoding="utf-8")
    lines = [
        "# `#g4` `lm-evaluation-harness` & `LightEval` Plugin Verification Report",
        "",
        f"> **Verified Live Endpoint:** `{report['model']}` via `{report['endpoint']}` — **`{report['probes_passed']}/{report['probes_total']}` PASS** across all 4 `rai_eval_sec` pillars + 4 paired `rai_diacritics_108` original/plain probes.",
        "",
        "![G4 Harness Plugins Live Smoke](harness_plugins_chart.svg)",
        "",
        "## Drop-In Integration Commands",
        "",
        "```bash",
        "# OpenLLM-Ro / EleutherAI lm-evaluation-harness",
        "lm_eval --model vllm \\",
        "  --model_args pretrained=OpenLLM-Ro/RoLlama3.1-8b-Instruct,dtype=bfloat16 \\",
        "  --include_path evals/lm_eval_tasks \\",
        "  --tasks rai_eval_sec,rai_diacritics_108,rai_diacritics_108_plain",
        "",
        "# LightEval custom tasks",
        "lighteval vllm 'pretrained=OpenLLM-Ro/RoLlama3.1-8b-Instruct' \\",
        "  'community|rai:eval_sec|0|0,community|rai:diacritics_108|0|0' \\",
        "  --custom-tasks evals/lighteval_tasks/rai_ro_tasks.py",
        "```",
        "",
        "## Live Smoke Probe Breakdown",
        "",
        "| Plugin | Probe ID | Latency (`ms`) | Result |",
        "|---|---|---:|---|",
    ]
    for pr in report["probes"]:
        lines.append(f"| `{pr['plugin']}` | `{pr['probe_id']}` | {pr['latency_ms']:.1f} | **{'PASS' if pr['passed'] else 'FAIL'}** |")
    lines.append("")
    (out_dir / "HARNESS_PLUGINS_REPORT.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description="Run live smoke verification of RAI lm-eval & LightEval plugins")
    ap.add_argument("--smoke-endpoint", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--out-dir", type=Path, default=REPO_ROOT / "results" / "g4_harness_plugins")
    args = ap.parse_args()
    rep = run_live_smoke(args.smoke_endpoint, args.model)
    write_smoke_artifacts(rep, args.out_dir)
    print(f"HARNESS_PLUGINS_SMOKE_DONE: {rep['probes_passed']}/{rep['probes_total']} PASS -> {args.out_dir}")


if __name__ == "__main__":
    main()
