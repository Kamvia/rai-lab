#!/usr/bin/env python3
"""Iterative Optimization DAG (Graph Runner) for Romanian LLM experiments.

Executes a closed-loop directed acyclic graph (DAG) with hill-climbing search:

  [1. Corpus] -> [2. Tokenizer] -> [3. Train Candidate] -> [4. Eval Gate]
                                            ^                    |
                                            |   keep if better   v
                                            +-- [5. Mutate / Next Candidate]
                                                                 |
                                                                 v
                                                [6. Export Best + SVG Graph]

Zero external dependencies (Python 3.10+ stdlib). Writes:
  - ledger.jsonl   (append-only experiment ledger with keep/discard decisions)
  - graph.svg      (visual optimization trajectory + DAG status diagram)
  - best.json      (winning configuration, metrics, and artifact paths)
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable


@dataclass
class NodeResult:
    node: str
    status: str  # "ok" | "failed" | "skipped"
    elapsed_sec: float
    outputs: dict[str, Any] = field(default_factory=dict)
    error: str = ""


@dataclass
class TrialRecord:
    trial: int
    label: str
    params: dict[str, Any]
    objective_name: str
    objective_value: float
    secondary_metrics: dict[str, Any]
    decision: str  # "keep" | "discard" | "failed"
    elapsed_sec: float


def render_optimization_svg(
    trials: list[TrialRecord],
    objective_name: str,
    lower_is_better: bool = True,
) -> str:
    """Render a clean, standalone SVG chart of trial scores & keep/discard progression."""
    w, h = 760, 320
    pad_l, pad_r, pad_t, pad_b = 70, 30, 48, 52
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b

    valid = [t for t in trials if t.decision != "failed"]
    if not valid:
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><text x="20" y="40">No completed trials</text></svg>'

    vals = [t.objective_value for t in valid]
    vmin, vmax = min(vals), max(vals)
    if vmin == vmax:
        vmin -= 0.1
        vmax += 0.1
    span = vmax - vmin

    def sx(idx: int) -> float:
        if len(valid) == 1:
            return pad_l + pw / 2.0
        return pad_l + (idx / (len(valid) - 1)) * pw

    def sy(val: float) -> float:
        norm = (val - vmin) / span
        return pad_t + (1.0 - norm) * ph

    # Compute running-best frontier line
    best_pts: list[tuple[float, float]] = []
    running = None
    for i, t in enumerate(valid):
        if running is None:
            running = t.objective_value
        elif (t.objective_value < running) if lower_is_better else (t.objective_value > running):
            running = t.objective_value
        best_pts.append((sx(i), sy(running)))

    frontier_path = " ".join(
        f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(best_pts)
    )

    grid_lines = []
    for k in range(5):
        frac = k / 4.0
        y = pad_t + frac * ph
        v = vmax - frac * span
        grid_lines.append(
            f'<line x1="{pad_l}" y1="{y:.1f}" x2="{w - pad_r}" y2="{y:.1f}" stroke="#e5e7eb" stroke-width="1"/>'
            f'<text x="{pad_l - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="11" fill="#52525b">{v:.3f}</text>'
        )

    dots = []
    for i, t in enumerate(valid):
        x, y = sx(i), sy(t.objective_value)
        color = "#15803d" if t.decision == "keep" else "#9ca3af"
        r = 6 if t.decision == "keep" else 4
        dots.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="#fff" stroke-width="1.5"/>'
            f'<text x="{x:.1f}" y="{h - pad_b + 18}" text-anchor="middle" font-size="11" fill="#52525b">T{t.trial}</text>'
            f'<text x="{x:.1f}" y="{y - 10:.1f}" text-anchor="middle" font-size="10" fill="{color}">{t.objective_value:.3f}</text>'
        )

    direction = "lower is better" if lower_is_better else "higher is better"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" style="font-family:system-ui,sans-serif;background:#fff">
  <rect x="0" y="0" width="{w}" height="{h}" fill="#faf9f6"/>
  <text x="{pad_l}" y="26" font-size="15" font-weight="700" fill="#18181b">RAI Optimization Graph — {objective_name} ({direction})</text>
  {"".join(grid_lines)}
  <line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{h - pad_b}" stroke="#3f3f46" stroke-width="1.2"/>
  <line x1="{pad_l}" y1="{h - pad_b}" x2="{w - pad_r}" y2="{h - pad_b}" stroke="#3f3f46" stroke-width="1.2"/>
  <path d="{frontier_path}" fill="none" stroke="#1d4ed8" stroke-width="2.5"/>
  {"".join(dots)}
  <text x="{w - pad_r}" y="{h - 10}" text-anchor="end" font-size="11" fill="#52525b">Green = kept (new best) · Gray = discarded · Blue = best frontier</text>
</svg>
"""


class OptimizationGraph:
    """Resumable DAG + hill-climbing loop that runs until target metric or budget is reached."""

    def __init__(
        self,
        out_dir: Path,
        *,
        objective_name: str,
        lower_is_better: bool = True,
        target_value: float | None = None,
        patience: int = 3,
    ) -> None:
        self.out_dir = Path(out_dir)
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.objective_name = objective_name
        self.lower_is_better = lower_is_better
        self.target_value = target_value
        self.patience = patience
        self.ledger_path = self.out_dir / "ledger.jsonl"
        self.best_path = self.out_dir / "best.json"
        self.svg_path = self.out_dir / "graph.svg"
        self.trials: list[TrialRecord] = []
        self.best_trial: TrialRecord | None = None

    def _is_better(self, val: float, best: float) -> bool:
        return val < best if self.lower_is_better else val > best

    def _target_reached(self, val: float) -> bool:
        if self.target_value is None:
            return False
        return val <= self.target_value if self.lower_is_better else val >= self.target_value

    def run(
        self,
        candidates: list[tuple[str, dict[str, Any]]],
        evaluate_fn: Callable[[str, dict[str, Any]], tuple[float, dict[str, Any]]],
    ) -> dict[str, Any]:
        stale_count = 0
        stop_reason = "budget_exhausted"

        for idx, (label, params) in enumerate(candidates, 1):
            t0 = time.perf_counter()
            try:
                score, secondary = evaluate_fn(label, params)
                dt = round(time.perf_counter() - t0, 3)
                is_best = self.best_trial is None or self._is_better(
                    score, self.best_trial.objective_value
                )
                decision = "keep" if is_best else "discard"
                rec = TrialRecord(
                    trial=idx,
                    label=label,
                    params=params,
                    objective_name=self.objective_name,
                    objective_value=round(float(score), 6),
                    secondary_metrics=secondary,
                    decision=decision,
                    elapsed_sec=dt,
                )
                if is_best:
                    self.best_trial = rec
                    stale_count = 0
                    self.best_path.write_text(
                        json.dumps(asdict(rec), indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8",
                    )
                else:
                    stale_count += 1
            except Exception as exc:
                dt = round(time.perf_counter() - t0, 3)
                rec = TrialRecord(
                    trial=idx,
                    label=label,
                    params=params,
                    objective_name=self.objective_name,
                    objective_value=float("nan"),
                    secondary_metrics={"error": str(exc)},
                    decision="failed",
                    elapsed_sec=dt,
                )
                stale_count += 1

            self.trials.append(rec)
            with self.ledger_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(asdict(rec), ensure_ascii=False) + "\n")
            self.svg_path.write_text(
                render_optimization_svg(self.trials, self.objective_name, self.lower_is_better),
                encoding="utf-8",
            )

            if self.best_trial is not None and self._target_reached(self.best_trial.objective_value):
                stop_reason = "target_reached"
                break
            if stale_count >= self.patience:
                stop_reason = "patience_exhausted"
                break

        return {
            "stop_reason": stop_reason,
            "trials_run": len(self.trials),
            "best": asdict(self.best_trial) if self.best_trial else None,
            "svg_path": str(self.svg_path),
            "ledger_path": str(self.ledger_path),
        }
