# Romanian Tokenizer & Linguistic Bake-Off (29 Candidates)

## What Is Tested, Baseline Roles & Engineering Decision

- **Task:** Measures how efficiently 29 open tokenizers encode Romanian across **4 balanced domains** (`news_economy`, `legislation_admin`, `forums_romgleza`, `literature_classic`) plus 4 Romanian linguistic stress tests: **legacy cedillas (`ş/ţ → ș/ț`, 16 sentences)**, **30 hyphenated clitics (`și-a`, `într-adevăr`, `spune-mi-o`)**, **48 morphological inflections**, and **20 diacritic minimal pairs (`fată/față`, `rău/rau`)**.
- **Why these 29 candidates are included:** Compares **RO-native BPEs** (`bpe-64k-ro70`, `bpe-96k-ro70`, `bpe-128k-ro70` — provenance and Apache-2.0 attribution in [THIRD_PARTY.md](../../THIRD_PARTY.md) — plus `neurograf-80k` raw vs patched) and the **roen RO+EN BPEs** (`roen-64k`, `roen-96k`, `roen-128k`, `roen-code-math-96k`, `roen-code-math-128k`, MIT — provenance in [THIRD_PARTY.md](../../THIRD_PARTY.md)) against an **EU 35-language reference** (`salamandra-2b-256k`) and **global multilingual references** (`llama-3.1-128k`, `mistral-tekken-131k`, `qwen3-152k`, `gemma-2-256k`) to quantify the exact token-count and linguistic advantage of a Romanian-native vocabulary.
- **What this fixes:** **Informs `ADR 0002` (Proposed)** by showing `64k–96k` RO-native BPE (`1.28–1.34 tok/word`, `-40%` to `-43%` fewer tokens than `Llama-3.1`/`Qwen3`) as a strong pretraining candidate, and catches a silent `tokenizer.json` normalizer bug where unpatched `neurograf-80k` suffers `0%` cedilla ID parity (`+89.8%` token inflation on legacy `ş/ţ`) until a deterministic `NFC + ş/ţ → ș/ț` normalizer is added. **Scope note:** uses a small 4-domain sample distinct from `VOCAB_CHOICE_BLACKWELL_REPORT.md` and measures tokenization/linguistic segmentation only — downstream answer quality and group selection of `ADR 0002` remain open.

![G2 Romanian Tokenizer Bake-Off](tokenizer_bakeoff_g2_chart.svg)

_Bar labels and the linguistic chart use the in-sentence clitic and inflection counts._

![G2 Clitics, Inflection and Legacy Cedilla Breakdown](tokenizer_linguistic_chart.svg)

## 1. Overall Fertility, Cedilla Parity & Linguistic Probes

| Tokenizer | Role | Vocab | RO `tok/word` ↓ | `words / 1k tok` ↑ | Strip-Diac Δ | Cedilla `ş/ţ` ID Parity | Cedilla Token Δ | Clitics (`tok/form`) ↓ | Clitics in-sentence ↓ | Inflection (`tok/form`) ↓ | Inflection in-sentence ↓ | Min-Pairs Distinct |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `roen-sb-128k` | RO+EN SuperBPE (roen) | `128,000` | **1.1236** | 890.0 | +0.2% | **100%** | **+0.0%** | 2.30 | **1.67** | 2.21 | **1.31** | 100% |
| `roen-128k` | RO+EN BPE (roen) | `128,000` | **1.2486** | 800.9 | +0.7% | **100%** | **+0.0%** | 2.33 | **2.10** | 2.21 | **1.29** | 100% |
| `bpe-128k-ro70` | RO-Native BPE | `128,000` | **1.2528** | 798.2 | +1.0% | **100%** | **+0.0%** | 2.40 | **2.17** | 2.25 | **1.29** | 100% |
| `roen-code-math-128k` | RO+EN BPE (roen) | `128,000` | **1.2571** | 795.5 | +0.8% | **100%** | **+0.0%** | 2.40 | **2.17** | 2.27 | **1.33** | 100% |
| `roen-bpe80m-128k` | RO+EN BPE Control (80M) | `128,000` | **1.2670** | 789.3 | -0.8% | **100%** | **+0.0%** | 2.37 | **2.17** | 2.08 | **1.27** | 100% |
| `roen-96k` | RO+EN BPE (roen) | `96,000` | **1.2699** | 787.5 | +0.9% | **100%** | **+0.0%** | 2.43 | **2.17** | 2.44 | **1.31** | 100% |
| `bpe-96k-ro70` | RO-Native BPE | `96,000` | **1.2784** | 782.2 | +0.9% | **100%** | **+0.0%** | 2.53 | **2.20** | 2.48 | **1.31** | 100% |
| `roen-code-math-96k` | RO+EN BPE (roen) | `96,000` | **1.2884** | 776.2 | +0.2% | **100%** | **+0.0%** | 2.47 | **2.20** | 2.42 | **1.33** | 100% |
| `roen-bpe80m-96k` | RO+EN BPE Control (80M) | `96,000` | **1.2983** | 770.2 | -1.4% | **100%** | **+0.0%** | 2.40 | **2.23** | 2.33 | **1.31** | 100% |
| `neurograf-80k (raw)` | RO-Native BPE | `80,192` | **1.3011** | 768.6 | +1.1% | **0%** | **+89.8%** | 2.40 | **2.20** | 2.19 | **1.23** | 100% |
| `neurograf-80k (+cedilla fix)` | RO-Native BPE (Patched) | `80,192` | **1.3011** | 768.6 | +1.1% | **100%** | **+0.0%** | 2.40 | **2.20** | 2.19 | **1.23** | 100% |
| `roen-spm-128k` | RO+EN SentencePiece Unigram (80M) | `128,000` | **1.3168** | 759.4 | +0.2% | **100%** | **+0.0%** | 3.40 | **3.40** | 1.27 | **1.27** | 100% |
| `roen-64k` | RO+EN BPE (roen) | `64,000` | **1.3295** | 752.2 | +0.2% | **100%** | **+0.0%** | 2.53 | **2.23** | 2.50 | **1.35** | 100% |
| `bpe-64k-ro70` | RO-Native BPE | `64,000` | **1.3352** | 749.0 | +0.7% | **100%** | **+0.0%** | 2.53 | **2.27** | 2.65 | **1.40** | 100% |
| `roen-spm-96k` | RO+EN SentencePiece Unigram (80M) | `96,000` | **1.3466** | 742.6 | -0.8% | **100%** | **+0.0%** | 3.47 | **3.47** | 1.42 | **1.42** | 100% |
| `roen-bpe80m-64k` | RO+EN BPE Control (80M) | `64,000` | **1.3580** | 736.4 | -1.1% | **100%** | **+0.0%** | 2.50 | **2.30** | 2.46 | **1.38** | 100% |
| `roen-spm-64k` | RO+EN SentencePiece Unigram (80M) | `64,000` | **1.3892** | 719.8 | -1.1% | **100%** | **+0.0%** | 3.47 | **3.47** | 1.46 | **1.46** | 100% |
| `roen-uni-128k` | RO+EN Byte-level Unigram (80M) | `128,000` | **1.4858** | 673.0 | -1.4% | **100%** | **+0.0%** | 2.60 | **2.67** | 2.38 | **1.67** | 100% |
| `roen-uni-96k` | RO+EN Byte-level Unigram (80M) | `96,000` | **1.5114** | 661.6 | -2.2% | **100%** | **+0.0%** | 2.60 | **2.67** | 2.48 | **1.69** | 100% |
| `roen-uni-64k` | RO+EN Byte-level Unigram (80M) | `64,000` | **1.5341** | 651.8 | -1.5% | **100%** | **+0.0%** | 2.77 | **2.87** | 2.81 | **1.73** | 100% |
| `umt5-256k` | Multilingual Unigram Ref | `256,300` | **1.5923** | 628.0 | -0.5% | **0%** | **+0.3%** | 4.53 | **3.53** | 2.77 | **1.77** | 100% |
| `salamandra-2b-256k` | EU 35-Lang Reference | `256,000` | **1.6122** | 620.3 | +3.0% | **0%** | **-3.0%** | 4.47 | **3.47** | 2.83 | **1.83** | 100% |
| `xlm-r-250k` | Multilingual Unigram Ref | `250,002` | **1.6648** | 600.7 | -2.7% | **0%** | **-1.1%** | 5.60 | **3.60** | 4.27 | **2.27** | 100% |
| `gemma-2-256k` | Global Multilingual Ref | `256,000` | **1.8395** | 543.6 | -3.1% | **0%** | **+2.3%** | 4.90 | **3.80** | 4.02 | **2.71** | 100% |
| `mistral-tekken-131k` | Global Multilingual Ref | `131,072` | **1.9361** | 516.5 | -2.7% | **0%** | **+21.1%** | 4.17 | **3.13** | 4.27 | **2.83** | 100% |
| `superbpe-olmo2-200k` | English SuperBPE Ref | `200,005` | **2.2088** | 452.7 | -13.6% | **0%** | **+3.2%** | 4.13 | **4.20** | 4.21 | **4.33** | 100% |
| `llama-3.1-128k` | Global Multilingual Ref | `128,256` | **2.2315** | 448.1 | -11.3% | **0%** | **-1.8%** | 4.57 | **3.57** | 5.08 | **4.02** | 100% |
| `roen-en-sb-200k` | English SuperBPE Ref | `199,999` | **2.2401** | 446.4 | -11.8% | **0%** | **+3.3%** | 3.67 | **3.70** | 4.00 | **4.12** | 100% |
| `qwen3-152k` | Global Multilingual Ref | `151,669` | **2.2472** | 445.0 | -11.1% | **0%** | **-1.0%** | 3.57 | **3.57** | 4.08 | **4.02** | 100% |

## 2. Per-Domain Fertility (`tokens / word`, lower is better)

| Tokenizer | News & Economy | Legislation & Admin | Forums & Romgleză | Literature & Essay |
|---|---:|---:|---:|---:|
| `roen-sb-128k` | 1.092 | 1.079 | 1.262 | 1.067 |
| `roen-128k` | 1.190 | 1.256 | 1.361 | 1.185 |
| `bpe-128k-ro70` | 1.190 | 1.251 | 1.372 | 1.197 |
| `roen-code-math-128k` | 1.202 | 1.262 | 1.355 | 1.208 |
| `roen-bpe80m-128k` | 1.221 | 1.256 | 1.384 | 1.208 |
| `roen-96k` | 1.221 | 1.272 | 1.372 | 1.214 |
| `bpe-96k-ro70` | 1.202 | 1.272 | 1.384 | 1.253 |
| `roen-code-math-96k` | 1.233 | 1.293 | 1.366 | 1.258 |
| `roen-bpe80m-96k` | 1.264 | 1.272 | 1.419 | 1.242 |
| `neurograf-80k (raw)` | 1.233 | 1.236 | 1.471 | 1.270 |
| `neurograf-80k (+cedilla fix)` | 1.233 | 1.236 | 1.471 | 1.270 |
| `roen-spm-128k` | 1.264 | 1.278 | 1.459 | 1.270 |
| `roen-64k` | 1.288 | 1.309 | 1.436 | 1.286 |
| `bpe-64k-ro70` | 1.282 | 1.304 | 1.442 | 1.315 |
| `roen-spm-96k` | 1.288 | 1.309 | 1.465 | 1.326 |
| `roen-bpe80m-64k` | 1.331 | 1.319 | 1.471 | 1.315 |
| `roen-spm-64k` | 1.331 | 1.325 | 1.529 | 1.376 |
| `roen-uni-128k` | 1.491 | 1.503 | 1.454 | 1.494 |
| `roen-uni-96k` | 1.546 | 1.518 | 1.483 | 1.500 |
| `roen-uni-64k` | 1.571 | 1.524 | 1.506 | 1.539 |
| `umt5-256k` | 1.558 | 1.529 | 1.558 | 1.725 |
| `salamandra-2b-256k` | 1.607 | 1.524 | 1.587 | 1.736 |
| `xlm-r-250k` | 1.632 | 1.544 | 1.634 | 1.854 |
| `gemma-2-256k` | 1.828 | 1.775 | 1.680 | 2.073 |
| `mistral-tekken-131k` | 1.976 | 1.869 | 1.756 | 2.146 |
| `superbpe-olmo2-200k` | 2.252 | 2.047 | 1.994 | 2.551 |
| `llama-3.1-128k` | 2.270 | 2.126 | 1.977 | 2.556 |
| `roen-en-sb-200k` | 2.276 | 2.084 | 2.052 | 2.556 |
| `qwen3-152k` | 2.282 | 2.178 | 1.971 | 2.556 |

## 3. Key Findings for Data/Tokenizer, Architecture, and Serving

1. **Critical `neurograf-80k` `tokenizer.json` catch (and 0-retraining fix):** Although Neurograf's corpus preprocessing normalized cedillas offline, its shipped `tokenizer.json` has `normalizer: null`. When real user prompts or legacy PDFs contain cedillas (`ş/ţ`), `neurograf-80k (raw)` drops to **`0%` token-ID parity** and suffers severe byte-fallback token inflation. Injecting a 5-step `NFC + Replace(ş→ș, Ş→Ș, ţ→ț, Ţ→Ț)` normalizer directly into `tokenizer.json` (`neurograf-80k (+cedilla fix)`) restores **`100%` ID parity and `0.0%` inflation** with zero vocabulary retraining.
2. **Romanian-native `64k–96k` BPEs dominate multilingual `128k–256k` tokenizers on clitics, inflection, and serving:** `BSC-LT/salamandra-2b` (`256k`, 35 EU languages) fragments Romanian text and clitics significantly more than `bpe-64k-ro70`/`bpe-96k-ro70` or `neurograf-80k` while carrying a 3–4× larger embedding/`lm_head` matrix (see real Blackwell `GB10`/`RTX 5090` throughput measurements in `results/vocab_choice/VOCAB_CHOICE_BLACKWELL_REPORT.md`).
3. **roen RO+EN BPEs match or beat the RO-only `bpe-*-ro70` at every vocabulary size while also covering English:** `roen-64k` / `roen-96k` / `roen-128k` (70% RO / 30% EN) reach `1.3295` / `1.2699` / `1.2486 tok/word` vs `1.3352` / `1.2784` / `1.2528` for `bpe-64k/96k/128k-ro70`, with equal or fewer tokens on clitics and inflection (`roen-64k` inflection `2.50` vs `2.65`) and `100%` cedilla ID parity out of the box (built-in `NFC` normalizer that maps `ș/ț` and `ş/ţ` to one form, the cedilla). The `roen-code-math-*` variants (60% RO / 25% EN / 10% code / 5% maths) give up `~0.7–0.8%` RO fertility against the same-size `roen-*` in exchange for code and maths coverage, and still beat every multilingual and EU reference.
4. **Larger held-out check:** on the 11.1M-character curated Romanian set plus a 10M-character English sample, the `roen-*` vs `bpe-*-ro70` Romanian gap shrinks to a tie (only `roen-code-math-96k/128k` stay ahead, by about `0.3%`), while `roen-*` keeps a `1.8–2.9%` English advantage; see [RO_TOKENIZER_BAKEOFF_LARGE_REPORT.md](RO_TOKENIZER_BAKEOFF_LARGE_REPORT.md).
5. **Unigram vs BPE on identical data (`80M`-character slice of the roen mix, same normalizer and special tokens):** SentencePiece Unigram (`roen-spm-*`) uses `+2.3%` / `+3.7%` / `+3.9%` more tokens per word than the same-data BPE control (`roen-bpe80m-*`) at `64k` / `96k` / `128k`, and byte-level Unigram (`roen-uni-*`) `+13%` to `+17%` more. Measured in a sentence, SentencePiece Unigram ties BPE on inflection at `128k` (`1.27` vs `1.27`) and trails it at `96k`/`64k` (`1.42`/`1.46` vs `1.31`/`1.38`), and is clearly worse on clitics (`3.40–3.47` vs `2.17–2.30`), because it splits the hyphen of `s-a`, `și-a` off by script. The published multilingual Unigram tokenizers (`xlm-r-250k`, `umt5-256k`) sit with the other `256k` multilingual references.
6. **Bare-form probe caveat:** clitics and inflection measured on the bare form favour tokenizers that prepend a word marker (SentencePiece): bare `roen-spm-128k` inflection reads `1.27` while byte-level BPE reads `2.1–2.3`, but in a sentence BPE also reaches `1.27–1.29`. Compare the in-sentence columns.
7. **SuperBPE (cross-word tokens):** `roen-sb-128k` (a `112k` roen stage 1 plus `16k` cross-word merges) reaches `1.1236 tok/word`, `-10.0%` against `roen-128k` at the same vocabulary size, and the lowest in-sentence clitic cost (`1.67` vs `2.10`), because frequent clusters and phrases (`S-a`, `L-am`, ` într-o zi`, ` la Bucureşti`) become single tokens. The English SuperBPE references (`roen-en-sb-200k`, `superbpe-olmo2-200k`) fragment Romanian like `Llama-3.1`. Fewer tokens is not by itself a better model: SuperBPE still needs the proxy LM comparison in bits per byte.
8. **rai's frozen tokenizer:** `bpe-96k-ro70` is byte-identical to rai's frozen (provisional) `tokenizer/frozen/bpe-96k-ro70` (`tokenizer.json` sha256 `ff8c655d…`).
