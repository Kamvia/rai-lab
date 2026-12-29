# `#g2` Romanian Tokenizer & Linguistic Bake-Off (10 Candidates)

> **Scope:** Direct empirical benchmark across **4 balanced Romanian domains** (`news_economy`, `legislation_admin`, `forums_romgleza`, `literature_classic`) plus linguistic probes for **legacy cedillas (`ş/ţ → ș/ț`)**, **30 Romanian clitics**, **48 morphological inflection forms**, and **20 diacritic minimal pairs** — comparing Romanian-native BPEs (`Pax 64k/96k/128k`, `Neurograf-80k`) against `Llama-3.1`, `Mistral-Tekken`, `Qwen3`, `Salamandra-2B (256k)`, and `Gemma-2`.

![G2 Romanian Tokenizer Bake-Off](tokenizer_bakeoff_g2_chart.svg)

![G2 Clitics, Inflection and Legacy Cedilla Breakdown](tokenizer_linguistic_chart.svg)

## 1. Overall Fertility, Cedilla Parity & Linguistic Probes

| Tokenizer | Vocab | RO `tok/word` ↓ | `words / 1k tok` ↑ | Strip-Diac Δ | Cedilla `ş/ţ` ID Parity | Cedilla Token Δ | Clitics (`tok/form`) ↓ | Inflection (`tok/form`) ↓ | Min-Pairs Distinct |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `pax-bpe-128k-ro70` | `128,000` | **1.2528** | 798.2 | +1.0% | **100%** | **+0.0%** | 2.40 | 2.25 | 100% |
| `pax-bpe-96k-ro70` | `96,000` | **1.2784** | 782.2 | +0.9% | **100%** | **+0.0%** | 2.53 | 2.48 | 100% |
| `neurograf-80k (raw)` | `80,192` | **1.3011** | 768.6 | +1.1% | **0%** | **+89.8%** | 2.40 | 2.19 | 100% |
| `neurograf-80k (+cedilla fix)` | `80,192` | **1.3011** | 768.6 | +1.1% | **100%** | **+0.0%** | 2.40 | 2.19 | 100% |
| `pax-bpe-64k-ro70` | `64,000` | **1.3352** | 749.0 | +0.7% | **100%** | **+0.0%** | 2.53 | 2.65 | 100% |
| `salamandra-2b-256k` | `256,000` | **1.6122** | 620.3 | +3.0% | **0%** | **-3.0%** | 4.47 | 2.83 | 100% |
| `gemma-2-256k` | `256,000` | **1.8395** | 543.6 | -3.1% | **0%** | **+2.3%** | 4.90 | 4.02 | 100% |
| `mistral-tekken-131k` | `131,072` | **1.9361** | 516.5 | -2.7% | **0%** | **+21.1%** | 4.17 | 4.27 | 100% |
| `llama-3.1-128k` | `128,256` | **2.2315** | 448.1 | -11.3% | **0%** | **-1.8%** | 4.57 | 5.08 | 100% |
| `qwen3-152k` | `151,669` | **2.2472** | 445.0 | -11.1% | **0%** | **-1.0%** | 3.57 | 4.08 | 100% |

## 2. Per-Domain Fertility (`tokens / word`, lower is better)

| Tokenizer | News & Economy | Legislation & Admin | Forums & Romgleză | Literature & Essay |
|---|---:|---:|---:|---:|
| `pax-bpe-128k-ro70` | 1.190 | 1.251 | 1.372 | 1.197 |
| `pax-bpe-96k-ro70` | 1.202 | 1.272 | 1.384 | 1.253 |
| `neurograf-80k (raw)` | 1.233 | 1.236 | 1.471 | 1.270 |
| `neurograf-80k (+cedilla fix)` | 1.233 | 1.236 | 1.471 | 1.270 |
| `pax-bpe-64k-ro70` | 1.282 | 1.304 | 1.442 | 1.315 |
| `salamandra-2b-256k` | 1.607 | 1.524 | 1.587 | 1.736 |
| `gemma-2-256k` | 1.828 | 1.775 | 1.680 | 2.073 |
| `mistral-tekken-131k` | 1.976 | 1.869 | 1.756 | 2.146 |
| `llama-3.1-128k` | 2.270 | 2.126 | 1.977 | 2.556 |
| `qwen3-152k` | 2.282 | 2.178 | 1.971 | 2.556 |

## 3. Key Findings for `#g2` (Data & Tokenizer) and `#g1`/`#g5`

1. **Critical `neurograf-80k` `tokenizer.json` catch (and 0-retraining fix):** Although Neurograf's paper normalized cedillas in its training corpus preprocessing pipeline, its shipped `tokenizer.json` has `normalizer: null`. When real user prompts or legacy PDFs contain cedillas (`ş/ţ`), `neurograf-80k (raw)` drops to **`0%` token-ID parity** and suffers severe byte-fallback token inflation. Injecting a 5-step `NFC + Replace(ş→ș, Ş→Ș, ţ→ț, Ţ→Ț)` normalizer directly into `tokenizer.json` (`neurograf-80k (+cedilla fix)`) restores **`100%` ID parity and `0.0%` inflation** with zero vocabulary retraining.
2. **Romanian-native `64k–96k` BPEs dominate multilingual `128k–256k` tokenizers on clitics, inflection, and serving:** `BSC-LT/salamandra-2b` (`256k`, 35 EU languages) fragments Romanian text and clitics significantly more than `pax-bpe-64k/96k-ro70` or `neurograf-80k` while carrying a 3–4× larger embedding/`lm_head` matrix (see real Blackwell `GB10`/`RTX 5090` throughput measurements in `results/vocab_choice/VOCAB_CHOICE_BLACKWELL_REPORT.md`).
