"""Stateful Execution Graph Engine (nodes, conditional edges, cycles, parallel fan-out, checkpointing).

Zero external dependencies (Python 3.10+ stdlib).
Provides LangGraph-style execution primitives for closed-loop ML optimization:
  - Named nodes transforming a JSON-serializable state dict
  - Direct edges and conditional routing functions
  - Cyclic loops with max-step guard and automatic checkpoint persistence
  - Parallel fan-out / fan-in execution across worker pools (e.g., dgx-01 + dgx-02)
"""

from __future__ import annotations

import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

END = "__END__"

NodeFn = Callable[[dict[str, Any]], dict[str, Any]]
RouterFn = Callable[[dict[str, Any]], str]


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


class StateGraph:
    """Directed graph with conditional routing, cycles, and durable JSON checkpoints."""

    def __init__(self, checkpoint_dir: Path | None = None) -> None:
        self.nodes: dict[str, NodeFn] = {}
        self.edges: dict[str, str] = {}
        self.conditional_edges: dict[str, RouterFn] = {}
        self.entry_point: str | None = None
        self.checkpoint_dir = Path(checkpoint_dir) if checkpoint_dir else None
        if self.checkpoint_dir:
            self.checkpoint_dir.mkdir(parents=True, exist_ok=True)

    def add_node(self, name: str, fn: NodeFn) -> None:
        if name == END:
            raise ValueError(f"Reserved node name: {END}")
        self.nodes[name] = fn

    def set_entry_point(self, name: str) -> None:
        if name not in self.nodes:
            raise ValueError(f"Unknown entry node: {name}")
        self.entry_point = name

    def add_edge(self, src: str, dst: str) -> None:
        if src not in self.nodes:
            raise ValueError(f"Unknown source node: {src}")
        if dst != END and dst not in self.nodes:
            raise ValueError(f"Unknown target node: {dst}")
        self.edges[src] = dst

    def add_conditional_edges(self, src: str, router: RouterFn) -> None:
        if src not in self.nodes:
            raise ValueError(f"Unknown source node: {src}")
        self.conditional_edges[src] = router

    def _save_checkpoint(self, step: int, node: str, next_node: str, state: dict[str, Any], dt: float) -> None:
        if not self.checkpoint_dir:
            return
        state_file = self.checkpoint_dir / "state.json"
        state_file.write_text(
            json.dumps({"step": step, "last_node": node, "next_node": next_node, "state": state}, indent=2, ensure_ascii=False)
            + "\n",
            encoding="utf-8",
        )
        with (self.checkpoint_dir / "transitions.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(
                json.dumps(
                    {
                        "timestamp": _utc_now(),
                        "step": step,
                        "node": node,
                        "next_node": next_node,
                        "elapsed_sec": round(dt, 3),
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )

    def load_checkpoint(self) -> tuple[str, dict[str, Any], int] | None:
        if not self.checkpoint_dir:
            return None
        state_file = self.checkpoint_dir / "state.json"
        if not state_file.is_file():
            return None
        data = json.loads(state_file.read_text(encoding="utf-8"))
        return str(data["next_node"]), dict(data["state"]), int(data["step"])

    def invoke(
        self,
        initial_state: dict[str, Any],
        *,
        max_steps: int = 50,
        resume: bool = False,
    ) -> dict[str, Any]:
        if self.entry_point is None:
            raise ValueError("Graph has no entry point")

        step = 0
        current = self.entry_point
        state = dict(initial_state)

        if resume:
            ckpt = self.load_checkpoint()
            if ckpt is not None:
                current, state, step = ckpt

        while current != END:
            if step >= max_steps:
                state["stop_reason"] = "max_graph_steps"
                break
            if current not in self.nodes:
                raise ValueError(f"Graph routed to unknown node: {current}")
            t0 = time.perf_counter()
            updates = self.nodes[current](state)
            if updates:
                state.update(updates)
            dt = time.perf_counter() - t0
            step += 1

            if current in self.conditional_edges:
                next_node = self.conditional_edges[current](state)
            elif current in self.edges:
                next_node = self.edges[current]
            else:
                next_node = END

            self._save_checkpoint(step, current, next_node, state, dt)
            current = next_node

        return state


def parallel_fan_out(
    items: list[tuple[str, Any]],
    worker_fn: Callable[[str, Any], dict[str, Any]],
    *,
    max_workers: int | None = None,
) -> list[dict[str, Any]]:
    """Execute independent work items concurrently (e.g., across dgx-01 and dgx-02)."""
    if not items:
        return []
    workers = max_workers or len(items)
    results: dict[int, dict[str, Any]] = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        fut_map = {
            pool.submit(worker_fn, worker_id, payload): idx
            for idx, (worker_id, payload) in enumerate(items)
        }
        for fut in as_completed(fut_map):
            idx = fut_map[fut]
            results[idx] = fut.result()
    return [results[i] for i in range(len(items))]
