"""Vendor-neutral SOTA experiment tracker adapter (JSONL + optional W&B / Trackio / MLflow).

Always writes an immutable local ``metrics.jsonl`` so runs are 100% reproducible offline
and CI-safe with zero external dependencies. Optional backends activate only when explicitly
requested and installed in the training environment.
"""

from __future__ import annotations

import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def git_revision(cwd: Path | None = None) -> str:
    try:
        res = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=str(cwd) if cwd else None,
            check=True,
            capture_output=True,
            text=True,
        )
        return res.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


class ExperimentTracker:
    """Minimal pluggable tracker: always writes JSONL, optionally mirrors to W&B/Trackio/MLflow."""

    def __init__(
        self,
        out_dir: Path,
        *,
        project: str = "rai-ro",
        run_name: str = "run",
        config: dict[str, Any] | None = None,
        backend: str = "jsonl",
    ) -> None:
        if backend not in ("jsonl", "wandb", "trackio", "mlflow"):
            raise ValueError(f"Unsupported tracker backend: {backend}")
        self.out_dir = Path(out_dir)
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.log_path = self.out_dir / "metrics.jsonl"
        self.backend = backend
        self._client: Any = None

        run_meta = {
            "event": "run_start",
            "timestamp": _utc_now(),
            "project": project,
            "run_name": run_name,
            "backend": backend,
            "git_sha": git_revision(),
            "config": config or {},
        }
        self._append_jsonl(run_meta)

        if backend == "wandb":
            import wandb  # type: ignore[import-not-found]

            self._client = wandb.init(project=project, name=run_name, config=config or {})
        elif backend == "trackio":
            import trackio  # type: ignore[import-not-found]

            self._client = trackio.init(project=project, name=run_name, config=config or {})
        elif backend == "mlflow":
            import mlflow  # type: ignore[import-not-found]

            mlflow.set_experiment(project)
            mlflow.start_run(run_name=run_name)
            if config:
                mlflow.log_params({k: str(v)[:250] for k, v in config.items()})
            self._client = mlflow

    def _append_jsonl(self, record: dict[str, Any]) -> None:
        with self.log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    def log(self, step: int, metrics: dict[str, float | int]) -> None:
        self._append_jsonl({"event": "metrics", "timestamp": _utc_now(), "step": step, **metrics})
        if self.backend in ("wandb", "trackio") and self._client is not None:
            self._client.log(metrics, step=step)
        elif self.backend == "mlflow" and self._client is not None:
            self._client.log_metrics({k: float(v) for k, v in metrics.items()}, step=step)

    def log_text(self, name: str, step: int, prompt: str, output: str) -> None:
        self._append_jsonl(
            {
                "event": "sample",
                "timestamp": _utc_now(),
                "step": step,
                "name": name,
                "prompt": prompt,
                "output": output,
            }
        )

    def finish(self, summary: dict[str, Any] | None = None) -> None:
        self._append_jsonl({"event": "run_end", "timestamp": _utc_now(), "summary": summary or {}})
        if self.backend in ("wandb", "trackio") and self._client is not None:
            self._client.finish()
        elif self.backend == "mlflow" and self._client is not None:
            self._client.end_run()
