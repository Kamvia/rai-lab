# Large Held-Out Romanian + English Tokenizer Bake-Off (14 Candidates)

- **Romanian:** curated held-out set, `3,126` documents, `11,107,095` characters (`wiki`, `books`, `legal`).
- **English:** `10,021,481` characters of a held-out educational web sample.
- **Metrics:** tokens per word (lower is better) and characters per token (higher is better). Every tokenizer is checked to decode the first `50` documents of each set back exactly.
- **Scope:** complements the small-sample [G2 bake-off](RO_TOKENIZER_BAKEOFF_G2_REPORT.md); on this larger set, differences under about `0.3%` between same-size tokenizers should be read as ties.

![Large Held-Out Tokenizer Bake-Off](tokenizer_bakeoff_large_chart.svg)

## 1. Tokens per Word

| Tokenizer | Vocab | RO `tok/word` ↓ | wiki | books | legal | EN `tok/word` ↓ | Lossy docs |
|---|---:|---:|---:|---:|---:|---:|---:|
| `roen-code-math-128k` | `128,000` | **1.5839** | 1.651 | 1.384 | 1.620 | **1.3093** | 0 |
| `bpe-128k-ro70` | `128,000` | **1.5885** | 1.652 | 1.389 | 1.631 | **1.3302** | 0 |
| `roen-128k` | `128,000` | **1.5888** | 1.646 | 1.383 | 1.644 | **1.3059** | 0 |
| `roen-code-math-96k` | `96,000` | **1.6192** | 1.692 | 1.415 | 1.650 | **1.3325** | 0 |
| `bpe-96k-ro70` | `96,000` | **1.6236** | 1.693 | 1.420 | 1.658 | **1.3593** | 0 |
| `roen-96k` | `96,000` | **1.6239** | 1.687 | 1.411 | 1.675 | **1.3293** | 0 |
| `bpe-64k-ro70` | `64,000` | **1.6845** | 1.761 | 1.474 | 1.714 | **1.4111** | 0 |
| `roen-64k` | `64,000` | **1.6871** | 1.754 | 1.460 | 1.742 | **1.3701** | 0 |
| `salamandra-2b-256k` | `256,000` | **1.8559** | 1.895 | 1.703 | 1.903 | **1.4362** | 0 |
| `neurograf-80k` | `80,192` | **1.9524** | 1.672 | 1.457 | 2.716 | **1.6416** | 0 |
| `gemma-2-256k` | `256,000` | **2.0682** | 2.057 | 1.908 | 2.195 | **1.3079** | 0 |
| `mistral-tekken-131k` | `131,072` | **2.1525** | 2.122 | 1.988 | 2.312 | **1.3259** | 0 |
| `llama-3.1-128k` | `128,256` | **2.3367** | 2.281 | 2.232 | 2.492 | **1.2879** | 0 |
| `qwen3-152k` | `151,669` | **2.4065** | 2.384 | 2.239 | 2.555 | **1.3195** | 0 |

## 2. Characters per Token

| Tokenizer | wiki ↑ | books ↑ | legal ↑ | en ↑ |
|---|---:|---:|---:|---:|
| `roen-code-math-128k` | 3.946 | 4.134 | 4.917 | 4.621 |
| `bpe-128k-ro70` | 3.945 | 4.119 | 4.886 | 4.548 |
| `roen-128k` | 3.957 | 4.135 | 4.848 | 4.633 |
| `roen-code-math-96k` | 3.850 | 4.043 | 4.830 | 4.540 |
| `bpe-96k-ro70` | 3.848 | 4.027 | 4.804 | 4.451 |
| `roen-96k` | 3.863 | 4.052 | 4.756 | 4.551 |
| `bpe-64k-ro70` | 3.700 | 3.881 | 4.648 | 4.288 |
| `roen-64k` | 3.715 | 3.916 | 4.573 | 4.416 |
| `salamandra-2b-256k` | 3.439 | 3.359 | 4.187 | 4.212 |
| `neurograf-80k` | 3.897 | 3.925 | 2.934 | 3.686 |
| `gemma-2-256k` | 3.167 | 2.998 | 3.630 | 4.626 |
| `mistral-tekken-131k` | 3.071 | 2.877 | 3.447 | 4.563 |
| `llama-3.1-128k` | 2.856 | 2.562 | 3.197 | 4.698 |
| `qwen3-152k` | 2.733 | 2.554 | 3.118 | 4.585 |

## 3. Key Findings

1. **Romanian, same vocabulary size:** `roen-*` and `bpe-*-ro70` are tied on Romanian (within `0.15%` at `64k`, `96k` and `128k`). The `roen-code-math-*` variants are ahead by about `0.3%` at `96k` and `128k`.
2. **By domain:** `roen-*` leads on `wiki` and `books` at every size; `bpe-*-ro70` leads plain `roen-*` on `legal`, while `roen-code-math-*` leads `legal` at `96k` and `128k`.
3. **English:** `roen-*` uses `1.8%` to `2.9%` fewer tokens per word than `bpe-*-ro70` at the same size.
4. **`neurograf-80k`:** competitive on `wiki` and `books` but `2.72 tok/word` on `legal` (space-aligned tables), which places it below every `64k–128k` RO-native candidate overall.
5. **Small-sample correction:** the `0.3–0.7%` Romanian lead of `roen-*` over `bpe-*-ro70` in the G2 bake-off does not hold on this set; only the `roen-code-math-*` lead at `96k` and `128k` remains.
