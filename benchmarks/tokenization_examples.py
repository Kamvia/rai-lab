#!/usr/bin/env python3
# File: benchmarks/tokenization_examples.py
"""Tokenization examples: how each G2 candidate splits Romanian, English, code and numbers.

Writes, under --out-dir (default: tokenization/):
  README.md                   index: tokenizers with total token counts, links to every page
  tokenizers/<name>.md        one page per tokenizer: every example, its pieces and token count
  by-category/<category>.md   one page per category: every example, all tokenizers side by side
  tokenization_examples.json  the same data, machine-readable

Pieces are the tokenizer's own tokens, made readable: · is a space, ↵ a newline, → a tab,
‹C8› a byte that is only part of a character (a letter split across tokens), ⟦..⟧ a roen clitic
unit. With --roen-dir, the roen clitic-entity tokenizers (roen-ent-64k, and roen-ent-sb-128k when
present) are included too.

    python3 benchmarks/tokenization_examples.py [--roen-dir ROEN_REPO]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ro_tokenizer_bakeoff_g2 import CANDIDATES, _load_tokenizer, clean_tokenizer_label  # noqa: E402

EXAMPLES: dict[str, list[str]] = {
    "common_words": [
        "și", "pentru", "România", "București", "guvernul", "oamenii", "frumoasă", "întotdeauna",
        "calculator", "dezvoltare", "învățământ", "sănătate", "mulțumesc", "țară",
    ],
    "long_words": [
        "constituționalitate", "neconstituționalitatea", "responsabilitatea", "internaționalizare",
        "antiinflaționist", "binecuvântare", "nemaipomenit", "dezinformare", "autodeterminare",
        "electroalimentare",
    ],
    "inflection": [
        "casă casa casei caselor", "copil copilul copilului copiilor", "frumos frumoasă frumoși frumoaselor",
        "lucrez lucrăm lucraserăm lucrând", "știu știm știuserăm știind", "hotărăsc hotărâm hotărâserăm hotărând",
        "țară țara țării țărilor", "pădure pădurea pădurii pădurilor",
    ],
    "clitics": [
        "S-a dus acasă.", "L-am văzut ieri.", "Nu mi-a spus nimic.", "Într-o zi de vară.", "N-am timp acum.",
        "Să-și ia haina.", "Spune-mi-o!", "Dându-i-le, a plecat.", "Ce-ai făcut?", "Dintr-un oraș mic.",
        "M-aș duce mâine.", "I-am dat cartea.",
    ],
    "clitics_perfect": [
        "M-a sunat aseară.", "Te-a căutat cineva.", "L-au prins pe hoț.", "I-au scris o scrisoare.",
        "Ne-a invitat la masă.", "V-a plăcut filmul?", "Le-am spus adevărul.", "Ți-am adus ceva.",
        "Mi-ai promis.", "S-au întâlnit la gară.", "Și-a cumpărat o mașină.", "Și-au luat rămas-bun.",
        "V-ați gândit bine?", "Ne-ați ajutat mult.", "L-ați văzut?", "M-ați înțeles?",
    ],
    "clitics_double": [
        "Mi-l dai și mie?", "Ți-o dau mâine.", "I-l trimit azi.", "Ni-l prezintă directorul.", "Vi-l recomand.",
        "Li-l arăt eu.", "Mi-i aduce fratele.", "Ți-le dau înapoi.", "Mi l-a dat ieri.", "Ți l-am trimis.",
        "Nu ți le-am dat.", "Și l-a asumat.", "Să mi-l dai.", "Nu mi-o mai cere.",
    ],
    "clitics_negation": [
        "N-am înțeles.", "N-a venit nimeni.", "N-au plecat încă.", "N-ai dreptate.", "N-ați auzit?",
        "N-aș zice asta.", "N-o cunosc.", "N-are rost.", "Nu-i nimic.", "Nu-l mai văd.", "Nu-mi place.",
        "Nu-ți face griji.", "Nu-s acasă.", "N-o să meargă.",
    ],
    "clitics_mood": [
        "M-aș bucura.", "L-aș întreba.", "S-ar putea.", "I-ar plăcea.", "Ne-am duce dacă am putea.",
        "V-ați supăra?", "Să-mi spui tot.", "Să-ți fie de bine.", "Să-i spunem.", "Să-l chemăm.",
        "Să-și facă temele.", "O să-l sun.", "Am să-ți scriu.", "Hai s-o facem!", "Ar fi bine s-o știi.",
    ],
    "clitics_prepositions": [
        "Într-un an.", "Dintr-o dată.", "Printr-un miracol.", "Printr-o fereastră.", "Dintr-un motiv.",
        "De-a lungul râului.", "Pe-a doua zi.", "De-a dreptul.", "De-un an.", "Pe-un drum lung.",
        "Câte-o dată.", "Într-însul.", "La-nceput a fost cuvântul.",
    ],
    "clitics_enclitic": [
        "Spune-mi adevărul!", "Dă-mi-l!", "Adu-mi-o aici.", "Du-te acasă!", "Uită-te la mine.", "Ia-l cu tine.",
        "Lasă-mă în pace.", "Fă-o acum.", "Spuneți-mi!", "Dați-mi-le!", "Zi-i ce vrei.", "Las-o baltă.",
        "Ajută-ne!", "Întoarce-te!", "Gândește-te bine.", "Spunându-mi asta, a plecat.", "Făcându-se seară.",
        "Dându-și seama de greșeală.", "Fără a-l întreba.", "Înainte de a-și da seama.",
    ],
    "clitics_literary": [
        "Dusu-s-a.", "Văzutu-l-am.", "Fost-a odată ca niciodată.", "Inima-mi bate.", "Mama-ți spune.",
        "Casa-i mare.", "Uite-l!", "Iată-l!", "Iat-o!", "Adu-ți aminte.",
    ],
    "clitics_colloquial": [
        "C-am zis eu.", "C-o să plouă.", "Că-i frig.", "De-aia am venit.", "D-aia.", "De-acum înainte.",
        "Pe-acolo.", "P-aici.", "Ca-n povești.", "Pân-acum.", "Mi-e foame.", "Ți-e dor de casă?",
        "Care-i problema?", "Ce-i asta?", "Cine-a fost?", "Unde-ai fost?", "Cum ți-a mers?", "Când l-ai văzut?",
        "Mi-s dragi.", "Nu-i așa?",
    ],
    "clitics_variants": [
        "S-A DUS ACASĂ.", "ÎNTR-O ZI.", "s-a dus.", "Sa-mi spui.", "Si-a luat haina.", "Intr-o zi.", "Da-mi-l!",
        "Dandu-i-le.", "Sa-si ia haina.", "S\u2013a dus.", "S\u2011a dus.", "S - a dus.", "Sa dus acasă.",
        "S'a dus.", "Într'o zi.",
    ],
    "clitics_ambiguous": [
        "Ia cartea. I-a dat cartea.", "Casa sa. S-a dus acasă.", "Merg la mare. L-a văzut.",
        "Mama. M-am dus.", "Nea Ion. Ne-a sunat.", "Vă rog. V-a sunat cineva.", "Sau poate. S-au dus.",
        "Ceai. Ce-ai făcut?", "Mai vino. M-ai uitat?",
    ],
    "clitics_not_clitics": [
        "nord-est", "Cluj-Napoca", "a II-a oară", "prim-ministru", "după-amiază", "bună-dimineața",
        "floarea-soarelui", "e-mail", "ex-ministru", "Coca-Cola", "rămas-bun", "câine-lup", "sud-vest",
        "anti-COVID", "la-la-la",
    ],
    "clitics_sentences": [
        "Nu mi-a spus nimeni că s-a mutat într-un alt oraș.",
        "Dacă l-aș fi știut, i-aș fi spus să nu se ducă.",
        "Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit.",
        "Dându-și seama că n-are timp, s-a grăbit să-i scrie.",
        "Spune-mi ce-ai făcut și nu-ți mai face griji.",
        "De-a lungul anilor, și-au construit singuri casa.",
        "Te-am căutat peste tot, dar n-am reușit să te găsesc.",
        "Ia-l de mână și du-l acasă, că s-a făcut târziu.",
        "Nu știu dacă mi-ar plăcea să mă mut într-o țară străină.",
        "Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap.",
    ],
    "diacritics": [
        "Știința și țara", "Ştiinţa şi ţara", "Stiinta si tara", "ȘTIINȚA ȘI ȚARA", "fată față", "pește peste",
        "mână mana", "rău rau", "Țepeș", "Ţepeş",
    ],
    "names_places": [
        "Ștefan cel Mare", "Mihai Eminescu", "Cluj-Napoca", "Bistrița-Năsăud", "Târgu Mureș", "Dunărea",
        "Munții Făgăraș", "Iași", "Timișoara", "Constanța",
    ],
    "numbers_dates": [
        "12.345,67 lei", "1 decembrie 1918", "ora 07:42", "3,5%", "2026-12-30", "1.000.000", "a XX-a",
        "Anul 2026", "tel. 0721 000 000",
    ],
    "legal_admin": [
        "Art. 5 alin. (2) lit. b)", "OUG nr. 155/2024", "Monitorul Oficial al României, Partea I",
        "în termen de 30 de zile lucrătoare", "Codul de procedură civilă", "hotărârea definitivă și irevocabilă",
    ],
    "romgleza_tech": [
        "Am făcut deploy pe staging.", "fine-tuning-ul modelului", "un meeting cu stakeholderii",
        "click pe butonul de login", "upload-ul fișierului", "am dat push pe branch", "release-ul de vineri",
    ],
    "multiword_ro": [
        "de asemenea", "în ceea ce privește", "în conformitate cu", "pe de altă parte", "în același timp",
        "din ce în ce mai mult", "cu toate acestea", "în primul rând", "la nivel național", "în cazul în care",
        "Monitorul Oficial al României", "Uniunea Europeană", "Banca Națională a României", "Curtea Constituțională",
        "în termen de 30 de zile", "potrivit legii", "s-a dus într-o zi la București",
        "De asemenea, s-a stabilit că nu e cazul.", "În ceea ce mă privește, n-am nimic de adăugat.",
        "Cu toate acestea, l-am sunat a doua zi.",
    ],
    "sentences_ro": [
        "Banca Națională a României a menținut rata dobânzii.",
        "Copiii învață la școală despre istoria țării.",
        "Mâine dimineață plecăm spre munte cu trenul de la ora opt.",
        "Legea intră în vigoare la trei zile de la publicare.",
        "Nu știu dacă o să reușim să terminăm proiectul până vineri.",
        "Pe malurile Dunării, diminețile aduc mireasma stufului ud.",
    ],
    "english": [
        "the", "internationalization", "doesn't", "Tokenization splits text into pieces.",
        "The quick brown fox jumps over the lazy dog.", "Romanian uses five letters with diacritics.",
    ],
    "code": [
        "def get_user_name(user_id: int) -> str:", "for (let i = 0; i < n; i++) {",
        "SELECT * FROM users WHERE id = 42;", "if err != nil { return err }", "<div class=\"container\">",
    ],
    "layout_symbols": [
        "Anexa nr. 2" + " " * 12 + "Tabelul 3", "\tIndentat\n\tpe două rânduri", "Mulțumesc! 😊",
        "CO₂ și H₂O", "x² + y² = z²", "„citat” – «ghilimele»",
    ],
}

NOTES: dict[str, str] = {"bpe-96k-ro70": "rai's frozen tokenizer"}

CATEGORY_TITLES: dict[str, str] = {
    "common_words": "Common Romanian words",
    "long_words": "Long and derived words",
    "inflection": "Inflection (one word, several forms)",
    "clitics": "Clitics: basics",
    "clitics_perfect": "Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)",
    "clitics_double": "Clitics: two pronouns (mi-l, ți-o, mi l-a)",
    "clitics_negation": "Clitics: negation (n-am, nu-i, nu-mi)",
    "clitics_mood": "Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)",
    "clitics_prepositions": "Clitics: prepositions and articles (într-un, de-a, pe-un)",
    "clitics_enclitic": "Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)",
    "clitics_literary": "Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)",
    "clitics_colloquial": "Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)",
    "clitics_variants": "Clitics: capitals, missing diacritics, dash and apostrophe variants",
    "clitics_ambiguous": "Clitic or not: same letters, different words (ia / i-a, sa / s-a)",
    "clitics_not_clitics": "Hyphenated words that are not clitics (nord-est, prim-ministru)",
    "clitics_sentences": "Clitic-dense sentences",
    "diacritics": "Diacritics: comma-below, cedilla, none, capitals",
    "names_places": "Names and places",
    "numbers_dates": "Numbers, dates, money",
    "legal_admin": "Legal and administrative",
    "romgleza_tech": "Romanian-English mix (tech)",
    "multiword_ro": "Multi-word expressions (de asemenea, în ceea ce privește)",
    "sentences_ro": "Romanian sentences",
    "english": "English",
    "code": "Code",
    "layout_symbols": "Whitespace, symbols, emoji",
}

BYTE_TOKEN = re.compile(r"^<0x([0-9A-Fa-f]{2})>$")
ST_ONE_FORM = str.maketrans({"\u015f": "\u0219", "\u015e": "\u0218", "\u0163": "\u021b", "\u0162": "\u021a"})


def same_text(a: str, b: str) -> bool:
    """Equal after NFC, with ş/ș and ţ/ț counted as one letter (normalization, not loss)."""
    canon = lambda t: unicodedata.normalize("NFC", t).translate(ST_ONE_FORM)  # noqa: E731
    return canon(a) == canon(b)


def _bytes_to_unicode() -> dict[int, str]:
    """GPT-2 byte-level alphabet: every byte maps to one printable character."""
    bs = list(range(ord("!"), ord("~") + 1)) + list(range(ord("¡"), ord("¬") + 1)) + list(range(ord("®"), ord("ÿ") + 1))
    cs = bs[:]
    n = 0
    for b in range(256):
        if b not in bs:
            bs.append(b)
            cs.append(256 + n)
            n += 1
    return dict(zip(bs, (chr(c) for c in cs)))


UNICODE_TO_BYTE: dict[str, int] = {v: k for k, v in _bytes_to_unicode().items()}


def _visible(text: str) -> str:
    return text.replace(" ", "·").replace("\n", "↵").replace("\t", "→").replace("\ue000", "⟦").replace("\ue001", "⟧")


def _decode_bytes(raw: bytes) -> str:
    """UTF-8 text, with bytes that are only part of a character shown as ‹XX›."""
    out: list[str] = []
    i = 0
    while i < len(raw):
        for size in (1, 2, 3, 4):
            chunk = raw[i : i + size]
            try:
                out.append(chunk.decode("utf-8"))
                i += size
                break
            except UnicodeDecodeError:
                continue
        else:
            out.append(f"‹{raw[i]:02X}›")
            i += 1
    return "".join(out)


def _is_byte_level(tok: Any) -> bool:
    spec = json.loads(tok.to_str())

    def has(node: Any) -> bool:
        if isinstance(node, dict):
            return node.get("type") == "ByteLevel" or any(has(v) for v in node.values())
        if isinstance(node, list):
            return any(has(v) for v in node)
        return False

    return has(spec.get("decoder")) or has(spec.get("pre_tokenizer"))


def render_piece(token: str, byte_level: bool) -> str:
    if byte_level and token and all(c in UNICODE_TO_BYTE for c in token):
        return _visible(_decode_bytes(bytes(UNICODE_TO_BYTE[c] for c in token)))
    m = BYTE_TOKEN.match(token)
    if m:
        return f"‹{m.group(1).upper()}›"
    return _visible(token.replace("▁", " "))


@dataclass
class Subject:
    name: str
    family: str
    vocab: int
    encode_tokens: Any  # str -> list[str] (rendered pieces)
    round_trip: Any  # str -> bool (decodes back to the same text)


def _plain_subject(name: str, family: str, tok: Any) -> Subject:
    byte_level = _is_byte_level(tok)

    def enc(text: str) -> list[str]:
        ids = tok.encode(text, add_special_tokens=False).ids
        return [render_piece(tok.id_to_token(i), byte_level) for i in ids]

    def rt(text: str) -> bool:
        return same_text(tok.decode(tok.encode(text, add_special_tokens=False).ids), text)

    return Subject(name, family, tok.get_vocab_size(), enc, rt)


def _entity_subject(roen_dir: Path, model: str, label: str, family: str) -> Subject:
    sys.path.insert(0, str(roen_dir.resolve() / "roen_tokenizer"))
    import clitics  # noqa: E402

    etok = clitics.EntityTokenizer.from_dir(roen_dir / "models" / model)
    codepoints = getattr(etok.inv, "codepoints", False)

    def enc(text: str) -> list[str]:
        ids = etok.encode(text)
        pieces = [render_piece(etok.tok.id_to_token(i), True) for i in ids]
        if codepoints:  # units are Private Use Area-A code points: show them as ⟦..⟧
            pieces = [_visible(etok.inv.decode_codepoints(p)) for p in pieces]
        return pieces

    return Subject(label, family, etok.get_vocab_size(), enc,
                   lambda text: same_text(etok.decode(etok.encode(text)), text))


def collect(subjects: list[Subject]) -> list[dict[str, Any]]:
    rows = []
    for s in subjects:
        per: dict[str, list[dict[str, Any]]] = {}
        for cat, texts in EXAMPLES.items():
            per[cat] = []
            for t in texts:
                pieces = s.encode_tokens(t)
                per[cat].append({"text": t, "tokens": len(pieces), "exact": s.round_trip(t), "pieces": pieces})
        total = sum(e["tokens"] for es in per.values() for e in es)
        lossy = sum(not e["exact"] for es in per.values() for e in es)
        rows.append({"name": s.name, "family": s.family, "vocab_size": s.vocab, "total_tokens": total,
                     "lossy_examples": lossy, "examples": per})
    return rows


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def _cell(text: str) -> str:
    """Markdown table cell: pipes escaped, newlines and tabs shown."""
    return text.replace("\n", "↵").replace("\t", "→").replace("|", "\\|")


def _pieces(pieces: list[str]) -> str:
    return "`" + " │ ".join(p.replace("`", "ˋ").replace("|", "\\|") for p in pieces) + "`"


LEGEND = ("Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · "
          "`⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text "
          "(after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).")


def render_tokenizer_page(row: dict[str, Any]) -> str:
    label = clean_tokenizer_label(row["name"])
    note = f" ({NOTES[row['name']]})" if row["name"] in NOTES else ""
    lines = [f"# {label}{note}", "", f"Family: {row['family']} · vocabulary `{row['vocab_size']:,}` · "
             f"**{row['total_tokens']}** tokens over all examples, {row['lossy_examples']} not decoded back exactly. "
             "[All tokenizers](../README.md)", "", LEGEND, ""]
    for cat, entries in row["examples"].items():
        lines += [f"## {CATEGORY_TITLES[cat]}", "", "| Text | Tokens | Exact | Pieces |", "|---|---:|:-:|---|"]
        for e in entries:
            lines.append(f"| {_cell(e['text'])} | {e['tokens']} | {'✓' if e['exact'] else '✗'} | {_pieces(e['pieces'])} |")
        lines.append("")
    return "\n".join(lines)


def render_category_page(cat: str, rows: list[dict[str, Any]]) -> str:
    lines = [f"# {CATEGORY_TITLES[cat]}", "", f"Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)",
             "", LEGEND, ""]
    for i, text in enumerate(EXAMPLES[cat]):
        lines += [f"## {_cell(text)}", "", "| Tokenizer | Tokens | Exact | Pieces |", "|---|---:|:-:|---|"]
        ranked = sorted(rows, key=lambda r: (r["examples"][cat][i]["tokens"], r["vocab_size"]))
        for r in ranked:
            e = r["examples"][cat][i]
            lines.append(f"| [{clean_tokenizer_label(r['name'])}](../tokenizers/{slug(r['name'])}.md) | {e['tokens']} "
                         f"| {'✓' if e['exact'] else '✗'} | {_pieces(e['pieces'])} |")
        lines.append("")
    return "\n".join(lines)


FOCUS = [  # same 80M-character training slice, so token counts compare the method, not the data
    ("roen-bpe80m-64k", "BPE 64k (control)"),
    ("roen-ent-64k (clitic units)", "clitic units 64k"),
    ("roen-bpe80m-128k", "BPE 128k (control)"),
    ("roen-sb80m-128k", "multi-word 128k"),
    ("roen-ent-sb-128k (clitic units + multi-word)", "clitic units + multi-word 128k"),
]
FOCUS_CATEGORIES = [c for c in EXAMPLES if c.startswith("clitics")] + ["multiword_ro", "sentences_ro"]


def render_focus_page(rows: list[dict[str, Any]]) -> str | None:
    """Clitic units and multi-word tokens side by side, on tokenizers trained on the same data."""
    by = {r["name"]: r for r in rows}
    cols = [(n, label) for n, label in FOCUS if n in by]
    if len(cols) < 2:
        return None
    lines = ["# Clitic units and multi-word tokens", "",
             "Tokenizers trained on the same 80M-character slice of the roen mix, so the differences come from the "
             "method, not the data: plain BPE, BPE with Romanian clitic units (`⟦s-a⟧`, `⟦^⟧` marks a capital, "
             "`⟦~⟧` missing diacritics), multi-word BPE (SuperBPE), and both together, where a unit can merge with "
             "its neighbours (`⟦s-a⟧·dus`). [All tokenizers](README.md)", "", LEGEND, "",
             "## Totals", "", "| Category | " + " | ".join(label for _, label in cols) + " |",
             "|---|" + "---:|" * len(cols)]
    for cat in FOCUS_CATEGORIES:
        lines.append(f"| [{CATEGORY_TITLES[cat]}](by-category/{cat}.md) | "
                     + " | ".join(str(sum(e["tokens"] for e in by[n]["examples"][cat])) for n, _ in cols) + " |")
    lines.append("| **All of these** | " + " | ".join(
        f"**{sum(e['tokens'] for c in FOCUS_CATEGORIES for e in by[n]['examples'][c])}**" for n, _ in cols) + " |")
    lines.append("")
    for cat in FOCUS_CATEGORIES:
        lines += [f"## {CATEGORY_TITLES[cat]}", "", "| Text | " + " | ".join(label for _, label in cols) + " |",
                  "|---|" + "---|" * len(cols)]
        for i, text in enumerate(EXAMPLES[cat]):
            cells = []
            for n, _ in cols:
                e = by[n]["examples"][cat][i]
                cells.append(f"{e['tokens']}{'' if e['exact'] else ' ✗'}: {_pieces(e['pieces'])}")
            lines.append(f"| {_cell(text)} | " + " | ".join(cells) + " |")
        lines.append("")
    return "\n".join(lines)


def render_index(rows: list[dict[str, Any]]) -> str:
    n_examples = sum(len(v) for v in EXAMPLES.values())
    lines = [
        "# Tokenization Examples",
        "",
        f"How {len(rows)} tokenizers split the same {n_examples} examples: Romanian words, inflection, clitics, "
        "diacritic variants, names, numbers, legal text, Romanian-English mix, English, code and symbols. "
        "Generated by `benchmarks/tokenization_examples.py`.",
        "",
        "These are illustrations, not a benchmark: the examples are short and many are single words, which favours "
        "tokenizers that add a word-start marker (SentencePiece). For measured comparisons see the "
        "[G2 bake-off](../results/tokenizer_bakeoff_g2/RO_TOKENIZER_BAKEOFF_G2_REPORT.md) and the "
        "[large held-out bake-off](../results/tokenizer_bakeoff_g2/RO_TOKENIZER_BAKEOFF_LARGE_REPORT.md).",
        "",
        LEGEND,
        "",
        "## By category",
        "",
    ]
    if render_focus_page(rows) is not None:
        lines[-2:-2] = ["Side by side on the same training data: [clitic units and multi-word tokens](clitic_units_multiword.md).", ""]
    for cat, title in CATEGORY_TITLES.items():
        lines.append(f"- [{title}](by-category/{cat}.md) ({len(EXAMPLES[cat])} examples)")
    lines += ["", "## By tokenizer (total tokens over all examples, fewest first)", "",
              "| Tokenizer | Family | Vocab | Total tokens | Not exact |", "|---|---|---:|---:|---:|"]
    for r in sorted(rows, key=lambda r: (r["total_tokens"], r["vocab_size"])):
        note = f" ({NOTES[r['name']]})" if r["name"] in NOTES else ""
        lines.append(f"| [{clean_tokenizer_label(r['name'])}](tokenizers/{slug(r['name'])}.md){note} | {r['family']} "
                     f"| `{r['vocab_size']:,}` | {r['total_tokens']} | {r['lossy_examples']} |")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description="Tokenization examples per tokenizer")
    p.add_argument("--out-dir", type=Path, default=Path("tokenization"))
    p.add_argument("--cache-dir", type=Path, default=Path("/tmp/rai_g2_tokenizers"))
    p.add_argument("--roen-dir", type=Path, default=None, help="roen repository root, to include roen-ent-64k")
    args = p.parse_args()

    subjects = []
    for cand in CANDIDATES:
        if cand.name == "neurograf-80k (raw)":
            continue
        tok, _ = _load_tokenizer(cand, args.cache_dir)
        name = "neurograf-80k" if cand.name.startswith("neurograf") else cand.name
        subjects.append(_plain_subject(name, cand.family, tok))
    if args.roen_dir is not None:
        from tokenizers import Tokenizer

        have = {s.name for s in subjects}
        for model, family in (("roen-bpe80m-64k", "BPE-control"), ("roen-bpe80m-128k", "BPE-control"),
                              ("roen-sb80m-128k", "SuperBPE-control")):
            path = args.roen_dir / "models" / model / "tokenizer.json"
            if path.is_file() and model not in have:
                subjects.append(_plain_subject(model, family, Tokenizer.from_file(str(path))))
        subjects.append(_entity_subject(args.roen_dir, "roen-ent-64k", "roen-ent-64k (clitic units)", "RO-EN-entity"))
        if (args.roen_dir / "models" / "roen-ent-sb-128k").is_dir():
            subjects.append(_entity_subject(args.roen_dir, "roen-ent-sb-128k", "roen-ent-sb-128k (clitic units + multi-word)",
                                            "RO-EN-entity-SuperBPE"))
    rows = collect(subjects)

    (args.out_dir / "tokenizers").mkdir(parents=True, exist_ok=True)
    (args.out_dir / "by-category").mkdir(parents=True, exist_ok=True)
    for r in rows:
        (args.out_dir / "tokenizers" / f"{slug(r['name'])}.md").write_text(render_tokenizer_page(r), encoding="utf-8")
    for cat in EXAMPLES:
        (args.out_dir / "by-category" / f"{cat}.md").write_text(render_category_page(cat, rows), encoding="utf-8")
    (args.out_dir / "README.md").write_text(render_index(rows), encoding="utf-8")
    focus = render_focus_page(rows)
    if focus is not None:
        (args.out_dir / "clitic_units_multiword.md").write_text(focus, encoding="utf-8")
    (args.out_dir / "tokenization_examples.json").write_text(
        json.dumps({"categories": CATEGORY_TITLES, "results": rows}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    print(f"TOKENIZATION_EXAMPLES_DONE: {len(rows)} tokenizers x {sum(len(v) for v in EXAMPLES.values())} examples -> {args.out_dir}")


if __name__ == "__main__":
    main()
