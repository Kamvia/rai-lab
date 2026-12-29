#!/usr/bin/env python3
"""Reproducible GraphRAG vs No-RAG controlled retrieval sanity check over ALL 17 2-hop KG items.

Note on scope: Both the 36-node KG (`kg/ro_knowledge_graph.py`) and the 17 2-hop questions
(`results/ro_kg/multihop_eval.jsonl`) are generated from the same curated graph; this script
measures retrieval grounding fidelity (with & without Romanian diacritics), NOT an external
open-domain benchmark.
"""

from __future__ import annotations

import argparse
import json
import re
import time
import unicodedata
from pathlib import Path
from typing import Any
from urllib.request import Request, urlopen

from ro_knowledge_graph import RomanianKnowledgeGraph, populate_romanian_pilot_kg

CEDILLA_MAP = str.maketrans({"\u015f": "\u0219", "\u015e": "\u0218", "\u0163": "\u021b", "\u0162": "\u021a"})
STRIP_DIACRITICS = str.maketrans("ăâîșțĂÂÎȘȚ", "aaistAAIST")


def norm(text: str) -> str:
    s = unicodedata.normalize("NFC", text.translate(CEDILLA_MAP)).translate(STRIP_DIACRITICS)
    return re.sub(r"\s+", " ", s).strip().casefold()


def strip_think(text: str) -> str:
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL | re.IGNORECASE).strip()


def call_chat(base_url: str, model: str, system: str, user: str, max_tokens: int) -> str:
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": 0.0,
        "max_tokens": max_tokens,
    }
    req = Request(
        base_url.rstrip("/") + "/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return strip_think(str(data["choices"][0]["message"].get("content") or ""))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--base-url", default="http://127.0.0.1:8080/v1")
    p.add_argument("--model", default="Qwen4-35B-A3B-oQ4h-mtp")
    p.add_argument("--max-tokens", type=int, default=512)
    p.add_argument("--eval-jsonl", type=Path, default=Path("results/ro_kg/multihop_eval.jsonl"))
    p.add_argument("--out-json", type=Path, default=Path("results/ro_kg/graphrag_eval_results.json"))
    args = p.parse_args()

    kg = RomanianKnowledgeGraph(":memory:")
    populate_romanian_pilot_kg(kg)
    items = [json.loads(line) for line in args.eval_jsonl.read_text(encoding="utf-8").splitlines() if line.strip()]

    sys_prompt = "Răspunde concis în limba română (doar entitatea/răspunsul exact, fără explicații lungi)."
    rows: list[dict[str, Any]] = []
    no_rag_ok = 0
    rag_ro_ok = 0
    rag_plain_ok = 0
    t0 = time.perf_counter()

    for idx, item in enumerate(items, 1):
        gold = str(item.get("answer") or item.get("gold") or "")
        gold_n = norm(gold)
        q_ro = str(item["question_ro"])
        q_plain = str(item["question_plain"])

        ans_no_rag = call_chat(args.base_url, args.model, sys_prompt, q_ro, args.max_tokens)
        ctx_ro = kg.format_graphrag_context(kg.retrieve_subgraph(q_ro, hops=2))
        ans_rag_ro = call_chat(
            args.base_url, args.model, sys_prompt, f"Context din graful de cunoștințe:\n{ctx_ro}\n\nÎntrebare: {q_ro}", args.max_tokens
        )
        ctx_plain = kg.format_graphrag_context(kg.retrieve_subgraph(q_plain, hops=2))
        ans_rag_plain = call_chat(
            args.base_url, args.model, sys_prompt, f"Context din graful de cunostinte:\n{ctx_plain}\n\nIntrebare: {q_plain}", args.max_tokens
        )

        ok_no = gold_n in norm(ans_no_rag)
        ok_ro = gold_n in norm(ans_rag_ro)
        ok_pl = gold_n in norm(ans_rag_plain)
        no_rag_ok += int(ok_no)
        rag_ro_ok += int(ok_ro)
        rag_plain_ok += int(ok_pl)
        rows.append(
            {
                "id": item["id"],
                "gold": gold,
                "no_rag": ans_no_rag,
                "rag_ro": ans_rag_ro,
                "rag_plain": ans_rag_plain,
                "ok": [ok_no, ok_ro, ok_pl],
            }
        )
        if idx % 5 == 0 or idx == len(items):
            print(f"  {idx}/{len(items)} | no_rag={no_rag_ok} rag_ro={rag_ro_ok} rag_plain={rag_plain_ok}", flush=True)

    out = {
        "model": args.model,
        "scope_note": "Controlled retrieval sanity check: questions and gold answers derive from the same 36-node curated KG.",
        "total": len(items),
        "no_rag_ok": no_rag_ok,
        "rag_ro_ok": rag_ro_ok,
        "rag_plain_ok": rag_plain_ok,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
        "rows": rows,
    }
    args.out_json.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"GRAPHRAG_DONE: total={len(items)} no_rag={no_rag_ok} rag_ro={rag_ro_ok} rag_plain={rag_plain_ok}", flush=True)


if __name__ == "__main__":
    main()
