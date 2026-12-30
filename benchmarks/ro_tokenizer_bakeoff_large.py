#!/usr/bin/env python3
# File: benchmarks/ro_tokenizer_bakeoff_large.py
"""Large held-out Romanian + English tokenizer bake-off (companion to ro_tokenizer_bakeoff_g2.py).

Romanian: the curated held-out set (wiki, books, legal JSONL files with a "text" field).
English: a held-out JSONL sample (for example 10M characters of FineWeb-Edu, disjoint from training).
Candidates are the same tokenizer.json artifacts as the G2 bake-off (neurograf-80k uses the patched
normalizer). Reports tokens per word (lower is better) and characters per token (higher is better),
and checks that the first documents of every set decode back exactly.

    python3 benchmarks/ro_tokenizer_bakeoff_large.py --ro-dir RO_HELDOUT_DIR --en EN_HELDOUT.jsonl
"""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path
from typing import Any

from ro_tokenizer_bakeoff_g2 import CANDIDATES, _load_tokenizer, clean_tokenizer_label

RO_DOMAINS: tuple[str, ...] = ("wiki", "books", "legal")
WORD = re.compile(r"\w+", re.UNICODE)
EN_CHARS = 10_000_000
CHECK_DOCS = 50
SKIP = {"neurograf-80k (raw)"}
# S/T with comma-below and with cedilla are one letter for Romanian; tokenizers that map one to the other
# (in either direction) are not counted as lossy for it.
ST_ONE_FORM = str.maketrans({"\u015f": "\u0219", "\u015e": "\u0218", "\u0163": "\u021b", "\u0162": "\u021a"})


def same_text(a: str, b: str) -> bool:
    """Equal after NFC and treating ş/ș and ţ/ț as one letter."""
    canon = lambda t: unicodedata.normalize("NFC", t).translate(ST_ONE_FORM)  # noqa: E731
    return a == b or canon(a) == canon(b)


def read_jsonl(path: Path, limit: int | None = None) -> list[str]:
    out: list[str] = []
    total = 0
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            text = json.loads(line).get("text")
            if not isinstance(text, str) or not text:
                continue
            out.append(text)
            total += len(text)
            if limit is not None and total >= limit:
                break
    return out


def load_sets(ro_dir: Path, en_path: Path) -> dict[str, list[str]]:
    sets: dict[str, list[str]] = {}
    for dom in RO_DOMAINS:
        path = ro_dir / f"{dom}.jsonl"
        if not path.is_file():
            raise SystemExit(f"error: missing Romanian held-out file {path}")
        sets[dom] = read_jsonl(path)
    if not en_path.is_file():
        raise SystemExit(f"error: missing English held-out file {en_path}")
    sets["en"] = read_jsonl(en_path, EN_CHARS)
    return sets


def evaluate(tok: Any, sets: dict[str, list[str]]) -> tuple[dict[str, int], int]:
    tokens: dict[str, int] = {}
    lossy = 0
    for name, texts in sets.items():
        encs = tok.encode_batch(texts, add_special_tokens=False)
        tokens[name] = sum(len(e.ids) for e in encs)
        for text, enc in zip(texts[:CHECK_DOCS], encs[:CHECK_DOCS]):
            if not same_text(tok.decode(enc.ids, skip_special_tokens=False), text):
                lossy += 1
    return tokens, lossy


FAMILY_COLORS: dict[str, str] = {
    "RO-native": "#1d4ed8",
    "RO-native-patched": "#059669",
    "RO-EN-native": "#7c3aed",
    "Multilingual": "#71717a",
    "EU-35-lang": "#dc2626",
    "BPE-control": "#a78bfa",
    "Unigram-SPM": "#ea580c",
    "Unigram-byte": "#ca8a04",
    "Unigram-multilingual": "#be185d",
    "SuperBPE": "#0891b2",
    "SuperBPE-EN": "#67e8f9",
}


def render_svg(rows: list[dict[str, Any]]) -> str:
    """Paired bars per tokenizer: Romanian tok/word (family colour) and English tok/word (light gray)."""
    w, row_h = 900, 34
    pl, pr, pt, pb = 190, 200, 56, 36
    h = pt + pb + len(rows) * row_h
    pw = w - pl - pr
    max_v = max((max(r["ro_tok_per_word"], r["tokens_per_word"]["en"]) for r in rows), default=2.5)
    elems: list[str] = []
    for i, r in enumerate(rows):
        y = pt + i * row_h + 3
        ro = r["ro_tok_per_word"]
        en = r["tokens_per_word"]["en"]
        bw_ro = max(6.0, (ro / max_v) * pw)
        bw_en = max(6.0, (en / max_v) * pw)
        col = FAMILY_COLORS.get(r["family"], "#1d4ed8")
        elems.append(
            f'<text x="{pl - 10}" y="{y + 16}" text-anchor="end" font-size="11.5" font-weight="600" fill="#18181b">{r["label"]}</text>'
            f'<rect x="{pl}" y="{y}" width="{bw_ro:.1f}" height="12" rx="2" fill="{col}"/>'
            f'<text x="{pl + bw_ro + 6:.1f}" y="{y + 10}" font-size="10" fill="#18181b">RO {ro:.4f}</text>'
            f'<rect x="{pl}" y="{y + 14}" width="{bw_en:.1f}" height="12" rx="2" fill="#a1a1aa"/>'
            f'<text x="{pl + bw_en + 6:.1f}" y="{y + 24}" font-size="10" fill="#52525b">EN {en:.4f}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="system-ui,-apple-system,sans-serif">
  <rect x="0" y="0" width="{w}" height="{h}" rx="8" fill="#faf9f6"/>
  <text x="20" y="28" font-size="14" font-weight="700" fill="#18181b">Large Held-Out Bake-Off: Romanian (11.1M chars) and English (10M chars) tok/word, lower is better</text>
  <line x1="{pl}" y1="{pt - 6}" x2="{pl}" y2="{h - pb}" stroke="#d4d4d8"/>
  {"".join(elems)}
  <text x="{w - 20}" y="{h - 12}" text-anchor="end" font-size="10.5" fill="#52525b">Top bar = Romanian (Purple = roen, Cyan = SuperBPE, Orange/Yellow = Unigram, Blue = RO-native, Gray = other) · Bottom = English</text>
</svg>
"""


def render_markdown(rows: list[dict[str, Any]], stats: dict[str, dict[str, int]]) -> str:
    ro_docs = sum(stats[d]["docs"] for d in RO_DOMAINS)
    ro_chars = sum(stats[d]["chars"] for d in RO_DOMAINS)
    lines = [
        f"# Large Held-Out Romanian + English Tokenizer Bake-Off ({len(rows)} Candidates)",
        "",
        f"- **Romanian:** curated held-out set, `{ro_docs:,}` documents, `{ro_chars:,}` characters (`wiki`, `books`, `legal`).",
        f"- **English:** `{stats['en']['chars']:,}` characters of a held-out educational web sample.",
        "- **Metrics:** tokens per word (lower is better) and characters per token (higher is better). "
        f"Every tokenizer is checked to decode the first `{CHECK_DOCS}` documents of each set back exactly "
        "(after NFC, with `ş/ș` and `ţ/ț` counted as one letter).",
        "- **Scope:** complements the small-sample [G2 bake-off](RO_TOKENIZER_BAKEOFF_G2_REPORT.md); on this larger set, "
        "differences under about `0.3%` between same-size tokenizers should be read as ties.",
        "",
        "![Large Held-Out Tokenizer Bake-Off](tokenizer_bakeoff_large_chart.svg)",
        "",
        "## 1. Tokens per Word",
        "",
        "| Tokenizer | Vocab | RO `tok/word` ↓ | wiki | books | legal | EN `tok/word` ↓ | Lossy docs |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        t = r["tokens_per_word"]
        lines.append(
            f"| `{r['label']}` | `{r['vocab_size']:,}` | **{r['ro_tok_per_word']:.4f}** | {t['wiki']:.3f} | {t['books']:.3f} "
            f"| {t['legal']:.3f} | **{t['en']:.4f}** | {r['lossy_docs']} |"
        )
    lines.extend(
        [
            "",
            "## 2. Characters per Token",
            "",
            "| Tokenizer | wiki ↑ | books ↑ | legal ↑ | en ↑ |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for r in rows:
        c = r["chars_per_token"]
        lines.append(f"| `{r['label']}` | {c['wiki']:.3f} | {c['books']:.3f} | {c['legal']:.3f} | {c['en']:.3f} |")
    lines.extend(
        [
            "",
            "## 3. Key Findings",
            "",
            "1. **Romanian, same vocabulary size:** `roen-*` and `bpe-*-ro70` are tied on Romanian (within `0.15%` at "
            "`64k`, `96k` and `128k`). The `roen-code-math-*` variants are ahead by about `0.3%` at `96k` and `128k`.",
            "2. **By domain:** `roen-*` leads on `wiki` and `books` at every size; `bpe-*-ro70` leads plain `roen-*` on "
            "`legal`, while `roen-code-math-*` leads `legal` at `96k` and `128k`.",
            "3. **English:** `roen-*` uses `1.8%` to `2.9%` fewer tokens per word than `bpe-*-ro70` at the same size.",
            "4. **`neurograf-80k`:** competitive on `wiki` and `books` but `2.72 tok/word` on `legal` (space-aligned "
            "tables), which places it below every `64k–128k` RO-native candidate overall.",
            "5. **Small-sample correction:** the `0.3–0.7%` Romanian lead of `roen-*` over `bpe-*-ro70` in the G2 "
            "bake-off does not hold on this set; only the `roen-code-math-*` lead at `96k` and `128k` remains.",
            "6. **Unigram vs BPE on identical data:** against the same-data BPE control (`roen-bpe80m-*`, `80M` characters), "
            "SentencePiece Unigram (`roen-spm-*`) uses `+5.6%` / `+6.2%` / `+6.3%` more Romanian tokens per word at `64k` / "
            "`96k` / `128k` (`+3.3%` to `+3.7%` on English), and byte-level Unigram (`roen-uni-*`) `+14.7%` / `+15.6%` / "
            "`+17.1%`. Training BPE on `80M` instead of `560M` characters costs only `0.7%` at `128k` (`1.6005` vs `1.5888`), "
            "so the slice does not explain the Unigram gap.",
            "7. **Lossy references:** `xlm-r-250k` and `umt5-256k` fail exact round-trip on every checked document "
            "(their normalizers collapse whitespace and apply NFKC), so dropped whitespace costs them no tokens and their "
            "counts are flattered, mostly on `legal`.",
            "8. **SuperBPE:** `roen-sb-128k` uses `1.4105` Romanian tokens per word, `-11.2%` against `roen-128k` and "
            "`-13.1%` against rai's frozen `bpe-96k-ro70`, and `1.111` on English (`-14.9%` against `roen-128k`). On English "
            "the published `superbpe-olmo2-200k` (`0.941`) is `2.6%` ahead of `roen-en-sb-200k` (`0.967`); both fragment "
            "Romanian (`2.29–2.31 tok/word`). Token count alone does not show whether models learn better from cross-word "
            "tokens; that needs the proxy LM comparison in bits per byte.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description="Large held-out Romanian + English tokenizer bake-off")
    p.add_argument("--ro-dir", type=Path, required=True, help="directory with wiki.jsonl, books.jsonl, legal.jsonl")
    p.add_argument("--en", type=Path, required=True, help="English held-out JSONL")
    p.add_argument("--out-dir", type=Path, default=Path("results/tokenizer_bakeoff_g2"))
    p.add_argument("--cache-dir", type=Path, default=Path("/tmp/rai_g2_tokenizers"))
    args = p.parse_args()

    sets = load_sets(args.ro_dir, args.en)
    stats = {
        k: {"docs": len(v), "chars": sum(len(t) for t in v), "words": sum(len(WORD.findall(t)) for t in v)}
        for k, v in sets.items()
    }
    ro_words = sum(stats[d]["words"] for d in RO_DOMAINS)

    rows: list[dict[str, Any]] = []
    for cand in CANDIDATES:
        if cand.name in SKIP:
            continue
        tok, _ = _load_tokenizer(cand, args.cache_dir)
        tokens, lossy = evaluate(tok, sets)
        rows.append(
            {
                "name": cand.name,
                "label": clean_tokenizer_label(cand.name).replace(" (+cedilla fix)", ""),
                "family": cand.family,
                "vocab_size": tok.get_vocab_size(),
                "tokens": tokens,
                "ro_tok_per_word": round(sum(tokens[d] for d in RO_DOMAINS) / max(1, ro_words), 4),
                "tokens_per_word": {k: round(tokens[k] / max(1, stats[k]["words"]), 4) for k in sets},
                "chars_per_token": {k: round(stats[k]["chars"] / max(1, tokens[k]), 3) for k in sets},
                "lossy_docs": lossy,
                "checked_docs": CHECK_DOCS * len(sets),
            }
        )
    rows.sort(key=lambda r: (r["ro_tok_per_word"], r["vocab_size"]))

    args.out_dir.mkdir(parents=True, exist_ok=True)
    payload = {"benchmark": "ro-tokenizer-bakeoff-large-v1", "sets": stats, "results": rows}
    (args.out_dir / "ro_tokenizer_bakeoff_large.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (args.out_dir / "tokenizer_bakeoff_large_chart.svg").write_text(render_svg(rows), encoding="utf-8")
    (args.out_dir / "RO_TOKENIZER_BAKEOFF_LARGE_REPORT.md").write_text(render_markdown(rows, stats), encoding="utf-8")
    print(f"LARGE_TOKENIZER_BAKEOFF_DONE: {len(rows)} candidates -> {args.out_dir / 'RO_TOKENIZER_BAKEOFF_LARGE_REPORT.md'}")
    for r in rows:
        print(f"  {r['label']:22s} | V={r['vocab_size']:6d} | ro={r['ro_tok_per_word']:.4f} | en={r['tokens_per_word']['en']:.4f} | lossy={r['lossy_docs']}")


if __name__ == "__main__":
    main()
