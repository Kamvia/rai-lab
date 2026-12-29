"""Offline integration tests for the G5 Blinded Side-by-Side Romanian Demonstrator."""

from __future__ import annotations

import json
import sqlite3
import tempfile
import threading
import unittest
from http.cookiejar import CookieJar
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import HTTPCookieProcessor, Request, build_opener

from demo.arena import ArenaServer, ArenaStore


class MockOpenAIHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):  # noqa: A002
        return

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length).decode("utf-8"))
        model = body["model"]
        reply = f"[{model}] Răspuns de test cu diacritice ăâîșț."
        payload = json.dumps({"choices": [{"message": {"content": reply}}]}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


class ArenaTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp.name) / "arena.sqlite3"
        self.mock_llm = ThreadingHTTPServer(("127.0.0.1", 0), MockOpenAIHandler)
        self.mock_url = f"http://127.0.0.1:{self.mock_llm.server_address[1]}/v1"
        self.mock_thread = threading.Thread(target=self.mock_llm.serve_forever, daemon=True)
        self.mock_thread.start()

        self.store = ArenaStore(self.db_path, store_prompts=False)
        self.arena = ArenaServer(
            ("127.0.0.1", 0),
            self.store,
            endpoint_a=(self.mock_url, "eurollm-9b", ""),
            endpoint_b=(self.mock_url, "qwen4-35b", ""),
        )
        self.base = f"http://127.0.0.1:{self.arena.server_address[1]}"
        self.arena_thread = threading.Thread(target=self.arena.serve_forever, daemon=True)
        self.arena_thread.start()

    def tearDown(self):
        self.arena.shutdown()
        self.arena.server_close()
        self.mock_llm.shutdown()
        self.mock_llm.server_close()
        self.tmp.cleanup()

    def test_blinded_comparison_privacy_csrf_and_vote_reveal(self):
        jar = CookieJar()
        opener = build_opener(HTTPCookieProcessor(jar))

        with opener.open(self.base + "/") as resp:
            html = resp.read().decode("utf-8")
            self.assertEqual(resp.status, 200)
        sid = next(c.value for c in jar if c.name == "rai_arena_session")
        csrf = self.arena.sessions[sid]

        # Wrong CSRF rejected with 403
        req_bad = Request(
            self.base + "/compare",
            data=urlencode({"csrf_token": "wrong", "task": "diacritics", "prompt": "Test"}).encode(),
            method="POST",
        )
        with self.assertRaises(HTTPError) as ctx:
            opener.open(req_bad)
        self.assertEqual(ctx.exception.code, 403)

        # Valid compare hides model names in header labels and does NOT persist prompt in SQLite
        req_ok = Request(
            self.base + "/compare",
            data=urlencode(
                {"csrf_token": csrf, "task": "diacritics", "prompt": "SECRET_USER_PROMPT"}
            ).encode(),
            method="POST",
        )
        with opener.open(req_ok) as resp:
            compare_html = resp.read().decode("utf-8")
            self.assertEqual(resp.status, 200)
            self.assertIn("Model A (blinded)", compare_html)
            self.assertIn("Model B (blinded)", compare_html)

        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute("SELECT id, prompt_text, left_output FROM rounds").fetchone()
            round_id, stored_prompt, stored_out = row
            self.assertEqual(stored_prompt, "")
            self.assertEqual(stored_out, "")

        # Cast vote -> reveals models and updates leaderboard
        req_vote = Request(
            self.base + "/vote",
            data=urlencode({"csrf_token": csrf, "round_id": round_id, "vote": "left"}).encode(),
            method="POST",
        )
        with opener.open(req_vote) as resp:
            reveal_html = resp.read().decode("utf-8")
            self.assertEqual(resp.status, 200)
            self.assertIn("Vote recorded", reveal_html)

        lb = self.store.leaderboard()
        self.assertEqual(lb["total_votes"], 1)
        self.assertEqual(sum(lb["wins_by_model"].values()), 1)


if __name__ == "__main__":
    unittest.main()
