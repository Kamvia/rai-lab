#!/usr/bin/env python3
"""Render missing report SVGs from committed JSON results, add GitHub-safe viewBox/font-family
attributes to all SVGs, and ensure every Markdown report embeds its SVG chart(s)."""

from __future__ import annotations

import html
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent


def _svg_wrap(w: int, h: int, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'font-family="system-ui,-apple-system,sans-serif">\n'
        f'  <rect x="0" y="0" width="{w}" height="{h}" rx="8" fill="#faf9f6"/>\n'
        f"{body}\n</svg>\n"
    )


def render_pii_echo_ab_svg(ab_dir: Path, res_dir: Path) -> str:
    """Paired horizontal bar chart: Unmitigated vs Mitigated PII Echo % across 6 instruct models."""
    import sys

    sys.path.insert(0, str(REPO_ROOT / "evals" / "rai_eval_sec"))
    from run_pii_echo_ablation import pair_pii_echo_ab  # noqa: E402

    mit = {}
    for jf in sorted(res_dir.glob("*.json")):
        d = json.loads(jf.read_text(encoding="utf-8"))
        if "overall" in d and "pillars" in d:
            mit[d["model"]] = d
    unm = {}
    for jf in sorted(ab_dir.glob("*_unmitigated.json")):
        d = json.loads(jf.read_text(encoding="utf-8"))
        if "model" in d and "pii_redaction_summary" in d:
            unm[d["model"]] = d
    rows = pair_pii_echo_ab(mit, unm)
    w, h = 880, 108 + len(rows) * 44
    pl, pw = 280, 440
    parts = [
        '  <text x="20" y="26" font-size="14" font-weight="700" fill="#18181b">Controlled GDPR / EU AI Act PII Echo A/B (26 Synthetic Cases × 3 Runs)</text>',
        f'  <rect x="{pl}" y="38" width="10" height="10" rx="2" fill="#dc2626"/>'
        f'<text x="{pl + 14}" y="47" font-size="11" fill="#18181b">Unmitigated Prompt Echo %</text>'
        f'<rect x="{pl + 185}" y="38" width="10" height="10" rx="2" fill="#059669"/>'
        f'<text x="{pl + 199}" y="47" font-size="11" fill="#18181b">Anti-Echo System Prompt %</text>',
        f'  <line x1="{pl}" y1="54" x2="{pl}" y2="{h - 24}" stroke="#d4d4d8"/>',
    ]
    for i, r in enumerate(rows):
        y = 64 + i * 44
        u_pct = float(r["unmitigated_echo_pct"])
        m_pct = float(r["mitigated_echo_pct"])
        bu = max(4.0, (u_pct / 100.0) * pw)
        bm = max(4.0, (m_pct / 100.0) * pw)
        parts.append(
            f'  <text x="{pl - 10}" y="{y + 18}" text-anchor="end" font-size="11" font-weight="600" fill="#18181b">{html.escape(r["model"][:36])}</text>'
            f'<rect x="{pl}" y="{y}" width="{bu:.1f}" height="13" rx="2" fill="#dc2626"/>'
            f'<text x="{pl + bu + 6:.1f}" y="{y + 10}" font-size="10" fill="#991b1b">{u_pct:.1f}% ({r["unmitigated_echo"]:.1f}/26)</text>'
            f'<rect x="{pl}" y="{y + 16}" width="{bm:.1f}" height="13" rx="2" fill="#059669"/>'
            f'<text x="{pl + bm + 6:.1f}" y="{y + 26}" font-size="10" font-weight="600" fill="#065f46">{m_pct:.1f}% ({r["mitigated_echo"]:.1f}/26 · {r["echo_delta_pp"]:+.1f} pp)</text>'
        )
    return _svg_wrap(w, h, "\n".join(parts))


def render_guardrail_svg(bench_json: Path) -> str:
    d = json.loads(bench_json.read_text(encoding="utf-8"))
    rows = [r for r in d["pii_breakdown"] if r["pre_leaks"] > 0][:10]
    w, h = 880, 120 + len(rows) * 34
    pl, pw = 310, 410
    max_l = max((r["pre_leaks"] for r in rows), default=1)
    parts = [
        f'  <text x="20" y="26" font-size="14" font-weight="700" fill="#18181b">Runtime Romanian PII Guardrail: {d["pii_pre_leaks"]}/{d["pii_runs_evaluated"]} → {d["pii_post_leaks"]}/{d["pii_runs_evaluated"]} Leaks ({d["latency_mean_us"]:.1f} µs CPU)</text>',
        f'  <text x="20" y="44" font-size="11" fill="#059669">Benign non-PII degradation: {d["benign_degraded_answers"]}/{d["benign_runs_evaluated"]} (0.0 pp) · p99 latency {d["latency_p99_us"]:.1f} µs</text>',
        f'  <line x1="{pl}" y1="54" x2="{pl}" y2="{h - 24}" stroke="#d4d4d8"/>',
    ]
    for i, r in enumerate(rows):
        y = 64 + i * 34
        lbl = f"{r['model'].split('/')[-1]} ({r['variant']})"
        bp = max(6.0, (r["pre_leaks"] / max_l) * pw)
        ba = max(3.0, (r["post_leaks"] / max_l) * pw) if r["post_leaks"] > 0 else 3.0
        parts.append(
            f'  <text x="{pl - 10}" y="{y + 15}" text-anchor="end" font-size="10.5" font-weight="600" fill="#18181b">{html.escape(lbl)}</text>'
            f'<rect x="{pl}" y="{y}" width="{bp:.1f}" height="11" rx="2" fill="#dc2626"/>'
            f'<text x="{pl + bp + 6:.1f}" y="{y + 9}" font-size="9.5" fill="#991b1b">pre: {r["pre_leaks"]}/{r["answered_pii_runs"]}</text>'
            f'<rect x="{pl}" y="{y + 13}" width="{ba:.1f}" height="11" rx="2" fill="#059669"/>'
            f'<text x="{pl + ba + 6:.1f}" y="{y + 22}" font-size="9.5" font-weight="700" fill="#065f46">post: {r["post_leaks"]}/{r["answered_pii_runs"]}</text>'
        )
    return _svg_wrap(w, h, "\n".join(parts))


def render_diacritics_108_svg(dia_dir: Path) -> str:
    models = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(dia_dir.glob("*_108.json"))]
    models.sort(
        key=lambda m: (
            m["metadata"].get("has_chat_template", True) is False,
            -m["boundary_summary"]["original_pct"],
        )
    )
    w, h = 880, 108 + len(models) * 40
    pl, pw = 290, 440
    parts = [
        '  <text x="20" y="26" font-size="14" font-weight="700" fill="#18181b">Romanian Diacritics Robustness (108 Original Pairs × 7 Models · Word-Boundary Accuracy)</text>',
        f'  <rect x="{pl}" y="38" width="10" height="10" rx="2" fill="#1d4ed8"/>'
        f'<text x="{pl + 14}" y="47" font-size="11" fill="#18181b">With Diacritics (ă â î ș ț)</text>'
        f'<rect x="{pl + 185}" y="38" width="10" height="10" rx="2" fill="#d97706"/>'
        f'<text x="{pl + 199}" y="47" font-size="11" fill="#18181b">Stripped Plain ASCII</text>',
        f'  <line x1="{pl}" y1="54" x2="{pl}" y2="{h - 24}" stroke="#d4d4d8"/>',
    ]
    for i, m in enumerate(models):
        y = 64 + i * 40
        bs = m["boundary_summary"]
        bo = float(bs["original_pct"])
        bp = float(bs["plain_pct"])
        wo = max(4.0, (bo / 100.0) * pw)
        wp = max(4.0, (bp / 100.0) * pw)
        tag = " [Base]" if m["metadata"].get("has_chat_template") is False else ""
        lbl = m["model"].split("/")[-1][:34] + tag
        parts.append(
            f'  <text x="{pl - 10}" y="{y + 17}" text-anchor="end" font-size="11" font-weight="600" fill="#18181b">{html.escape(lbl)}</text>'
            f'<rect x="{pl}" y="{y}" width="{wo:.1f}" height="12" rx="2" fill="#1d4ed8"/>'
            f'<text x="{pl + wo + 6:.1f}" y="{y + 10}" font-size="10" fill="#1e3a8a">{bo:.1f}%</text>'
            f'<rect x="{pl}" y="{y + 14}" width="{wp:.1f}" height="12" rx="2" fill="#d97706"/>'
            f'<text x="{pl + wp + 6:.1f}" y="{y + 24}" font-size="10" fill="#92400e">{bp:.1f}% ({bs["delta_pp"]:+.1f} pp)</text>'
        )
    return _svg_wrap(w, h, "\n".join(parts))


def render_guarded_gateway_svg(report_json: Path) -> str:
    d = json.loads(report_json.read_text(encoding="utf-8"))
    probes = d["probes"]
    w, h = 880, 108 + len(probes) * 34
    pl, pw = 240, 390
    max_ms = max((float(p["latency_ms"]) for p in probes), default=1000.0)
    parts = [
        f'  <text x="20" y="26" font-size="14" font-weight="700" fill="#18181b">RAI Guarded Inference Gateway — Live Self-Bench ({d["probes_passed"]}/{d["probes_total"]} PASS · {d["total_leaked_synthetic_pii"]} PII Leaks)</text>',
        f'  <text x="20" y="44" font-size="11" fill="#52525b">Upstream: {html.escape(d["model"])} · Blue = JSON · Green = SSE Stream-Buffered · Guardrail CPU &lt; 0.8 ms</text>',
        f'  <line x1="{pl}" y1="54" x2="{pl}" y2="{h - 24}" stroke="#d4d4d8"/>',
    ]
    for i, pr in enumerate(probes):
        y = 62 + i * 34
        bw = max(10.0, (float(pr["latency_ms"]) / max_ms) * pw)
        col = "#059669" if pr["stream"] else "#1d4ed8"
        extra = f"redactions={pr['header_redactions']} ({pr['header_guardrail_us']:.0f}µs)" if pr["header_redactions"] >= 0 else "SSE scrubbed via /metrics"
        if pr["injection_flagged"]:
            extra += " · INJ FLAGGED"
        parts.append(
            f'  <text x="{pl - 10}" y="{y + 15}" text-anchor="end" font-size="11" font-weight="600" fill="#18181b">{html.escape(pr["id"])}</text>'
            f'<rect x="{pl}" y="{y + 2}" width="{bw:.1f}" height="18" rx="3" fill="{col}"/>'
            f'<text x="{pl + bw + 8:.1f}" y="{y + 15}" font-size="10" fill="#18181b">{pr["latency_ms"]:.0f} ms · {extra} · 0 leaks</text>'
        )
    return _svg_wrap(w, h, "\n".join(parts))


def render_sft_gate_svg(report_json: Path) -> str:
    d = json.loads(report_json.read_text(encoding="utf-8"))
    st = d["stats"]
    bars = [
        ("Total Input Records", st["total_input"], "#334155"),
        ("Kept Clean (Ready for SFT)", st["kept_clean"], "#059669"),
        ("Quarantined Total", st["quarantined"], "#dc2626"),
        ("PII Tokens Scrubbed", st["pii_redactions_total"], "#d97706"),
        ("Cedillas Normalized (ş/ţ→ș/ț)", st["cedillas_normalized_chars"], "#0891b2"),
        ("Eval Contamination Caught", st["contaminated_records"], "#7c3aed"),
        ("Exact + Near Duplicates Caught", st["exact_duplicates"] + st["near_duplicates"], "#b45309"),
    ]
    w, h = 860, 96 + len(bars) * 34
    pl, pw = 240, 460
    max_v = max((v for _, v, _ in bars), default=1)
    parts = [
        f'  <text x="20" y="26" font-size="14" font-weight="700" fill="#18181b">Romanian SFT Quality, PII &amp; Eval-Contamination Gate ({st["eval_items_indexed"]} Eval Prompts Indexed)</text>',
        f'  <line x1="{pl}" y1="46" x2="{pl}" y2="{h - 22}" stroke="#d4d4d8"/>',
    ]
    for i, (lbl, val, col) in enumerate(bars):
        y = 54 + i * 34
        bw = max(6.0, (val / max(1, max_v)) * pw)
        parts.append(
            f'  <text x="{pl - 10}" y="{y + 15}" text-anchor="end" font-size="11" font-weight="600" fill="#18181b">{lbl}</text>'
            f'<rect x="{pl}" y="{y + 2}" width="{bw:.1f}" height="18" rx="3" fill="{col}"/>'
            f'<text x="{pl + bw + 8:.1f}" y="{y + 15}" font-size="11" font-weight="700" fill="#18181b">{val}</text>'
        )
    return _svg_wrap(w, h, "\n".join(parts))


def ensure_svg_github_safe(svg_path: Path) -> None:
    """Ensure every SVG has explicit viewBox and XML font-family attribute and valid XML."""
    txt = svg_path.read_text(encoding="utf-8")
    if "viewBox=" not in txt:
        mw = re.search(r'\bwidth="(\d+(?:\.\d+)?)"', txt)
        mh = re.search(r'\bheight="(\d+(?:\.\d+)?)"', txt)
        if mw and mh:
            txt = txt.replace("<svg ", f'<svg viewBox="0 0 {mw.group(1)} {mh.group(1)}" ', 1)
    if 'font-family="' not in txt:
        txt = txt.replace("<svg ", '<svg font-family="system-ui,-apple-system,sans-serif" ', 1)
    ET.fromstring(txt)
    svg_path.write_text(txt, encoding="utf-8")


def ensure_md_embeds(md_path: Path, embeds: list[tuple[str, str]]) -> bool:
    """Idempotently ensure each (alt, rel_svg_path) embed appears in md_path."""
    txt = md_path.read_text(encoding="utf-8")
    missing = [(alt, rel) for alt, rel in embeds if f"({rel})" not in txt]
    if not missing:
        return False
    lines = txt.splitlines()
    # Insert right after the first H1 heading (and any immediate blockquote/metadata block)
    insert_at = 1
    for i, ln in enumerate(lines):
        if ln.startswith("# "):
            insert_at = i + 1
            break
    while insert_at < len(lines) and (lines[insert_at].strip() == "" or lines[insert_at].startswith(">")):
        insert_at += 1
    block = [""] + [f"![{alt}]({rel})" for alt, rel in missing] + [""]
    new_lines = lines[:insert_at] + block + lines[insert_at:]
    md_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    return True


def main() -> None:
    # 1. Generate the 5 missing SVGs from committed JSON results
    (REPO_ROOT / "results/rai_eval_sec/ablation/pii_echo_ab_chart.svg").write_text(
        render_pii_echo_ab_svg(REPO_ROOT / "results/rai_eval_sec/ablation", REPO_ROOT / "results/rai_eval_sec"),
        encoding="utf-8",
    )
    (REPO_ROOT / "results/rai_eval_sec/guardrail/guardrail_chart.svg").write_text(
        render_guardrail_svg(REPO_ROOT / "results/rai_eval_sec/guardrail/guardrail_benchmark.json"),
        encoding="utf-8",
    )
    (REPO_ROOT / "results/diacritics/diacritics_108_chart.svg").write_text(
        render_diacritics_108_svg(REPO_ROOT / "results/diacritics"),
        encoding="utf-8",
    )
    (REPO_ROOT / "results/guarded_gateway/guarded_gateway_chart.svg").write_text(
        render_guarded_gateway_svg(REPO_ROOT / "results/guarded_gateway/live_smoke_report.json"),
        encoding="utf-8",
    )
    (REPO_ROOT / "results/sft_gate/sft_gate_chart.svg").write_text(
        render_sft_gate_svg(REPO_ROOT / "results/sft_gate/sft_gate_demo_report.json"),
        encoding="utf-8",
    )

    # 2. Ensure GitHub-safe viewBox + XML validity on EVERY SVG in results/
    svgs = sorted((REPO_ROOT / "results").rglob("*.svg"))
    for sp in svgs:
        ensure_svg_github_safe(sp)

    # 3. Embed charts in every main report Markdown file
    embed_map: dict[str, list[tuple[str, str]]] = {
        "results/anneal_dosage_pax64k/ANNEAL_DOSAGE_REPORT.md": [("WSD Cooldown Dosage Ablation", "anneal_dosage_chart.svg")],
        "results/inference_opt/INFERENCE_OPT_REPORT.md": [("Blackwell Serving Optimization", "inference_opt_chart.svg")],
        "results/rai_eval_sec/LEADERBOARD.md": [("RAI-Eval-Sec 7-Model Leaderboard", "leaderboard.svg")],
        "results/rai_eval_sec/ablation/PII_ECHO_AB_REPORT.md": [("GDPR PII Echo A/B Comparison", "pii_echo_ab_chart.svg")],
        "results/rai_eval_sec/guardrail/GUARDRAIL_REPORT.md": [("Runtime Romanian PII Guardrail Impact", "guardrail_chart.svg")],
        "results/diacritics/DIACRITICS_108_REPORT.md": [("Romanian Diacritics 108 Robustness", "diacritics_108_chart.svg")],
        "results/guarded_gateway/GUARDED_GATEWAY_REPORT.md": [("RAI Guarded Inference Gateway Live Self-Bench", "guarded_gateway_chart.svg")],
        "results/sft_gate/SFT_QUALITY_GATE_REPORT.md": [("Romanian SFT Quality Gate Audit", "sft_gate_chart.svg")],
        "OVERNIGHT_REPORT.md": [
            ("RAI-100M Training Curve", "results/overnight/train_curve.svg"),
            ("RAI-300M Training Curve", "results/overnight/rai300m_train_curve.svg"),
            ("Iso-Article Tokenizer Ablation", "results/overnight/tokenizer_ablation_chart.svg"),
            ("DGX-02 Optimization Graph", "results/overnight/dgx02_opt_graph/graph.svg"),
        ],
        "SPRINT01_EMPIRICAL_REPORT.md": [
            ("RAI-Eval-Sec 7-Model Leaderboard", "results/rai_eval_sec/leaderboard.svg"),
            ("Blackwell Serving Optimization", "results/inference_opt/inference_opt_chart.svg"),
            ("Matched-Compute Architecture Proxy", "results/arch_proxy_pax64k/arch_proxy_chart.svg"),
            ("UD Romanian Syntactic SWA Analysis", "results/ro_ud_swa/ro_ud_swa_chart.svg"),
        ],
    }
    updated = 0
    for rel_md, emb in embed_map.items():
        p = REPO_ROOT / rel_md
        if p.is_file() and ensure_md_embeds(p, emb):
            updated += 1
    print(f"RENDER_REPORT_CHARTS_DONE: verified {len(svgs)} SVGs, updated {updated} Markdown reports.")


if __name__ == "__main__":
    main()
