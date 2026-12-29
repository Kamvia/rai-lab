#!/usr/bin/env python3
"""G5 Sprint 01 Demonstrator: Blinded Side-by-Side Romanian Model Arena.

Zero external dependencies (Python 3.10+ stdlib).
Connects to any two OpenAI-compatible inference endpoints (vLLM, SGLang, oMLX, Ollama),
randomizes Left/Right assignment per prompt, hides model identities until a Romanian
reviewer casts a preference vote, enforces CSRF/XSS/CSP/rate-limiting, and keeps
user prompts out of storage by default (privacy-first).
"""

from __future__ import annotations

import argparse
import hmac
import json
import secrets
import sqlite3
import sys
import time
from collections import deque
from datetime import datetime, timezone
from html import escape
from http import HTTPStatus
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.error import URLError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import Request, urlopen

VALID_VOTES = ("left", "right", "tie", "both_bad")
VALID_TASKS = ("general", "diacritics", "qa", "summarization", "coding", "translation")
COOKIE_NAME = "rai_arena_session"

CSS = """
:root { --bg: #faf9f6; --card: #fff; --ink: #1b1d1f; --muted: #5a6068;
        --line: #dcd8cf; --accent: #1d4ed8; --ok: #15803d; --bad: #b91c1c; }
* { box-sizing: border-box; }
body { margin: 0; font: 16px/1.5 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
       background: var(--bg); color: var(--ink); }
header { background: #14171a; color: #fff; padding: 12px 16px; }
header nav { max-width: 900px; margin: 0 auto; display: flex; justify-content: space-between; align-items: center; }
header a { color: #fff; text-decoration: none; font-weight: 600; font-size: 14px; }
main { max-width: 900px; margin: 0 auto; padding: 16px; }
.card { background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 14px; margin-bottom: 14px; }
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 12px; }
textarea, select { width: 100%; font: 16px/1.4 inherit; padding: 10px; border: 1px solid #c4c0b7; border-radius: 8px; }
textarea { min-height: 90px; }
button, .btn { min-height: 42px; padding: 8px 14px; border: 0; border-radius: 8px; background: var(--accent);
               color: #fff; font: 15px/1.2 inherit; font-weight: 600; cursor: pointer; text-decoration: none; }
.vote-row { display: grid; grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: 8px; margin-top: 10px; }
.resp { white-space: pre-wrap; word-break: break-word; background: #f8fafc; border: 1px solid var(--line);
        border-radius: 8px; padding: 10px; min-height: 100px; }
.muted { color: var(--muted); font-size: 14px; }
"""


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def query_openai_chat(
    base_url: str,
    model_id: str,
    prompt: str,
    *,
    api_key: str = "",
    temperature: float = 0.0,
    max_tokens: int = 256,
    timeout: float = 30.0,
) -> tuple[str, float]:
    url = base_url.rstrip("/") + "/chat/completions"
    payload = json.dumps(
        {
            "model": model_id,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
    ).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = Request(url, data=payload, headers=headers, method="POST")
    t0 = time.perf_counter()
    with urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    dt_ms = round((time.perf_counter() - t0) * 1000.0, 1)
    content = str(data["choices"][0]["message"]["content"])
    return content, dt_ms


class ArenaStore:
    def __init__(self, db_path: Path | str, *, store_prompts: bool = False) -> None:
        self.db_path = Path(db_path)
        self.store_prompts = store_prompts
        if str(self.db_path) != ":memory:":
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS rounds (
                    id TEXT PRIMARY KEY,
                    session_id TEXT NOT NULL,
                    task TEXT NOT NULL,
                    prompt_text TEXT NOT NULL DEFAULT '',
                    left_model TEXT NOT NULL,
                    right_model TEXT NOT NULL,
                    left_ms REAL NOT NULL,
                    right_ms REAL NOT NULL,
                    left_output TEXT NOT NULL DEFAULT '',
                    right_output TEXT NOT NULL DEFAULT '',
                    vote TEXT NOT NULL DEFAULT '',
                    winner_model TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    voted_at TEXT
                );
                """
            )

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def create_round(
        self,
        *,
        session_id: str,
        task: str,
        prompt: str,
        model_a: str,
        model_b: str,
        out_a: str,
        ms_a: float,
        out_b: str,
        ms_b: float,
    ) -> dict[str, Any]:
        if task not in VALID_TASKS:
            raise ValueError(f"Unsupported task: {task}")
        swap = bool(secrets.randbelow(2))
        left_model, right_model = (model_b, model_a) if swap else (model_a, model_b)
        left_out, right_out = (out_b, out_a) if swap else (out_a, out_b)
        left_ms, right_ms = (ms_b, ms_a) if swap else (ms_a, ms_b)
        round_id = f"rnd-{secrets.token_hex(6)}"
        now = utc_now()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO rounds (
                    id, session_id, task, prompt_text,
                    left_model, right_model, left_ms, right_ms,
                    left_output, right_output, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    round_id,
                    session_id,
                    task,
                    prompt if self.store_prompts else "",
                    left_model,
                    right_model,
                    left_ms,
                    right_ms,
                    left_out if self.store_prompts else "",
                    right_out if self.store_prompts else "",
                    now,
                ),
            )
        return {
            "id": round_id,
            "task": task,
            "left_output": left_out,
            "right_output": right_out,
            "left_ms": left_ms,
            "right_ms": right_ms,
        }

    def record_vote(self, round_id: str, session_id: str, vote: str) -> dict[str, Any]:
        if vote not in VALID_VOTES:
            raise ValueError(f"Invalid vote: {vote}")
        now = utc_now()
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM rounds WHERE id = ?", (round_id,)).fetchone()
            if not row:
                raise ValueError("Round not found")
            if row["session_id"] != session_id:
                raise PermissionError("Cannot vote on another session's round")
            if row["vote"]:
                raise ValueError("Vote already recorded for this round")
            winner = (
                row["left_model"]
                if vote == "left"
                else row["right_model"]
                if vote == "right"
                else vote
            )
            conn.execute(
                "UPDATE rounds SET vote = ?, winner_model = ?, voted_at = ? WHERE id = ?",
                (vote, winner, now, round_id),
            )
            updated = conn.execute("SELECT * FROM rounds WHERE id = ?", (round_id,)).fetchone()
        return dict(updated)

    def leaderboard(self) -> dict[str, Any]:
        with self._connect() as conn:
            rows = [dict(r) for r in conn.execute("SELECT * FROM rounds WHERE vote != ''").fetchall()]
        wins: dict[str, int] = {}
        ties = 0
        both_bad = 0
        by_task: dict[str, int] = {}
        for r in rows:
            by_task[r["task"]] = by_task.get(r["task"], 0) + 1
            if r["vote"] == "tie":
                ties += 1
            elif r["vote"] == "both_bad":
                both_bad += 1
            else:
                w = r["winner_model"]
                wins[w] = wins.get(w, 0) + 1
        return {
            "total_votes": len(rows),
            "wins_by_model": wins,
            "ties": ties,
            "both_bad": both_bad,
            "by_task": by_task,
        }


class ArenaServer(ThreadingHTTPServer):
    allow_reuse_address = True

    def __init__(
        self,
        addr: tuple[str, int],
        store: ArenaStore,
        *,
        endpoint_a: tuple[str, str, str],
        endpoint_b: tuple[str, str, str],
        rate_limit_per_min: int = 30,
    ) -> None:
        self.store = store
        self.endpoint_a = endpoint_a  # (url, model_id, api_key)
        self.endpoint_b = endpoint_b
        self.rate_limit_per_min = rate_limit_per_min
        self.sessions: dict[str, str] = {}  # session_id -> csrf_token
        self.rate_buckets: dict[str, deque[float]] = {}
        super().__init__(addr, ArenaHandler)


class ArenaHandler(BaseHTTPRequestHandler):
    server: ArenaServer

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return

    def _get_or_create_session(self) -> tuple[str, str, bool]:
        raw = self.headers.get("Cookie", "")
        jar = SimpleCookie()
        jar.load(raw)
        morsel = jar.get(COOKIE_NAME)
        if morsel and morsel.value in self.server.sessions:
            sid = morsel.value
            return sid, self.server.sessions[sid], False
        sid = secrets.token_urlsafe(24)
        csrf = secrets.token_urlsafe(24)
        self.server.sessions[sid] = csrf
        return sid, csrf, True

    def _check_rate_limit(self, sid: str) -> bool:
        now = time.monotonic()
        bucket = self.server.rate_buckets.setdefault(sid, deque())
        while bucket and now - bucket[0] > 60.0:
            bucket.popleft()
        if len(bucket) >= self.server.rate_limit_per_min:
            return False
        bucket.append(now)
        return True

    def _send_html(self, title: str, body: str, status: int = HTTPStatus.OK, set_cookie: str | None = None) -> None:
        doc = f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} · RAI Arena</title><style>{CSS}</style></head><body>
<header><nav><a href="/">RAI Blinded Romanian Arena</a><a href="/leaderboard">Leaderboard</a></nav></header>
<main>{body}</main></body></html>""".encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(doc)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'",
        )
        if set_cookie:
            self.send_header("Set-Cookie", set_cookie)
        self.end_headers()
        self.wfile.write(doc)

    def _read_form(self) -> dict[str, str]:
        length = int(self.headers.get("Content-Length", "0"))
        if length < 0 or length > 32768:
            raise ValueError("Body too large")
        parsed = parse_qs(self.rfile.read(length).decode("utf-8", errors="replace"), keep_blank_values=True)
        return {k: v[0] for k, v in parsed.items()}

    def do_GET(self) -> None:
        sid, csrf, is_new = self._get_or_create_session()
        cookie = f"{COOKIE_NAME}={sid}; Path=/; HttpOnly; SameSite=Lax" if is_new else None
        path = urlsplit(self.path).path

        if path == "/":
            opts = "".join(f'<option value="{t}">{escape(t)}</option>' for t in VALID_TASKS)
            body = f"""<div class="card"><h1>Blinded Romanian comparison</h1>
            <p class="muted">Model identities stay hidden until you vote. Prompts are not stored by default.</p>
            <form method="post" action="/compare">
              <input type="hidden" name="csrf_token" value="{escape(csrf)}">
              <label>Task</label><select name="task">{opts}</select>
              <label>Romanian prompt</label>
              <textarea name="prompt" required placeholder="Când pleacă trenul spre Deva?"></textarea>
              <button type="submit" style="margin-top:10px">Compare two blinded models</button>
            </form></div>"""
            self._send_html("Arena", body, set_cookie=cookie)
            return

        if path == "/leaderboard":
            lb = self.server.store.leaderboard()
            rows = "".join(f"<li><strong>{escape(m)}</strong>: {c} win(s)</li>" for m, c in sorted(lb["wins_by_model"].items()))
            body = f"""<div class="card"><h1>Blinded preference results</h1>
            <p>Total votes: <strong>{lb['total_votes']}</strong> · Ties: {lb['ties']} · Both bad: {lb['both_bad']}</p>
            <ul>{rows or '<li class="muted">No votes yet.</li>'}</ul></div>"""
            self._send_html("Leaderboard", body, set_cookie=cookie)
            return

        self._send_html("Not found", '<div class="card"><h1>Not found</h1></div>', status=HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        sid, csrf, _ = self._get_or_create_session()
        path = urlsplit(self.path).path
        form = self._read_form()
        if not hmac.compare_digest(form.get("csrf_token", ""), csrf):
            self._send_html("Forbidden", '<div class="card">Invalid CSRF token</div>', status=HTTPStatus.FORBIDDEN)
            return

        if path == "/compare":
            if not self._check_rate_limit(sid):
                self._send_html("Rate limited", '<div class="card">Too many requests</div>', status=HTTPStatus.TOO_MANY_REQUESTS)
                return
            prompt = form.get("prompt", "").strip()
            task = form.get("task", "general")
            if not prompt or task not in VALID_TASKS:
                self._send_html("Bad request", '<div class="card">Invalid prompt or task</div>', status=HTTPStatus.BAD_REQUEST)
                return
            try:
                out_a, ms_a = query_openai_chat(self.server.endpoint_a[0], self.server.endpoint_a[1], prompt, api_key=self.server.endpoint_a[2])
                out_b, ms_b = query_openai_chat(self.server.endpoint_b[0], self.server.endpoint_b[1], prompt, api_key=self.server.endpoint_b[2])
            except (URLError, OSError, KeyError) as exc:
                self._send_html("Upstream error", f'<div class="card">Model backend error: {escape(str(exc))}</div>', status=HTTPStatus.BAD_GATEWAY)
                return

            rnd = self.server.store.create_round(
                session_id=sid,
                task=task,
                prompt=prompt,
                model_a=self.server.endpoint_a[1],
                model_b=self.server.endpoint_b[1],
                out_a=out_a,
                ms_a=ms_a,
                out_b=out_b,
                ms_b=ms_b,
            )
            body = f"""<div class="card"><h1>Which reply is better?</h1>
            <p class="muted">Task: {escape(task)} · Identities hidden until you vote.</p>
            <div class="grid">
              <div><h2>Model A (blinded)</h2><div class="resp">{escape(rnd['left_output'])}</div><p class="muted">{rnd['left_ms']} ms</p></div>
              <div><h2>Model B (blinded)</h2><div class="resp">{escape(rnd['right_output'])}</div><p class="muted">{rnd['right_ms']} ms</p></div>
            </div>
            <form method="post" action="/vote">
              <input type="hidden" name="csrf_token" value="{escape(csrf)}">
              <input type="hidden" name="round_id" value="{escape(rnd['id'])}">
              <div class="vote-row">
                <button type="submit" name="vote" value="left">Model A is better</button>
                <button type="submit" name="vote" value="right">Model B is better</button>
                <button type="submit" name="vote" value="tie">Tie</button>
                <button type="submit" name="vote" value="both_bad">Both bad</button>
              </div>
            </form></div>"""
            self._send_html("Vote", body)
            return

        if path == "/vote":
            try:
                revealed = self.server.store.record_vote(form.get("round_id", ""), sid, form.get("vote", ""))
            except PermissionError as exc:
                self._send_html("Forbidden", f'<div class="card">{escape(str(exc))}</div>', status=HTTPStatus.FORBIDDEN)
                return
            except ValueError as exc:
                self._send_html("Bad request", f'<div class="card">{escape(str(exc))}</div>', status=HTTPStatus.BAD_REQUEST)
                return
            body = f"""<div class="card"><h1>Vote recorded</h1>
            <p><strong>Model A was:</strong> {escape(revealed['left_model'])}<br>
               <strong>Model B was:</strong> {escape(revealed['right_model'])}<br>
               <strong>Your vote:</strong> {escape(revealed['vote'])}</p>
            <a class="btn" href="/">Next comparison</a></div>"""
            self._send_html("Revealed", body)
            return

        self._send_html("Not found", '<div class="card"><h1>Not found</h1></div>', status=HTTPStatus.NOT_FOUND)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Blinded side-by-side Romanian model arena.")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8090)
    p.add_argument("--db", type=Path, default=Path("arena.sqlite3"))
    p.add_argument("--url-a", default="http://127.0.0.1:8080/v1")
    p.add_argument("--model-a", required=True)
    p.add_argument("--url-b", default="http://127.0.0.1:8080/v1")
    p.add_argument("--model-b", required=True)
    p.add_argument("--store-prompts", action="store_true", help="Opt-in prompt logging (off by default).")
    args = p.parse_args(argv)
    store = ArenaStore(args.db, store_prompts=args.store_prompts)
    srv = ArenaServer(
        (args.host, args.port),
        store,
        endpoint_a=(args.url_a, args.model_a, ""),
        endpoint_b=(args.url_b, args.model_b, ""),
    )
    print(f"RAI Arena listening on http://{args.host}:{args.port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
