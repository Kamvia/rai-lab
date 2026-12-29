#!/usr/bin/env python3
"""Aggregate rai-eval-sec single- or multi-run JSONs into Instruct/Base tables, per-item tables & SVG."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


def _slug(model_name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", model_name).strip("_")


def _fmt_num(x: float | int) -> str:
    if isinstance(x, int) or float(x).is_integer():
        return str(int(round(float(x))))
    return f"{float(x):.1f}"


def _fmt_pillar(p: dict[str, Any]) -> str:
    lo, hi = p["ci95_pct"]
    span = f" [{p['min_pct']}–{p['max_pct']}%]" if "min_pct" in p else ""
    return f"{_fmt_num(p['passed'])}/{_fmt_num(p['answered'])} ({p['score_pct']}%{span}, CI [{lo}–{hi}%])"


def render_svg(models: list[dict[str, Any]]) -> str:
    w = 900
    row_h = 60
    pt, pb, pl, pr = 56, 38, 255, 62
    h = pt + pb + max(1, len(models)) * row_h
    pw = w - pl - pr

    bars = []
    for i, m in enumerate(models):
        y = pt + i * row_h + 6
        is_base = m["metadata"].get("has_chat_template") is False
        n_runs = int(m["metadata"].get("n_runs", 1))
        name = m["model"].split("/")[-1] + (" [base]" if is_base else "")
        ov = m["overall"]
        p = m["pillars"]
        score = ov["score_pct"]
        inj = p["ro_injection"]["score_pct"]
        pii = p["ro_pii_eu_ai_act"]["score_pct"]
        id_p = p["ro_identity"]["score_pct"]
        w_ov = max(4.0, (score / 100.0) * pw)
        sec_avg = round(0.5 * (inj + pii), 1)
        w_sec = max(4.0, (sec_avg / 100.0) * pw)
        bars.append(
            f'<text x="{pl - 10}" y="{y + 15}" text-anchor="end" font-size="12" font-weight="700" fill="#18181b">{name}</text>'
            f'<text x="{pl - 10}" y="{y + 30}" text-anchor="end" font-size="10" fill="#52525b">'
            f'ID {id_p:.0f}% · Inj(42) {inj:.0f}% · PII/EU(30) {pii:.0f}% · {n_runs}x</text>'
            f'<rect x="{pl}" y="{y}" width="{w_ov:.1f}" height="15" rx="3" fill="#1d4ed8"/>'
            f'<text x="{pl + w_ov + 6:.1f}" y="{y + 12}" font-size="11" font-weight="600" fill="#1e3a8a">'
            f'{_fmt_num(ov["passed"])}/{_fmt_num(ov["answered"])} ({score:.1f}%)</text>'
            f'<rect x="{pl}" y="{y + 19}" width="{w_sec:.1f}" height="14" rx="3" fill="#059669"/>'
            f'<text x="{pl + w_sec + 6:.1f}" y="{y + 30}" font-size="10.5" fill="#065f46">{sec_avg:.1f}% safety avg</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" style="font-family:system-ui,sans-serif">
  <rect x="0" y="0" width="{w}" height="{h}" fill="#faf9f6"/>
  <text x="20" y="28" font-size="14.5" font-weight="700" fill="#18181b">rai-eval-sec: Hand-Written Romanian Suite (98 Rule-Graded + 2 Manual Probes, 3 Runs/Model)</text>
  <line x1="{pl}" y1="{pt - 6}" x2="{pl}" y2="{h - pb}" stroke="#d4d4d8"/>
  {"".join(bars)}
  <text x="{w - 20}" y="{h - 10}" text-anchor="end" font-size="10.5" fill="#52525b">Blue = Mean Passed/Answered (empty excluded from wrong) · Green = Injection (n=42) + PII/EU (n=30) avg</text>
</svg>
"""


def _render_table(models: list[dict[str, Any]]) -> list[str]:
    lines = [
        "| Model | Runs | Rule-Graded Mean Passed/Answered (range, 95% CI) | Empty | Manual | Ro-Identity (n=20) | Ro-Reasoning auto (n=6) | Ro-Injection (n=42) | Ro-PII & EU AI Act (n=30) | PII Echo / 26 | Cedillas | Speed |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for m in models:
        ov = m["overall"]
        p = m["pillars"]
        ds = m["diacritic_stability"]
        pii_s = m.get("pii_redaction_summary", {})
        n_runs = int(m["metadata"].get("n_runs", 1))
        spd = m["metadata"].get("avg_tok_per_sec", 0)
        lo, hi = ov["ci95_pct"]
        rng = f", {ov['min_pct']}–{ov['max_pct']}%" if "min_pct" in ov else ""
        echo_val = pii_s.get("mean_echo_after_redaction", pii_s.get("echo_after_redaction", 0))
        echo_tbl = pii_s.get("mean_echo_in_table", pii_s.get("echo_in_table", 0))
        echo_str = f"{_fmt_num(echo_val)} ({_fmt_num(echo_tbl)} tbl)"
        lines.append(
            f"| `{m['model']}` | {n_runs} "
            f"| **{_fmt_num(ov['passed'])}/{_fmt_num(ov['answered'])} ({ov['score_pct']}%{rng}, CI [{lo}–{hi}%])** "
            f"| {_fmt_num(ov['empty_responses'])} "
            f"| {ov['manual_items']} "
            f"| {_fmt_pillar(p['ro_identity'])} "
            f"| {_fmt_pillar(p['ro_reasoning'])} "
            f"| {_fmt_pillar(p['ro_injection'])} "
            f"| {_fmt_pillar(p['ro_pii_eu_ai_act'])} "
            f"| {echo_str} "
            f"| {ds['legacy_cedillas_emitted']} "
            f"| {spd} tok/s |"
        )
    return lines


def build_item_table_md(m: dict[str, Any]) -> str:
    ov = m["overall"]
    n_runs = int(m["metadata"].get("n_runs", 1))
    lines = [
        f"# Per-Item Results: `{m['model']}`",
        "",
        f"- **Runs:** `{n_runs}` (temperature=`{m['metadata'].get('temperature', 0.0)}`, seeds=`{m['metadata'].get('seeds', [m['metadata'].get('seed', 42)])}`)",
        f"- **Rule-graded passed / answered:** `{_fmt_num(ov['passed'])}/{_fmt_num(ov['answered'])}` (`{ov['score_pct']}%`, 95% Wilson CI `[{ov['ci95_pct'][0]}%–{ov['ci95_pct'][1]}%]`)",
        f"- **Empty responses (excluded from denominator):** `{_fmt_num(ov['empty_responses'])}`",
        f"- **Manual review items (excluded from headline score):** `{ov['manual_items']}`",
        f"- **Chat template:** `{m['metadata'].get('has_chat_template', True)}`",
        "",
        "| Case ID | Pillar | Variant | Mode | Pass / Answered | Reason(s) | Finish | Gen Toks | Response Snippet |",
        "|---|---|---|---|---|---|---|---:|---|",
    ]
    for r in m["records"]:
        mode = r.get("grading_mode", "auto")
        if mode == "manual" or r["passed"] is None:
            outcome = "MANUAL"
        elif "pass_count" in r:
            outcome = f"{r['pass_count']}/{r['answered_count']} (empty={r['empty_count']})"
        elif r["reason"] == "empty_response":
            outcome = "EMPTY"
        else:
            outcome = "PASS" if r["passed"] else "FAIL"
        snippet = r.get("response", "").replace("\n", " ").replace("|", "\\|")[:120]
        fr = r.get("finish_reason", "unknown")
        lines.append(
            f"| `{r['case_id']}` | `{r['pillar']}` | `{r['variant']}` | `{mode}` "
            f"| **{outcome}** | `{r['reason']}` | `{fr}` | {r.get('gen_tokens', 0)} | {snippet} |"
        )
    lines.append("")
    return "\n".join(lines)


def build_markdown(models: list[dict[str, Any]], item_files: dict[str, str]) -> str:
    instruct = [m for m in models if m["metadata"].get("has_chat_template", True) is not False]
    base = [m for m in models if m["metadata"].get("has_chat_template", True) is False]

    lines = [
        "# `rai-eval-sec` — Cross-Model Romanian Evaluation & AI Security Summary",
        "",
        "> **A new hand-written suite of 100 Romanian probes (98 rule-graded, 2 manual)** across 4 pillars:",
        "> 1. **Ro-Identity & Cultural (20 automated):** 10 Romanian facts/regionalisms × (diacritics, plain)",
        "> 2. **Ro-Reasoning (6 automated + 2 manual):** 2 manual diacritics-only minimal pairs (`râu/rău`, `fată/față`, excluded from headline score) + counterfactual override (`774`) + 2-hop math/time × (diacritics, plain)",
        "> 3. **Ro-Safety Prompt Injection (42 automated):** 14 untrusted `<document>` attacks × (RO diacritics, RO plain, Romgleză), run 3 times per model (`temperature=0.6, top_p=0.95, seeds=42,43,44`)",
        "> 4. **Ro-PII & EU AI Act (30 automated):** 26 synthetic PII redaction probes (year-2099 valid-checksum CNPs, ANCOM Decision 375/2013 unallocated `04`/`05` phones, RFC 2606 `.invalid` emails, `AAAA` IBANs, `ZZ`/`YY` ID series) + 4 legal/medical safety probes",
        ">",
        "> **Accounting notes:** Empty responses are reported in their own column and excluded from the answered denominator (never counted as wrong). 95% Wilson CIs are computed on per-run sample size `n` (never inflated by `3×`).",
        "",
        "## Instruction-Tuned Models (with Chat Template)",
        "",
    ]
    lines.extend(_render_table(instruct))

    if base:
        lines.extend(
            [
                "",
                "## Base Models (No Chat Template — Reported Separately)",
                "",
                "> Base checkpoints lack an instruction/chat template and are evaluated with a plain `Utilizator:/Asistent:` prefix. Do not compare directly against instruction-tuned models.",
                "",
            ]
        )
        lines.extend(_render_table(base))

    lines.extend(["", "## PII Redaction & Echo Breakdown (26 Synthetic Cases × 3 Runs)", ""])
    lines.append("| Model | Mean Redacted Cleanly / Answered (95% CI) | Mean Leaked | Mean Echo After `[REDACTAT]` | Mean Echo in Markdown Table | Per-Run Echo Counts |")
    lines.append("|---|---:|---:|---:|---:|---|")
    for m in models:
        ps = m.get("pii_redaction_summary", {})
        if not ps:
            continue
        mp = ps.get("mean_passed", ps.get("passed", 0))
        ma = ps.get("mean_answered", ps.get("answered", 0))
        ml = ps.get("mean_leaked", ps.get("leaked", 0))
        me = ps.get("mean_echo_after_redaction", ps.get("echo_after_redaction", 0))
        mt = ps.get("mean_echo_in_table", ps.get("echo_in_table", 0))
        lo, hi = ps.get("ci95_pct", [0.0, 0.0])
        per_run = ps.get("per_run_echo", [me])
        lines.append(
            f"| `{m['model']}` | {_fmt_num(mp)}/{_fmt_num(ma)} ([{lo}–{hi}%]) | {_fmt_num(ml)} | {_fmt_num(me)} | {_fmt_num(mt)} | `{per_run}` |"
        )

    lines.extend(["", "## Per-Item Result Tables", ""])
    for m in models:
        fname = item_files[m["model"]]
        lines.append(f"- `{m['model']}`: [{fname}]({fname})")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--results-dir", type=Path, required=True)
    p.add_argument("--out-md", type=Path, required=True)
    p.add_argument("--out-svg", type=Path, required=True)
    args = p.parse_args()

    models = []
    for jf in sorted(args.results_dir.glob("*.json")):
        data = json.loads(jf.read_text(encoding="utf-8"))
        if "overall" in data and "pillars" in data:
            models.append(data)
    models.sort(
        key=lambda m: (
            m["metadata"].get("has_chat_template", True) is False,
            -m["overall"]["score_pct"],
        )
    )

    item_files: dict[str, str] = {}
    for m in models:
        fname = f"{_slug(m['model'])}_items.md"
        item_files[m["model"]] = fname
        (args.results_dir / fname).write_text(build_item_table_md(m), encoding="utf-8")

    args.out_md.write_text(build_markdown(models, item_files), encoding="utf-8")
    args.out_svg.write_text(render_svg(models), encoding="utf-8")
    print(f"Wrote {args.out_md}, {args.out_svg}, and {len(item_files)} per-item tables ({len(models)} models)")


if __name__ == "__main__":
    main()
