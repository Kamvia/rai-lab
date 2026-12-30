# Clitics: two pronouns (mi-l, ți-o, mi l-a)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Mi-l dai și mie?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦mi-l⟧ │ ·dai │ ·și │ ·mie │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `⟦^⟧ │ ⟦mi-l⟧ │ ·dai │ ·și │ ·mie │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Mi │ - │ l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Mi │ - │ l │ ·dai │ ·şi │ ·mie │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Mi │ - │ l │ ·dai │ ·şi │ ·mie │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Mi │ - │ l │ ·dai │ ·și │ ·mie │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Mi │ - │ l │ ·dai │ ·și │ ·mie │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Mi │ - │ l │ ·dai │ ·și │ ·mie │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Mi │ - │ l │ ·dai │ ·și │ ·mie │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Mi │ -l │ ·d │ ai │ ·și │ ·m │ ie │ ?` |

## Ți-o dau mâine.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Ți │ -o │ ·dau │ ·mâine │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦ți-o⟧ │ ·dau │ ·mâine │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Ți │ -o │ ·dau │ ·mâine │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Ți │ -o │ ·dau │ ·mâine │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Ți │ -o │ ·dau │ ·mâine │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Ți │ -o │ ·dau │ ·mâine │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦ți-o⟧ │ ·dau │ ·mâine │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Ţi │ - │ o │ ·dau │ ·mâine │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Ţi │ -o │ ·dau │ ·mâin │ e │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Ţi │ - │ o │ ·dau │ ·mâine │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Ţi │ -o │ ·dau │ ·mâin │ e │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Ţi │ - │ o │ ·dau │ ·mâine │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Ţi │ -o │ ·dau │ ·mâin │ e │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Ț │ i │ -o │ ·dau │ ·mâ │ ine │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `‹C8› │ ‹9A› │ i │ -o │ ·dau │ ·mâ │ ine │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `‹C8› │ ‹9A› │ i- │ o │ ·dau │ ·mâ │ ine │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Ț │ i │ - │ o │ ·dau │ ·mâ │ ine │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -o │ ·dau │ ·m │ â │ ine │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `· │ Ț │ i │ - │ o │ ·dau │ ·mâ │ ine │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ o │ ·dau │ ·mâine │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `· │ Ț │ i │ - │ o │ ·dau │ ·mâin │ e │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `‹C8› │ ‹9A› │ i │ -o │ ·d │ au │ ·m │ â │ ine │ .` |

## I-l trimit azi.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦i-l⟧ │ ·trimit │ ·azi │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦i-l⟧ │ ·trimit │ ·azi │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·I │ - │ l │ ·trimit │ ·azi │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·I │ - │ l │ ·trimit │ ·azi │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·I │ - │ l │ ·trimit │ ·azi │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `I │ -l │ ·tr │ imit │ ·azi │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `I │ -l │ ·tr │ imit │ ·azi │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·I │ - │ l │ ·trimit │ ·azi │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·I │ - │ l │ ·trimit │ ·azi │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·I │ - │ l │ ·trimit │ ·azi │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `I │ -l │ ·tr │ imit │ ·az │ i │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `I │ -l │ ·tr │ imit │ ·a │ zi │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `I │ -l │ ·trim │ it │ ·a │ zi │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `I │ - │ l │ ·tri │ mit │ ·azi │ .` |

## Ni-l prezintă directorul.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦ni-l⟧ │ ·prezintă │ ·directorul │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦ni-l⟧ │ ·prezintă │ ·directorul │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Ni │ - │ l │ ·prezintă │ ·directorul │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `N │ i │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Ni │ - │ l │ ·prezintă │ ·directorul │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `N │ i │ -l │ ·prezintă │ ·directorul │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Ni │ - │ l │ ·prezintă │ ·directorul │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `N │ i │ -l │ ·prezintă │ ·directorul │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Ni │ - │ l │ ·prezintă │ ·directorul │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Ni │ - │ l │ ·prezintă │ ·directorul │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Ni │ -l │ ·prez │ intă │ ·director │ ul │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Ni │ - │ l │ ·prezintă │ ·director │ ul │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Ni │ -l │ ·prez │ int │ ă │ ·director │ ul │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Ni │ -l │ ·prez │ int │ ă │ ·director │ ul │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Ni │ -l │ ·prez │ int │ ă │ ·director │ ul │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Ni │ - │ l │ ·prez │ intă │ ·director │ ul │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Ni │ -l │ ·pre │ z │ int │ ă │ ·director │ ul │ .` |

## Vi-l recomand.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦vi-l⟧ │ ·recomand │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦vi-l⟧ │ ·recomand │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Vi │ - │ l │ ·recomand │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Vi │ - │ l │ ·recomand │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Vi │ - │ l │ ·recomand │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Vi │ -l │ ·recom │ and │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Vi │ -l │ ·recom │ and │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Vi │ -l │ ·recom │ and │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Vi │ -l │ ·recom │ and │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Vi │ -l │ ·recom │ and │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Vi │ - │ l │ ·recomand │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Vi │ - │ l │ ·recomand │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Vi │ - │ l │ ·recomand │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Vi │ - │ l │ ·recomand │ .` |

## Li-l arăt eu.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Li │ -l │ ·arăt │ ·eu.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Li │ -l │ ·arăt │ ·eu.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦li-l⟧ │ ·arăt │ ·eu.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦li-l⟧ │ ·arăt │ ·eu │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Li │ - │ l │ ·arăt │ ·eu │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `L │ i │ -l │ ·arăt │ ·eu │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Li │ - │ l │ ·arăt │ ·eu │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `L │ i │ -l │ ·arăt │ ·eu │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Li │ - │ l │ ·arăt │ ·eu │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `L │ i │ -l │ ·arăt │ ·eu │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Li │ -l │ ·ar │ ăt │ ·eu │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Li │ -l │ ·ar │ ăt │ ·eu │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Li │ - │ l │ ·arăt │ ·eu │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Li │ - │ l │ ·arăt │ ·eu │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Li │ -l │ ·ar │ ă │ t │ ·eu │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Li │ -l │ ·ar │ ă │ t │ ·eu │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Li │ -l │ ·ar │ ă │ t │ ·eu │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Li │ - │ l │ ·ar │ ăt │ ·eu │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Li │ - │ l │ · │ ară │ t │ ·eu │ .` |

## Mi-i aduce fratele.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦mi-i⟧ │ ·aduce │ ·fratele │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦mi-i⟧ │ ·aduce │ ·fratele │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Mi │ - │ i │ ·aduce │ ·fratele │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Mi │ - │ i │ ·aduce │ ·fratele │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Mi │ - │ i │ ·aduce │ ·fratele │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Mi │ - │ i │ ·aduce │ ·fratele │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Mi │ - │ i │ ·aduce │ ·fratele │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Mi │ - │ i │ ·aduce │ ·frate │ le │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Mi │ - │ i │ ·aduce │ ·fratel │ e │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Mi │ - │ i │ ·aduce │ ·fratel │ e │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Mi │ -i │ ·a │ duce │ ·fr │ atele │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Mi │ - │ i │ ·aduce │ ·fra │ tele │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Mi │ -i │ ·ad │ uce │ ·fr │ ate │ le │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Mi │ -i │ ·ad │ uce │ ·fr │ ate │ le │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Mi │ -i │ ·ad │ uce │ ·fr │ ate │ le │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Mi │ - │ i │ ·adu │ ce │ ·fr │ atele │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `Mi │ - │ i │ ·ad │ uce │ ·fr │ ate │ le │ .` |

## Ți-le dau înapoi.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Ți │ -le │ ·dau │ ·înapoi │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦ți-le⟧ │ ·dau │ ·înapoi │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Ți │ -le │ ·dau │ ·înapoi │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Ți │ -le │ ·dau │ ·înapoi │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Ți │ -le │ ·dau │ ·înapoi │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Ți │ -le │ ·dau │ ·înapoi │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦ți-le⟧ │ ·dau │ ·înapoi │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Ţi │ - │ le │ ·dau │ ·înapoi │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Ţi │ - │ le │ ·dau │ ·înapoi │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Ţi │ - │ le │ ·dau │ ·înapoi │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Ţi │ - │ le │ ·dau │ ·înapoi │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Ţi │ - │ le │ ·dau │ ·înapoi │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Ţi │ - │ le │ ·dau │ ·înapoi │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Ț │ i │ -le │ ·dau │ ·î │ nap │ oi │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `· │ Ț │ i │ - │ le │ ·dau │ ·înapoi │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Ț │ i │ - │ le │ ·dau │ ·îna │ poi │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `· │ Ț │ i │ - │ le │ ·dau │ ·înapoi │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -le │ ·dau │ ·î │ nap │ oi │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -le │ ·dau │ ·în │ ap │ oi │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i- │ le │ ·dau │ ·î │ nap │ oi │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ le │ ·dau │ ·înapoi │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `‹C8› │ ‹9A› │ i │ -le │ ·d │ au │ ·î │ nap │ oi │ .` |

## Mi l-a dat ieri.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Mi │ ⟦l-a⟧ │ ·dat │ ·ieri │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Mi │ ·l-a │ ·dat │ ·ieri │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Mi │ ·l-a │ ·dat │ ·ieri │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Mi │ ⟦l-a⟧ │ ·dat │ ·ieri │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Mi │ · │ l │ -a │ ·dat │ ·ieri │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Mi │ · │ l │ -a │ ·dat │ ·ieri │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Mi │ · │ l │ -a │ ·dat │ ·ieri │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·i │ eri │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·i │ eri │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·i │ eri │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Mi │ ·l │ -a │ ·dat │ · │ ieri │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·i │ eri │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |

## Ți l-am trimis.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Ţi │ ·l-am │ ·trimis │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Ți │ ·l-am │ ·trimis │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Ți │ ·l │ -am │ ·trimis │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Ţi │ ·l │ -am │ ·trimis │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Ţi │ ·l │ -am │ ·trimis │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Ț │ i │ ⟦l-am⟧ │ ·trimis │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Ți │ ·l │ -am │ ·trimis │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Ți │ ·l │ -am │ ·trimis │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Ţi │ ·l │ -am │ ·trimis │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Ţi │ ·l │ -am │ ·trimis │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Ţi │ ·l │ -am │ ·trimis │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Ți │ ·l │ -am │ ·trimis │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Ţi │ ·l │ -am │ ·trimis │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Ţi │ ·l │ -am │ ·trimis │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Ţi │ ·l │ -am │ ·trimis │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Ț │ i │ ⟦l-am⟧ │ ·trimis │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Ţi │ ·l │ - │ am │ ·trimis │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Ţi │ · │ l │ -am │ ·trimis │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Ţi │ ·l │ - │ am │ ·trimis │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Ţi │ · │ l │ -am │ ·trimis │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Ţi │ ·l │ - │ am │ ·trimis │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Ţi │ · │ l │ -am │ ·trimis │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Ț │ i │ ·l │ -am │ ·trim │ is │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `‹C8› │ ‹9A› │ i │ ·l │ -am │ ·trim │ is │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `‹C8› │ ‹9A› │ i │ ·l │ -am │ ·trim │ is │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `‹C8› │ ‹9A› │ i │ ·l │ -am │ ·trim │ is │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `· │ Ț │ i │ ·l │ - │ am │ ·trimis │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Ț │ i │ ·l │ - │ am │ ·tri │ mis │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `· │ Ț │ i │ ·l │ - │ am │ ·trimis │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ ·l │ - │ am │ ·trim │ is │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ ·l │ - │ am │ ·trimis │ .` |

## Nu ți le-am dat.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Nu │ ·ți │ ⟦le-am⟧ │ ·dat │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Nu │ ·ţi │ ·le-am │ ·dat │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Nu │ ·ți │ ·le-am │ ·dat │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Nu │ ·ți │ ⟦le-am⟧ │ ·dat │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Nu │ ·ți │ ·le │ -am │ ·dat │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Nu │ ·ți │ ·le │ -am │ ·dat │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Nu │ ·ți │ ·le │ -am │ ·dat │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Nu │ ·ți │ ·le │ -am │ ·dat │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Nu │ · │ ţi │ ·le │ -am │ ·dat │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Nu │ · │ ţi │ ·le │ -am │ ·dat │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Nu │ · │ ți │ ·le │ -am │ ·dat │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Nu │ · │ ți │ ·le │ -am │ ·dat │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Nu │ · │ ți │ ·le │ -am │ ·dat │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Nu │ · │ ți │ ·le │ -am │ ·dat │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Nu │ ·ți │ ·le │ - │ am │ ·dat │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Nu │ · │ ţi │ ·le │ - │ am │ ·dat │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `Nu │ · │ ţi │ · │ le │ -am │ ·dat │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Nu │ · │ ţi │ ·le │ - │ am │ ·dat │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Nu │ · │ ţi │ ·le │ - │ am │ ·dat │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Nu │ · │ ți │ ·le │ - │ am │ ·dat │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Nu │ · │ ți │ ·le │ - │ am │ ·dat │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Nu │ · │ ți │ ·le │ - │ am │ ·dat │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Nu │ · │ ți │ ·le │ - │ am │ ·dat │ .` |

## Și l-a asumat.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Și │ ⟦l-a⟧ │ ·asumat │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Şi │ ·l-a │ ·asumat │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Și │ ·l-a │ ·asumat │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Și │ ⟦l-a⟧ │ ·asumat │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Și │ ·l │ -a │ ·asumat │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Şi │ ·l │ -a │ ·asumat │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Şi │ ·l │ -a │ ·asumat │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Și │ ·l │ -a │ ·asumat │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Și │ ·l │ -a │ ·asumat │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Şi │ ·l │ -a │ ·asumat │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Şi │ ·l │ -a │ ·asumat │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Şi │ ·l │ -a │ ·asumat │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Și │ ·l │ -a │ ·asumat │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Şi │ ·l │ -a │ ·asumat │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Şi │ ·l │ -a │ ·asumat │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Şi │ ·l │ -a │ ·asumat │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Şi │ ·l │ - │ a │ ·asumat │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Şi │ · │ l │ -a │ ·asumat │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Şi │ ·l │ - │ a │ ·asumat │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Şi │ · │ l │ -a │ ·asumat │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Şi │ ·l │ - │ a │ ·asumat │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Şi │ · │ l │ -a │ ·asumat │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Ș │ i │ ·l │ -a │ ·as │ umat │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Și │ ·l │ - │ a │ ·asuma │ t │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Și │ ·l │ - │ a │ ·as │ umat │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Și │ ·l │ - │ a │ ·asuma │ t │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `‹C8› │ ‹98› │ i │ ·l │ -a │ ·as │ umat │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `‹C8› │ ‹98› │ i │ ·l │ -a │ ·as │ umat │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `‹C8› │ ‹98› │ i │ ·l │ -a │ ·as │ umat │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `‹C8› │ ‹98› │ i │ ·l │ -a │ ·as │ umat │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `· │ ‹C8› │ ‹98› │ i │ ·l │ - │ a │ ·as │ umat │ .` |

## Să mi-l dai.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Să │ ⟦mi-l⟧ │ ·dai │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Să │ ·mi-l │ ·dai │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Să │ ⟦mi-l⟧ │ ·dai │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Să │ ·mi │ - │ l │ ·dai │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Să │ ·mi │ - │ l │ ·dai │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Să │ ·mi │ - │ l │ ·dai │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `S │ ă │ ·mi │ -l │ ·dai │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `S │ ă │ ·mi │ -l │ ·dai │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `S │ ă │ ·mi │ -l │ ·dai │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `S │ ă │ ·mi │ -l │ ·dai │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Să │ ·mi │ - │ l │ ·dai │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Să │ ·mi │ - │ l │ ·dai │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Să │ ·mi │ - │ l │ ·dai │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Să │ ·mi │ - │ l │ ·dai │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `S │ ă │ ·mi │ -l │ ·d │ ai │ .` |

## Nu mi-o mai cere.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Nu │ ⟦mi-o⟧ │ ·mai │ ·cere │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Nu │ ·mi-o │ ·mai │ ·cere │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Nu │ ·mi-o │ ·mai │ ·cere │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Nu │ ⟦mi-o⟧ │ ·mai │ ·cere │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |
