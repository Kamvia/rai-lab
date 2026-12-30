# Legal and administrative

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Art. 5 alin. (2) lit. b)

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `Art. │ · │ 5 │ ·alin.·( │ 2 │ )·lit. │ ·b)` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `Art. │ · │ 5 │ ·alin.·( │ 2 │ )·lit. │ ·b)` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 8 | ✓ | `Art. │ · │ 5 │ ·alin.·( │ 2 │ ) │ ·lit. │ ·b)` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 10 | ✓ | `·Art │ . │ ·5 │ ·alin │ . │ ·(2) │ ·lit │ . │ ·b │ )` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `Art │ .· │ 5 │ ·al │ in │ .·( │ 2 │ ) │ ·lit │ . │ ·b)` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 12 | ✓ | `Art │ . │ · │ 5 │ ·al │ in │ .·( │ 2 │ ) │ ·lit │ . │ ·b)` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-64k](../tokenizers/roen-64k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 13 | ✓ | `·Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-96k](../tokenizers/roen-96k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 13 | ✓ | `·Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-128k](../tokenizers/roen-128k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 13 | ✓ | `·Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 13 | ✓ | `·Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 13 | ✓ | `·Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 14 | ✓ | `Art │ . │ · │ 5 │ ·al │ in │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 14 | ✓ | `Art │ . │ · │ 5 │ ·al │ in │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 14 | ✓ | `Art │ . │ · │ 5 │ ·al │ in │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |

## OUG nr. 155/2024

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `OUG │ ·nr │ .· │ 155 │ / │ 2 │ 024` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·O │ UG │ ·nr │ . │ ·155 │ /20 │ 24` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 9 | ✓ | `OUG │ ·nr │ . │ · │ 15 │ 5 │ / │ 20 │ 24` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `O │ UG │ ·nr │ . │ · │ 155 │ / │ 202 │ 4` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `O │ UG │ ·nr │ . │ · │ 155 │ / │ 202 │ 4` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 11 | ✓ | `OUG │ ·nr. │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 12 | ✓ | `·OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 12 | ✓ | `·OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 12 | ✓ | `O │ UG │ ·nr. │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 12 | ✓ | `O │ UG │ ·nr. │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-128k](../tokenizers/roen-128k.md) | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 12 | ✓ | `·OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-64k](../tokenizers/roen-64k.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-96k](../tokenizers/roen-96k.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 13 | ✓ | `·O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 13 | ✓ | `·O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |

## Monitorul Oficial al României, Partea I

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Mon │ itorul │ ·Oficial │ ·al·României │ ,·Partea │ ·I` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Mon │ itorul │ ·Oficial │ ·al·României │ ,·Partea │ ·I` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Monitorul │ ·Oficial │ ·al·României │ , │ ·Partea │ ·I` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 9 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·Românie │ i │ , │ ·Parte │ a │ ·I` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 9 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·Românie │ i │ , │ ·Parte │ a │ ·I` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·României │ ,·Part │ ea │ ·I` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·Monitor │ ul │ ·Oficial │ ·al │ ·României │ , │ ·Parte │ a │ ·I` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·României │ , │ ·Par │ tea │ ·I` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 10 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·Românie │ i │ , │ ·Parte │ a │ ·I` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 10 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·Român │ iei │ , │ ·Parte │ a │ ·I` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i, │ ·Part │ ea │ ·I` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 13 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i │ , │ ·Part │ ea │ ·I` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 13 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i │ , │ ·Part │ ea │ ·I` |

## în termen de 30 de zile lucrătoare

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile │ ·lucrătoare` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile │ ·lucrătoare` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile │ ·lucrătoare` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 30 │ ·de │ ·zile │ ·lucrătoare` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-64k](../tokenizers/roen-64k.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-96k](../tokenizers/roen-96k.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-128k](../tokenizers/roen-128k.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·în │ ·termen │ ·de │ ·30 │ ·de │ ·zile │ ·lu │ cr │ ătoare` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 10 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrăto │ are` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 10 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrăto │ are` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 10 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrăto │ are` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucr │ ătoare` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrăto │ are` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·luc │ ră │ toare` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 12 | ✓ | `în │ ·term │ en │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucr │ ă │ toare` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 13 | ✓ | `în │ ·term │ en │ ·de· │ 30 │ ·de │ ·z │ ile │ ·luc │ r │ ă │ to │ are` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 14 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 30 │ ·de │ ·z │ ile │ ·lucr │ ă │ to │ are` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 15 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 3 │ 0 │ ·de │ ·z │ ile │ ·lucr │ ă │ to │ are` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 15 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 30 │ ·de │ ·z │ ile │ ·luc │ r │ ă │ to │ are` |

## Codul de procedură civilă

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `Codul │ ·de·procedură·civilă` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `Codul │ ·de·procedură·civilă` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·Codul │ ·de │ ·procedură │ ·civilă` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Codul │ ·de │ ·procedură │ ·civil │ ă` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Codul │ ·de │ ·procedur │ ă │ ·civil │ ă` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Codul │ ·de │ ·procedur │ ă │ ·civil │ ă` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Codul │ ·de │ ·procedur │ ă │ ·civil │ ă` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Codul │ ·de │ ·procedur │ ă │ ·civil │ ă` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Cod │ ul │ ·de │ ·proced │ ură │ ·civil │ ă` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Cod │ ul │ ·de │ ·proced │ ură │ ·civil │ ă` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Cod │ ul │ ·de │ ·proced │ ur │ ă │ ·civil │ ă` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Cod │ ul │ ·de │ ·proced │ ur │ ă │ ·civil │ ă` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Cod │ ul │ ·de │ ·proced │ ur │ ă │ ·civil │ ă` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Cod │ ul │ ·de │ ·proced │ ur │ ă │ ·civil │ ă` |

## hotărârea definitivă și irevocabilă

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·hotărârea │ ·definitivă │ ·şi │ ·irevocabil │ ă` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·hotărârea │ ·definitivă │ ·şi │ ·irevocabil │ ă` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·hotărârea │ ·definitivă │ ·şi │ ·irevocabil │ ă` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `ho │ tărâ │ rea │ ·definitivă │ ·și │ ·irevocabilă` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevocabilă` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevocabilă` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevocabilă` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevoc │ abilă` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoc │ abilă` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoca │ bilă` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevoca │ bilă` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevoc │ abilă` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoc │ abilă` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoc │ abilă` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoca │ bilă` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevoca │ bilă` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevoca │ bilă` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoca │ bilă` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoc │ abilă` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·hotărârea │ ·definitiv │ ă │ ·și │ ·i │ rev │ oc │ abilă` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 9 | ✓ | `hot │ ă │ r │ â │ rea │ ·definitivă │ ·şi │ ·irevocabil │ ă` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 9 | ✓ | `hot │ ă │ r │ â │ rea │ ·definitivă │ ·şi │ ·irevocabil │ ă` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 9 | ✓ | `hot │ ă │ r │ â │ rea │ ·definitivă │ ·şi │ ·irevocabil │ ă` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·hotărâre │ a │ ·definitiv │ ă │ ·și │ ·i │ re │ voc │ abilă` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·hotărâre │ a │ ·definitiv │ ă │ ·și │ · │ ire │ voc │ abilă` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `hot │ ăr │ â │ rea │ ·definit │ ivă │ ·și │ ·ire │ voc │ abil │ ă` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `hot │ ăr │ â │ rea │ ·definiti │ vă │ ·și │ ·ire │ voca │ bil │ ă` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 12 | ✓ | `hot │ ăr │ â │ rea │ ·definit │ iv │ ă │ ·și │ ·ire │ voc │ abil │ ă` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 13 | ✓ | `hot │ ăr │ â │ rea │ ·definit │ iv │ ă │ ·și │ ·ire │ v │ oc │ abil │ ă` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 13 | ✓ | `hot │ ăr │ â │ rea │ ·definit │ iv │ ă │ ·și │ ·ire │ v │ oc │ abil │ ă` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 13 | ✓ | `hot │ ă │ r │ â │ rea │ ·definit │ iv │ ă │ ·și │ ·ire │ voc │ abil │ ă` |
