#!/usr/bin/env python3
"""Unit tests verifying report chart generation, XML validity, and Markdown image embeds."""

from __future__ import annotations

import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "benchmarks"))

from render_report_charts import (  # noqa: E402
    render_diacritics_108_svg,
    render_guarded_gateway_svg,
    render_guardrail_svg,
    render_pii_echo_ab_svg,
    render_sft_gate_svg,
)


class TestRenderReportCharts(unittest.TestCase):
    def test_all_svg_renderers_produce_valid_xml_with_viewbox(self) -> None:
        svgs = [
            render_pii_echo_ab_svg(REPO_ROOT / "results/rai_eval_sec/ablation", REPO_ROOT / "results/rai_eval_sec"),
            render_guardrail_svg(REPO_ROOT / "results/rai_eval_sec/guardrail/guardrail_benchmark.json"),
            render_diacritics_108_svg(REPO_ROOT / "results/diacritics"),
            render_guarded_gateway_svg(REPO_ROOT / "results/guarded_gateway/live_smoke_report.json"),
            render_sft_gate_svg(REPO_ROOT / "results/sft_gate/sft_gate_demo_report.json"),
        ]
        for s in svgs:
            self.assertIn("viewBox=", s)
            root = ET.fromstring(s)
            self.assertTrue(root.tag.endswith("svg"))

    def test_every_main_report_has_valid_embedded_svgs(self) -> None:
        reports = (
            [
                p
                for p in sorted((REPO_ROOT / "results").rglob("*.md"))
                if not p.name.endswith("_items.md")
            ]
            + sorted((REPO_ROOT / "docs" / "adr").glob("*.md"))
            + [
                REPO_ROOT / "README.md",
                REPO_ROOT / "OVERNIGHT_REPORT.md",
                REPO_ROOT / "SPRINT01_EMPIRICAL_REPORT.md",
                REPO_ROOT / "SOTA_STACK_AND_SPRINT01_PROPOSAL.md",
                REPO_ROOT / "evals" / "rai_eval_sec" / "README.md",
                REPO_ROOT / "evals" / "diacritics" / "README.md",
                REPO_ROOT / "evals" / "lm_eval_tasks" / "README.md",
            ]
        )
        for md in reports:
            txt = md.read_text(encoding="utf-8")
            imgs = [
                rel
                for rel in re.findall(r"!\[[^\]]*\]\(([^)]+\.svg)\)", txt)
                if not rel.startswith(("http://", "https://"))
            ]
            self.assertGreaterEqual(len(imgs), 1, f"Report/README missing embedded SVG chart: {md}")
            for rel in imgs:
                target = (md.parent / rel).resolve()
                self.assertTrue(target.is_file(), f"Broken SVG link {rel} in {md}")
                svg_txt = target.read_text(encoding="utf-8")
                self.assertIn("viewBox=", svg_txt, f"SVG missing viewBox: {target}")
                ET.fromstring(svg_txt)


if __name__ == "__main__":
    unittest.main()
