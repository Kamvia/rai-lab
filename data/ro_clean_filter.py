#!/usr/bin/env python3
"""Ro-Clean-Filter: Deterministic Romanian Pretraining Corpus Cleaner & Boilerplate Filter.

Directly addresses the empirical failure modes discovered during RAI-100M pretraining
and annealing on Romanian Wikipedia:
  1. Legacy cedilla normalization (ş/ţ -> ș/ț) + Unicode NFC.
  2. Strips Romanian Wikipedia citation / archive boilerplate (`^ „copie arhivă”`,
     `Arhivat din original la ...`, `Accesat în ...`, `Wikimedia Commons conține...`,
     `Lipsește sau este vid: |title=`).
  3. Detects & rejects Romanian bot-generated stub templates (e.g. Cadastrul Apelor
     copy-paste river stubs, BNR commemorative coin spec tables, one-sentence census stubs).
  4. Enforces Romanian diacritic ratio & lexical diversity (type-token ratio / repetition guard)
     to filter SEO spam, link farms, and machine-generated repetition.
  5. Exact case-insensitive BLAKE2b deduplication with transparent drop accounting.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass, field
from typing import Any, Iterable

CEDILLA_MAP = str.maketrans({"\u015f": "\u0219", "\u015e": "\u0218", "\u0163": "\u021b", "\u0162": "\u021a"})
RO_DIACRITICS = set("ăâîșțĂÂÎȘȚ")

# Patterns observed polluting RAI-100M generations on raw rowiki
BOILERPLATE_PATTERNS = [
    # Footnote citation clusters starting with ^ a b c ... or ^ „...
    re.compile(r"\^\s*(?:[a-z]\s+){1,30}(?:„|\"|http|Arhivat|Accesat|DECRET|Conform).*", re.IGNORECASE),
    re.compile(r"\^\s*„copie arhiv[ăa]”\.?\s*Arhivat din original la[^.\n]*\.?\s*(?:Accesat [îi]n[^.\n]*\.?)?", re.IGNORECASE),
    re.compile(r"Arhivat din original la\s+\d{1,2}\s+[a-zăâîșț]+\s+\d{4}\.?", re.IGNORECASE),
    re.compile(r"Accesat [îi]n\s+\d{1,2}\s+[a-zăâîșț]+\s+\d{4}\.?", re.IGNORECASE),
    re.compile(r"Lipsește sau este vid:\s*\|[a-z_]+=\s*\(ajutor\)", re.IGNORECASE),
    re.compile(r"Wikimedia Commons conține materiale multimedia legate de[^\n]*", re.IGNORECASE),
    re.compile(r"https?://\S+", re.IGNORECASE),
]

BOT_STUB_MARKERS = (
    "cadastrul apelor - bucurești",
    "rîurile româniei - bucurești 1971",
    "cu titlul de 999‰",
    "cantul este zimțat",
    "conform zonei de clasificare a comunelor rurale",
)


@dataclass
class FilterStats:
    raw_seen: int = 0
    kept: int = 0
    dropped_short: int = 0
    dropped_low_diacritics: int = 0
    dropped_bot_stub: int = 0
    dropped_low_diversity: int = 0
    dropped_duplicate: int = 0
    boilerplate_removals: int = 0
    cedillas_fixed: int = 0
    kept_chars: int = 0
    kept_words: int = 0

    def as_dict(self) -> dict[str, Any]:
        return {
            "raw_seen": self.raw_seen,
            "kept": self.kept,
            "dropped_short": self.dropped_short,
            "dropped_low_diacritics": self.dropped_low_diacritics,
            "dropped_bot_stub": self.dropped_bot_stub,
            "dropped_low_diversity": self.dropped_low_diversity,
            "dropped_duplicate": self.dropped_duplicate,
            "boilerplate_removals": self.boilerplate_removals,
            "cedillas_fixed": self.cedillas_fixed,
            "kept_chars": self.kept_chars,
            "kept_words": self.kept_words,
            "accounting_ok": (
                self.raw_seen
                == self.kept
                + self.dropped_short
                + self.dropped_low_diacritics
                + self.dropped_bot_stub
                + self.dropped_low_diversity
                + self.dropped_duplicate
            ),
        }


def clean_romanian_text(text: str) -> tuple[str, int, int]:
    """Normalize cedillas, NFC, whitespace, and strip RO citation boilerplate."""
    cedillas = sum(1 for ch in text if ch in "\u015f\u015e\u0163\u0162")
    s = unicodedata.normalize("NFC", text.translate(CEDILLA_MAP))
    s = s.replace("\u00a0", " ")

    removals = 0
    for pat in BOILERPLATE_PATTERNS:
        s, n = pat.subn(" ", s)
        removals += n

    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r" *\n *", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s).strip()
    return s, cedillas, removals


def is_bot_stub(cleaned: str) -> bool:
    low = cleaned.casefold()
    if len(cleaned) < 1200 and any(m in low for m in BOT_STUB_MARKERS):
        return True
    # Heavy citation footnote remnant (> 5 occurrences of "^ ")
    if cleaned.count("^ ") >= 5 and len(cleaned) < 2000:
        return True
    return False


def has_healthy_lexical_diversity(cleaned: str, min_ttr: float = 0.28) -> bool:
    words = re.findall(r"[a-zA-ZăâîșțĂÂÎȘȚ]{2,}", cleaned.casefold())
    if len(words) < 40:
        return False
    # Evaluate on first 200 words so long clean articles aren't penalized by Heaps' law
    sample = words[:200]
    ttr = len(set(sample)) / len(sample)
    return ttr >= min_ttr


def filter_documents(
    docs: Iterable[str],
    *,
    min_chars: int = 400,
    min_diacritic_ratio: float = 0.015,
    min_ttr: float = 0.28,
) -> tuple[list[str], FilterStats]:
    stats = FilterStats()
    seen: set[bytes] = set()
    kept: list[str] = []

    for raw in docs:
        stats.raw_seen += 1
        cleaned, ced, rem = clean_romanian_text(raw)
        stats.cedillas_fixed += ced
        stats.boilerplate_removals += rem

        if len(cleaned) < min_chars:
            stats.dropped_short += 1
            continue

        dia = sum(1 for ch in cleaned if ch in RO_DIACRITICS)
        if dia / max(1, len(cleaned)) < min_diacritic_ratio:
            stats.dropped_low_diacritics += 1
            continue

        if is_bot_stub(cleaned):
            stats.dropped_bot_stub += 1
            continue

        if not has_healthy_lexical_diversity(cleaned, min_ttr=min_ttr):
            stats.dropped_low_diversity += 1
            continue

        digest = hashlib.blake2b(cleaned.casefold().encode("utf-8"), digest_size=16).digest()
        if digest in seen:
            stats.dropped_duplicate += 1
            continue
        seen.add(digest)

        kept.append(cleaned)
        stats.kept += 1
        stats.kept_chars += len(cleaned)
        stats.kept_words += len(cleaned.split())

    return kept, stats
