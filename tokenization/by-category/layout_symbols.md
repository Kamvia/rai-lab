# Whitespace, symbols, emoji

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Anexa nr. 2            Tabelul 3

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `Anexa │ ·nr. │ · │ 2 │ ············ │ Tabelul │ · │ 3` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `Anexa │ ·nr. │ · │ 2 │ ············ │ Tabelul │ · │ 3` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 8 | ✓ | `Anexa │ ·nr. │ · │ 2 │ ············ │ Tabelul │ · │ 3` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✗ | `·Ane │ xa │ ·nr │ . │ ·2 │ ·Tabel │ ul │ ·3` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 9 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 9 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 9 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 9 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| [roen-128k](../tokenizers/roen-128k.md) | 9 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 9 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 9 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 10 | ✓ | `·Anexa │ ·nr │ . │ · │ 2 │ ············ │ Tabel │ ul │ · │ 3` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 10 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabel │ ul │ · │ 3` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 10 | ✓ | `A │ nexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| [roen-96k](../tokenizers/roen-96k.md) | 10 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tab │ elul │ · │ 3` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 10 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tab │ elul │ · │ 3` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 10 | ✓ | `·Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabel │ ul │ · │ 3` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 10 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabel │ ul │ · │ 3` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 10 | ✓ | `·Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabel │ ul │ · │ 3` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 10 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabel │ ul │ · │ 3` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·Anexa │ ·nr │ . │ · │ 2 │ ············ │ Tabel │ ul │ · │ 3` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✗ | `·Anex │ a │ ·nr │ . │ · │ 2 │ ·Tabel │ ul │ · │ 3` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 11 | ✓ | `A │ nexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tab │ elul │ · │ 3` |
| [roen-64k](../tokenizers/roen-64k.md) | 11 | ✓ | `Ane │ xa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tab │ elul │ · │ 3` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `A │ nex │ a │ ·nr │ .· │ 2 │ ············ │ T │ abel │ ul │ · │ 3` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 12 | ✓ | `A │ nex │ a │ ·nr │ . │ · │ 2 │ ············ │ Tabel │ ul │ · │ 3` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 13 | ✓ | `An │ ex │ a │ ·nr │ . │ · │ 2 │ ··········· │ ·T │ abel │ ul │ · │ 3` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 13 | ✓ | `A │ ne │ xa │ ·nr │ . │ · │ 2 │ ··········· │ ·T │ abel │ ul │ · │ 3` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 13 | ✓ | `An │ ex │ a │ ·nr │ . │ · │ 2 │ ··········· │ ·T │ abel │ ul │ · │ 3` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 13 | ✓ | `A │ nex │ a │ ·nr │ . │ · │ 2 │ ············ │ T │ abel │ ul │ · │ 3` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 19 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ · │ · │ · │ · │ · │ · │ · │ · │ · │ · │ · │ ·Tabelul │ · │ 3` |

## →Indentat↵→pe două rânduri

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `→In │ den │ tat │ ↵ │ →pe │ ·două │ ·rânduri` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✗ | `·In │ den │ tat │ ·pe │ ·două │ ·rând │ uri` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `→ │ In │ dent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `→ │ In │ dent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `→ │ In │ den │ tat │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `→ │ In │ den │ tat │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `→ │ In │ dent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `→ │ Ind │ ent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `→ │ In │ dent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `→ │ In │ den │ tat │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `→ │ In │ den │ tat │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `→ │ In │ den │ tat │ ↵ │ →pe │ ·două │ ·rânduri` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·două │ ·rânduri` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `→ │ In │ dent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `→ │ Ind │ ent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `→ │ In │ dent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 8 | ✓ | `→ │ In │ dent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 9 | ✓ | `→ │ In │ dent │ at │ ↵ │ → │ pe │ ·două │ ·rânduri` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 9 | ✓ | `→ │ In │ den │ tat │ ↵ │ → │ pe │ ·două │ ·rânduri` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 9 | ✓ | `→ │ In │ dent │ at │ ↵ │ → │ pe │ ·două │ ·rânduri` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `· │ ‹09› │ Ind │ entat │ ‹0A› │ ‹09› │ pe │ ·două │ ·rânduri` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·două │ ·rând │ uri` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 10 | ✓ | `· │ → │ In │ dent │ at │ ␤ │ → │ pe │ ·două │ ·rânduri` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 10 | ✓ | `· │ → │ In │ dent │ at │ ␤ │ → │ pe │ ·două │ ·rânduri` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 10 | ✓ | `· │ → │ In │ dent │ at │ ␤ │ → │ pe │ ·două │ ·rânduri` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 10 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·două │ ·r │ ând │ uri` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✗ | `· │ <unk> │ In │ den │ tat │ <unk> │ pe │ ·două │ ·rând │ uri` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·dou │ ă │ ·r │ ând │ uri` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·dou │ ă │ ·r │ ând │ uri` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 12 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·dou │ ă │ ·r │ â │ nd │ uri` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·dou │ ă │ ·r │ â │ nd │ uri` |

## Mulțumesc! 😊

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Mulțumesc │ ! │ ·😊` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Mulțumesc │ ! │ ·😊` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Mulțumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Mulțumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Mulțumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Mulțumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·Mulţumesc │ ! │ · │ 😊` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `· │ Mulţumesc │ ! │ · │ 😊` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F› │ ‹98› │ ‹8A›` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Mulțumesc │ ! │ ·‹F0›‹9F› │ ‹98› │ ‹8A›` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `· │ Mulţumesc │ ! │ · │ 😊` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Mul │ ț │ umesc │ ! │ ·😊` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·M │ ulțumesc │ ! │ · │ 😊` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Mulţum │ esc │ ! │ · │ ‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Mulţum │ esc │ ! │ · │ ‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Mulţum │ esc │ ! │ · │ ‹F0›‹9F›‹98› │ ‹8A›` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Mul │ ț │ um │ esc │ ! │ ·😊` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Mul │ ț │ umes │ c │ ! │ ·😊` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Mul │ ț │ um │ esc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Mul │ ț │ um │ esc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Mul │ ț │ um │ esc │ ! │ · │ 😊` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `M │ ul │ ț │ umes │ c │ ! │ ·‹F0›‹9F› │ ‹98› │ ‹8A›` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `·Mul │ ț │ umesc │ ! │ · │ ‹F0› │ ‹9F› │ ‹98› │ ‹8A›` |

## CO₂ și H₂O

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✗ | `·CO │ 2 │ ·și │ ·H │ 2 │ O` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `CO │ ‹E2›‹82› │ ‹82› │ ·şi │ ·H │ ‹E2›‹82› │ ‹82› │ O` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `CO │ ‹E2›‹82› │ ‹82› │ ·şi │ ·H │ ‹E2›‹82› │ ‹82› │ O` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `CO │ ‹E2›‹82› │ ‹82› │ ·şi │ ·H │ ‹E2›‹82› │ ‹82› │ O` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `CO │ ‹E2›‹82› │ ‹82› │ ·şi │ ·H │ ‹E2›‹82› │ ‹82› │ O` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `CO │ ‹E2›‹82› │ ‹82› │ ·și │ ·H │ ‹E2›‹82› │ ‹82› │ O` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `CO │ ‹E2›‹82› │ ‹82› │ ·și │ ·H │ ‹E2›‹82› │ ‹82› │ O` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `CO │ ‹E2›‹82› │ ‹82› │ ·şi │ ·H │ ‹E2›‹82› │ ‹82› │ O` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| [roen-64k](../tokenizers/roen-64k.md) | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·şi │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·şi │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |

## x² + y² = z²

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `x │ ² │ ·+·y │ ² │ ·= │ ·z │ ²` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✗ | `·x │ 2 │ ·+ │ ·y │ 2 │ ·= │ ·z │ 2` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·x │ ² │ ·+ │ · │ y │ ² │ ·= │ ·z │ ²` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·x │ ² │ ·+ │ · │ y │ ² │ ·= │ ·z │ ²` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·x │ ² │ ·+ │ · │ y │ ² │ ·= │ ·z │ ²` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 13 | ✓ | `x │ ‹C2› │ ‹B2› │ ·+ │ · │ y │ ‹C2› │ ‹B2› │ ·= │ · │ z │ ‹C2› │ ‹B2›` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 13 | ✓ | `x │ ‹C2› │ ‹B2› │ ·+ │ · │ y │ ‹C2› │ ‹B2› │ ·= │ · │ z │ ‹C2› │ ‹B2›` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 13 | ✓ | `x │ ‹C2› │ ‹B2› │ ·+ │ · │ y │ ‹C2› │ ‹B2› │ ·= │ · │ z │ ‹C2› │ ‹B2›` |

## „citat” – «ghilimele»

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·„ │ citat │ ” │ ·– │ ·« │ ghilimele │ »` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·„ │ citat │ ” │ ·– │ ·« │ ghilimele │ »` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·„ │ citat │ ” │ ·– │ ·« │ ghilimele │ »` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `„ │ citat │ ”·– │ ·« │ ghil │ imele │ »` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ ghi │ limele │ »` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ ghil │ imele │ »` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ g │ hilimele │ »` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `„ │ citat │ ”·– │ ·« │ gh │ ili │ mele │ »` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `„ │ citat │ ”·– │ ·« │ gh │ ili │ mele │ »` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ ghil │ imele │ »` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ g │ hilimele │ »` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 9 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ gh │ il │ imele │ »` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 9 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ gh │ ili │ mele │ »` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 9 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ gh │ il │ imele │ »` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 9 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ gh │ il │ imele │ »` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 9 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ gh │ ili │ mele │ »` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·„ │ citat │ ” │ ·– │ ·« │ ghi │ lim │ ele │ »` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 10 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ imele │ »` |
| [roen-64k](../tokenizers/roen-64k.md) | 10 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ imele │ »` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 10 | ✓ | `„ │ ci │ tat │ ” │ ·– │ ·« │ gh │ ili │ mele │ »` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 10 | ✓ | `„ │ ci │ tat │ ” │ ·– │ ·« │ gh │ ili │ mele │ »` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 10 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ imele │ »` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `„ │ c │ itat │ ”·– │ ·« │ gh │ il │ ime │ le │ »` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `„ │ cit │ at │ ”·– │ ·« │ gh │ il │ ime │ le │ »` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 10 | ✓ | `·„ │ cita │ t │ ” │ ·– │ ·« │ ghi │ lim │ ele │ »` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ ghi │ lime │ le │ »` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 11 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ gh │ i │ l │ i │ mele │ »` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ ime │ le │ »` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ ime │ le │ »` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ ime │ le │ »` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 11 | ✓ | `·„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ im │ ele │ »` |
