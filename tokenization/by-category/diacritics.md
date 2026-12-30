# Diacritics: comma-below, cedilla, none, capitals

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Știința și țara

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Știința │ ·și │ ·țara` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Știința │ ·și │ ·țara` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Şti │ inţa │ ·şi │ ·ţara` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·Ştii │ nţa │ ·şi │ ·ţara` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Ştiinţ │ a │ ·şi │ ·ţara` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Şti │ inţa │ ·şi │ ·ţara` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `· │ Ştiinţa │ ·şi │ ·ţara` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Ştiinţ │ a │ ·şi │ ·ţara` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Şti │ inţa │ ·şi │ ·ţara` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `· │ Ştiinţa │ ·şi │ ·ţara` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Ştiinţ │ a │ ·şi │ ·ţara` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·Ști │ ința │ ·și │ ·țara` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Ş │ ti │ inţa │ ·şi │ ·ţara` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Ș │ ti │ ința │ ·și │ ·țara` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Ș │ ti │ ința │ ·și │ ·țara` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Ș │ tiin │ ța │ ·și │ ·ț │ ara` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `· │ ‹C8› │ ‹98› │ tiin │ ța │ ·și │ ·țara` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `‹C8› │ ‹98› │ ti │ in │ ța │ ·și │ ·ț │ ara` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `Ș │ ti │ in │ ț │ a │ ·și │ · │ ț │ ara` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `‹C8› │ ‹98› │ ti │ in │ ța │ ·și │ · │ ț │ ara` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `‹C8› │ ‹98› │ ti │ in │ ț │ a │ ·și │ · │ ț │ ara` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `‹C8› │ ‹98› │ ti │ in │ ț │ a │ ·și │ · │ ț │ ara` |

## Ştiinţa şi ţara

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Știința │ ·și │ ·țara` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Știința │ ·și │ ·țara` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Şti │ inţa │ ·şi │ ·ţara` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·Ştii │ nţa │ ·şi │ ·ţara` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Ştiinţ │ a │ ·şi │ ·ţara` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Şti │ inţa │ ·şi │ ·ţara` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `· │ Ştiinţa │ ·şi │ ·ţara` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Ştiinţ │ a │ ·şi │ ·ţara` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Şti │ inţa │ ·şi │ ·ţara` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `· │ Ştiinţa │ ·şi │ ·ţara` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Ştiinţ │ a │ ·şi │ ·ţara` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·Ştiin │ ţa │ ·şi │ ·ţara` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Ş │ ti │ inţa │ ·şi │ ·ţara` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Ș │ ti │ ința │ ·și │ ·țara` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Şti │ i │ nţa │ ·şi │ ·ţara` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Şti │ inţa │ ·şi │ ·ţar │ a` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Ş │ tiin │ ţa │ ·şi │ ·ţ │ ara` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `Ş │ ti │ in │ ţ │ a │ ·şi │ ·‹C5› │ ‹A3› │ ara` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `Ş │ ti │ in │ ţ │ a │ ·şi │ ·‹C5› │ ‹A3› │ ara` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `Ş │ ti │ in │ ţ │ a │ ·ş │ i │ ·‹C5› │ ‹A3› │ ara` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `Ş │ ti │ in │ ‹C5› │ ‹A3› │ a │ ·ş │ i │ ·‹C5› │ ‹A3› │ ara` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `‹C5› │ ‹9E› │ ti │ in │ ţ │ a │ ·ş │ i │ ·‹C5› │ ‹A3› │ ara` |

## Stiinta si tara

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Stiinta │ ·si │ ·tara` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `· │ Stiinta │ ·si │ ·tara` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Stiint │ a │ ·si │ ·tara` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `· │ Stiinta │ ·si │ ·tara` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Stiint │ a │ ·si │ ·tara` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `· │ Stiinta │ ·si │ ·tara` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Stiint │ a │ ·si │ ·tara` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·Sti │ inta │ ·si │ ·tara` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·Sti │ inta │ ·si │ ·tara` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·Sti │ inta │ ·si │ ·tara` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `St │ i │ inta │ ·si │ ·tara` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `St │ i │ inta │ ·si │ ·tara` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `St │ i │ inta │ ·si │ ·t │ ara` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `St │ i │ inta │ ·si │ ·t │ ara` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `St │ i │ inta │ ·si │ ·t │ ara` |

## ȘTIINȚA ȘI ȚARA

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `ŞTIINŢ │ A │ ·ŞI │ ·Ţ │ ARA` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `ŞTIINŢ │ A │ ·ŞI │ ·Ţ │ ARA` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `ŞTI │ INŢA │ ·ŞI │ ·Ţ │ ARA` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `ŞTIINŢ │ A │ ·ŞI │ ·Ţ │ ARA` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `ŞTII │ NŢA │ ·ŞI │ ·Ţ │ ARA` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `ȘTI │ IN │ ȚA │ ·ȘI │ ·Ț │ ARA` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `· │ ŞTIINŢ │ A │ ·ŞI │ ·Ţ │ ARA` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `ȘTI │ IN │ ȚA │ ·ȘI │ ·Ț │ ARA` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `ȘTI │ IN │ ȚA │ ·ȘI │ ·Ț │ ARA` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `ŞTI │ IN │ ŢA │ ·ŞI │ ·Ţ │ ARA` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `· │ ŞTIINŢ │ A │ ·ŞI │ ·Ţ │ ARA` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `ŞT │ II │ NŢA │ ·ŞI │ ·Ţ │ ARA` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `ȘT │ II │ NȚA │ ·ȘI │ ·Ț │ ARA` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `ȘT │ II │ NȚA │ ·ȘI │ ·Ț │ ARA` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `ȘTI │ IN │ ȚA │ ·ȘI │ ·Ț │ ARA` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Ş │ TIIN │ ŢA │ ·ŞI │ ·Ţ │ ARA` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `· │ ŞTIINŢ │ A │ ·ŞI │ ·Ţ │ ARA` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `Ş │ TII │ N │ ŢA │ ·ŞI │ ·Ţ │ ARA` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `Ş │ TII │ N │ ŢA │ ·ŞI │ ·Ţ │ ARA` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `Ş │ T │ II │ N │ ŢA │ ·ŞI │ ·Ţ │ ARA` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 9 | ✓ | `Ş │ T │ II │ NŢ │ A │ ·ŞI │ ·Ţ │ A │ RA` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 9 | ✓ | `Ș │ T │ II │ NȚ │ A │ ·ȘI │ ·Ț │ A │ RA` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 10 | ✓ | `·Ș │ TI │ IN │ Ț │ A │ ·Ș │ I │ · │ Ț │ ARA` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `Ș │ TI │ IN │ Ț │ A │ ·Ș │ I │ · │ Ț │ ARA` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✓ | `·Ș │ TI │ IN │ Ț │ A │ ·Ș │ I │ · │ Ț │ ARA` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `Ș │ TI │ IN │ Ț │ A │ · │ Ș │ I │ · │ Ț │ ARA` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 12 | ✓ | `‹C8› │ ‹98› │ TI │ IN │ ‹C8› │ ‹9A› │ A │ ·Ș │ I │ ·‹C8› │ ‹9A› │ ARA` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 13 | ✓ | `‹C8› │ ‹98› │ T │ II │ N │ ‹C8› │ ‹9A› │ A │ ·Ș │ I │ ·Ț │ AR │ A` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 14 | ✓ | `‹C8› │ ‹98› │ TI │ IN │ ‹C8› │ ‹9A› │ A· │ ‹C8› │ ‹98› │ I │ · │ ‹C8› │ ‹9A› │ ARA` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 15 | ✓ | `‹C8› │ ‹98› │ TI │ IN │ ‹C8› │ ‹9A› │ A │ · │ ‹C8› │ ‹98› │ I │ · │ ‹C8› │ ‹9A› │ ARA` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 16 | ✓ | `· │ ‹C8› │ ‹98› │ T │ IIN │ ‹C8› │ ‹9A› │ A │ · │ ‹C8› │ ‹98› │ I │ · │ ‹C8› │ ‹9A› │ ARA` |

## fată față

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·fată │ ·faţă` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `fată │ ·față` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·fată │ ·faţă` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·fată │ ·faţă` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `fată │ ·faţă` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·fată │ ·față` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·fată │ ·față` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `f │ ată │ ·față` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `f │ ată │ ·faţă` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `f │ ată │ ·faţă` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `f │ ată │ ·față` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `f │ ată │ ·față` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `f │ ată │ ·faţă` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `f │ ată │ ·faţă` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `f │ ată │ ·faţă` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `f │ ată │ ·față` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `f │ ată │ ·față` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `f │ ată │ ·față` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `f │ ată │ ·faţă` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `f │ ată │ ·faţă` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `f │ ată │ ·faţă` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `f │ ată │ ·față` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·fa │ tă │ ·față` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `fat │ ă │ ·față` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `fat │ ă │ ·faţ │ ă` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `fat │ ă │ ·faţ │ ă` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `fat │ ă │ ·faţ │ ă` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `fat │ ă │ ·fa │ ț │ ă` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `fat │ ă │ ·fa │ ț │ ă` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `fat │ ă │ ·fa │ ț │ ă` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `fat │ ă │ ·fa │ ț │ ă` |

## pește peste

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `pește │ ·peste` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `peşte │ ·peste` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·peşte │ ·peste` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `peşte │ ·peste` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `pește │ ·peste` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `pește │ ·peste` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `pește │ ·peste` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `peşte │ ·peste` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `peşte │ ·peste` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·peşte │ ·peste` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `peşte │ ·peste` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `pește │ ·peste` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `pește │ ·peste` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `pește │ ·peste` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `peşte │ ·peste` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `peşte │ ·peste` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·peşte │ ·peste` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `peşte │ ·peste` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `peşte │ ·peste` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `p │ eşte │ ·peste` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `p │ eşte │ ·peste` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `p │ eşte │ ·peste` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `pe │ ște │ ·peste` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·pe │ ște │ ·peste` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·pe │ ște │ ·peste` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `pe │ ște │ ·peste` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·p │ ește │ ·peste` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `pe │ ș │ te │ ·p │ este` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `pe │ ș │ te │ ·p │ este` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `pe │ ș │ te │ ·pest │ e` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `pe │ ș │ te │ ·pest │ e` |

## mână mana

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `mână │ ·mana` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·mână │ ·mana` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `mână │ ·mana` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `mână │ ·mana` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `mână │ ·mana` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `mână │ ·mana` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·mână │ ·mana` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `mână │ ·mana` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `mână │ ·mana` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `mână │ ·mana` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `mână │ ·mana` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·mână │ ·mana` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `mână │ ·mana` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `mână │ ·mana` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·mână │ ·mana` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·mână │ ·mana` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·mână │ ·mana` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `m │ ână │ ·mana` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `m │ ână │ ·mana` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `m │ ână │ ·mana` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `m │ ână │ ·mana` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `m │ ână │ ·mana` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `m │ ână │ ·mana` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `m │ ână │ ·mana` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `m │ ân │ ă │ ·mana` |

## rău rau

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `rău │ ·rau` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·rău │ ·rau` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `rău │ ·rau` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `rău │ ·rau` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `rău │ ·rau` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `rău │ ·rau` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·rău │ ·rau` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `rău │ ·rau` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `rău │ ·rau` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `rău │ ·rau` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `rău │ ·rau` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·rău │ ·rau` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `rău │ ·rau` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `rău │ ·rau` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `rău │ ·rau` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·rău │ ·rau` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·rău │ ·rau` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·rău │ ·rau` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `ră │ u │ ·rau` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `ră │ u │ ·rau` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `ră │ u │ ·rau` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `ră │ u │ ·rau` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `ră │ u │ ·rau` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `ră │ u │ ·rau` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `ră │ u │ ·rau` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `ră │ u │ ·rau` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `r │ ă │ u │ ·rau` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `r │ ă │ u │ ·rau` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `r │ ău │ ·ra │ u` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `r │ ă │ u │ ·r │ au` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `r │ ă │ u │ ·ra │ u` |

## Țepeș

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `Ț │ epe │ ș` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·Ţ │ ep │ eş` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Ț │ e │ peș` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `Ț │ epe │ ș` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·Ţe │ pe │ ş` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Ț │ e │ peș` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Ț │ e │ peș` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Ț │ epe │ ș` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·Ţe │ pe │ ş` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Ț │ e │ pe │ ș` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `Ț │ e │ pe │ ș` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `· │ Ț │ epe │ ș` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `Ț │ e │ pe │ ș` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `· │ Ț │ epe │ ș` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `‹C8› │ ‹9A› │ e │ pe │ ș` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `‹C8› │ ‹9A› │ e │ pe │ ș` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `‹C8› │ ‹9A› │ e │ pe │ ș` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `‹C8› │ ‹9A› │ e │ pe │ ș` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `· │ ‹C8› │ ‹9A› │ e │ pe │ ș` |

## Ţepeş

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `Ț │ epe │ ș` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·Ţ │ ep │ eş` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Ț │ e │ peș` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `Ț │ epe │ ș` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·Ţe │ pe │ ş` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Ț │ e │ peș` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Ț │ e │ peș` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Ț │ epe │ ș` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·Ţe │ pe │ ş` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Ţ │ e │ peş` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·Ţ │ epe │ ş` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Ț │ e │ pe │ ș` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `· │ Ţ │ epe │ ş` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `‹C5› │ ‹A2› │ e │ pe │ ş` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `‹C5› │ ‹A2› │ e │ pe │ ş` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `‹C5› │ ‹A2› │ e │ pe │ ş` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `‹C5› │ ‹A2› │ e │ pe │ ş` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `· │ ‹C5› │ ‹A2› │ e │ pe │ ş` |
