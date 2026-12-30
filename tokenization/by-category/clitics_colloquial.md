# Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## C-am zis eu.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `C │ -am │ ·zis │ ·eu.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `C │ -am │ ·zis │ ·eu.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦c-am⟧ │ ·zis │ ·eu.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦c-am⟧ │ ·zis │ ·eu │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·C │ - │ am │ ·zis │ ·eu │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·C │ - │ am │ ·zis │ ·eu │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·C │ - │ am │ ·zis │ ·eu │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `C │ -am │ ·z │ is │ ·eu │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `C │ -am │ ·z │ is │ ·eu │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `C │ -am │ ·z │ is │ ·eu │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `C │ -am │ ·z │ is │ ·eu │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·C │ - │ am │ ·zis │ ·eu │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·C │ - │ am │ ·zis │ ·eu │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `C │ - │ am │ ·zis │ ·eu │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·C │ - │ am │ ·zis │ ·eu │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `C │ - │ am │ ·z │ is │ ·eu │ .` |

## C-o să plouă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦c-o⟧ │ ·să │ ·plouă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·C │ - │ o │ ·să │ ·plouă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `C │ -o │ ·să │ ·plou │ ă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `C │ -o │ ·să │ ·pl │ ouă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦c-o⟧ │ ·să │ ·pl │ ouă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·C │ - │ o │ ·să │ ·plouă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `C │ -o │ ·să │ ·plou │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·C │ - │ o │ ·să │ ·plouă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `C │ -o │ ·să │ ·plou │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `C │ -o │ ·să │ ·pl │ ou │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `C │ -o │ ·să │ ·pl │ ou │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `C │ -o │ ·să │ ·pl │ ou │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `C │ -o │ ·s │ ă │ ·pl │ ou │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `C │ - │ o │ ·să │ ·pl │ ou │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·C │ - │ o │ ·să │ ·plo │ u │ ă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·C │ - │ o │ ·să │ ·pl │ ou │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `C │ - │ o │ ·să │ ·pl │ ou │ ă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·C │ - │ o │ ·să │ ·plo │ u │ ă │ .` |

## Că-i frig.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦că-i⟧ │ ·frig │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦că-i⟧ │ ·frig │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Că │ - │ i │ ·frig │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Că │ - │ i │ ·frig │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Că │ - │ i │ ·frig │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `C │ ă │ -i │ ·frig │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `C │ ă │ -i │ ·frig │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Că │ - │ i │ ·frig │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Că │ - │ i │ ·frig │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Că │ - │ i │ ·frig │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `C │ ă │ - │ i │ ·frig │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `C │ ă │ - │ i │ ·frig │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `C │ ă │ - │ i │ ·frig │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `C │ ă │ -i │ ·fr │ ig │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `C │ ă │ -i │ ·fr │ ig │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `C │ ă │ - │ i │ ·frig │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `C │ ă │ - │ i │ ·frig │ .` |

## De-aia am venit.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `De │ -aia │ ·am·venit │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦de-aia⟧ │ ·am │ ·venit │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦de-aia⟧ │ ·am │ ·venit │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `De │ -ai │ a │ ·am │ ·venit │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·De │ - │ aia │ ·am │ ·venit │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `De │ -ai │ a │ ·am │ ·venit │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·De │ - │ aia │ ·am │ ·venit │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `De │ -ai │ a │ ·am │ ·venit │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `De │ -a │ ia │ ·am │ ·ven │ it.` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·De │ - │ aia │ ·am │ ·venit │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `De │ - │ aia │ ·am │ ·venit │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·De │ - │ aia │ ·am │ ·venit │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·De │ - │ a │ ia │ ·am │ ·venit │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `De │ -a │ ia │ ·am │ ·ven │ it │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `De │ -a │ ia │ ·am │ ·ven │ it │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `De │ -a │ ia │ ·am │ ·ven │ it │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `De │ - │ aia │ ·am │ ·ven │ it │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·De │ - │ a │ ia │ ·am │ ·venit │ .` |

## D-aia.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `⟦^⟧ │ ⟦d-aia⟧ │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `D │ -aia │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `D │ -aia │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `D │ -aia │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦d-aia⟧ │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 3 | ✓ | `D- │ aia │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `D │ -ai │ a │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·D │ - │ aia │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `D │ -ai │ a │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·D │ - │ aia │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `D │ -ai │ a │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `D │ -a │ ia │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `D │ -a │ ia │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `D │ -a │ ia │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `D │ -a │ ia │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·D │ - │ aia │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `D │ - │ aia │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·D │ - │ aia │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·D │ - │ a │ ia │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·D │ - │ a │ ia │ .` |

## De-acum înainte.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦de-acum⟧ │ ·înainte │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦de-acum⟧ │ ·înainte │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·De │ - │ acum │ ·înainte │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·De │ - │ acum │ ·înainte │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·De │ - │ acum │ ·înainte │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `De │ -ac │ um │ ·înainte │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·De │ - │ acum │ ·înainte │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `De │ - │ acum │ ·înainte │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·De │ - │ acum │ ·înainte │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `De │ -ac │ um │ ·în │ ainte │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·De │ - │ a │ cum │ ·înainte │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `De │ -ac │ um │ ·în │ aint │ e │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `De │ -ac │ um │ ·în │ aint │ e │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `De │ - │ acum │ ·în │ ain │ te │ .` |

## Pe-acolo.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `⟦^⟧ │ ⟦pe-acolo⟧ │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Pe │ -acolo │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦pe-acolo⟧ │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·Pe │ - │ acolo │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Pe │ - │ acolo │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·Pe │ - │ acolo │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Pe │ - │ acolo │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·Pe │ - │ acolo │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Pe │ - │ acolo │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `Pe │ -ac │ olo │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `Pe │ -ac │ olo │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `Pe │ -ac │ olo │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `Pe │ -ac │ olo │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Pe │ - │ ac │ olo │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Pe │ - │ a │ colo │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Pe │ - │ ac │ olo │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Pe │ - │ a │ colo │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Pe │ - │ a │ colo │ .` |

## P-aici.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `⟦^⟧ │ ⟦p-aici⟧ │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `P │ -aici │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `P │ -aici │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `P │ -aici │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦p-aici⟧ │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·P │ - │ aici │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `P │ -a │ ici │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·P │ - │ aici │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `P │ - │ aici │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·P │ - │ aici │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `P │ - │ aici │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `P │ -a │ ici │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `P │ -a │ ici │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `P │ -a │ ici │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `P │ -a │ ici │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `P │ -a │ ici │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·P │ - │ aici │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·P │ - │ a │ ici │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `P │ - │ a │ ici │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·P │ - │ a │ ici │ .` |

## Ca-n povești.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Ca │ -n │ ·povești │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦ca-n⟧ │ ·povești │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Ca │ -n │ ·povești │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Ca │ -n │ ·povești │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Ca │ -n │ ·povești │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Ca │ -n │ ·povești │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦ca-n⟧ │ ·povești │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Ca │ - │ n │ ·poveşti │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Ca │ - │ n │ ·poveşti │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Ca │ - │ n │ ·poveşti │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Ca │ - │ n │ ·poveşti │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Ca │ - │ n │ ·poveşti │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Ca │ - │ n │ ·poveşti │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Ca │ -n │ ·pove │ ști │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Ca │ - │ n │ ·povești │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Ca │ -n │ ·p │ ove │ ști │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Ca │ - │ n │ ·pove │ ști │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Ca │ - │ n │ ·pove │ ști │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Ca │ - │ n │ ·pove │ ști │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Ca │ -n │ ·p │ ove │ ș │ ti │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Ca │ -n │ ·p │ ove │ ș │ ti │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Ca │ -n │ ·p │ ove │ ș │ ti │ .` |

## Pân-acum.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `Pân │ -acum │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `⟦^⟧ │ ⟦pân-acum⟧ │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `Pân │ -acum │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `Pân │ -acum │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦pân-acum⟧ │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·Pân │ - │ acum │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·Pân │ - │ acum │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `P │ ân │ -acum │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·P │ ân │ - │ acum │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `P │ ân │ -ac │ um │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `P │ ân │ -ac │ um │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `P │ ân │ -ac │ um │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `P │ ân │ -ac │ um │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `P │ ân │ - │ acum │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·P │ ân │ - │ acum │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `P │ ân │ - │ acum │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·P │ ân │ - │ acum │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·P │ ân │ - │ a │ cum │ .` |

## Mi-e foame.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧⟦mi-e⟧ │ ·foame │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦mi-e⟧ │ ·foame │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Mi │ - │ e │ ·foame │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Mi │ - │ e │ ·foame │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Mi │ - │ e │ ·foame │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Mi │ - │ e │ ·foame │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Mi │ - │ e │ ·foame │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Mi │ - │ e │ ·foame │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Mi │ -e │ ·fo │ ame │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Mi │ -e │ ·fo │ ame │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Mi │ -e │ ·fo │ ame │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Mi │ -e │ ·fo │ ame │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Mi │ -e │ ·fo │ ame │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Mi │ - │ e │ ·foame │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Mi │ - │ e │ ·foame │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Mi │ - │ e │ ·fo │ ame │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Mi │ - │ e │ ·foam │ e │ .` |

## Ți-e dor de casă?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Ţi │ -e │ ·dor │ ·de·casă │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Ți │ -e │ ·dor │ ·de·casă │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦ți-e⟧ │ ·dor │ ·de·casă │ ?` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Ți │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦ți-e⟧ │ ·dor │ ·de │ ·casă │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Ți │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Ți │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Ți │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Ţi │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Ţi │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Ţi │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Ţi │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Ţi │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Ţi │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Ț │ i │ -e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i- │ e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `· │ Ț │ i │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Ț │ i │ - │ e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `· │ Ț │ i │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ e │ ·dor │ ·de │ ·casă │ ?` |

## Care-i problema?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦care-i⟧ │ ·problema │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦care-i⟧ │ ·problema │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Care │ - │ i │ ·problema │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Care │ - │ i │ ·problema │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Care │ - │ i │ ·problema │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Care │ - │ i │ ·problema │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Care │ - │ i │ ·problema │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Care │ - │ i │ ·problema │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Care │ -i │ ·problem │ a │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Care │ - │ i │ ·problema │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Care │ - │ i │ ·problema │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Care │ - │ i │ ·problema │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Care │ - │ i │ ·problema │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Care │ - │ i │ ·problema │ ?` |

## Ce-i asta?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Ce │ -i │ ·asta?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Ce │ -i │ ·asta?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦ce-i⟧ │ ·asta?` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦ce-i⟧ │ ·asta │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Ce │ - │ i │ ·asta │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Ce │ - │ i │ ·asta │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Ce │ - │ i │ ·asta │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Ce │ - │ i │ ·asta │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Ce │ - │ i │ ·asta │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Ce │ - │ i │ ·asta │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Ce │ -i │ ·ast │ a │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Ce │ -i │ ·a │ sta │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Ce │ -i │ ·ast │ a │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Ce │ -i │ ·ast │ a │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Ce │ - │ i │ ·asta │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Ce │ - │ i │ ·asta │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Ce │ - │ i │ ·asta │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Ce │ - │ i │ ·asta │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Ce │ - │ i │ ·ast │ a │ ?` |

## Cine-a fost?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Cine │ -a·fost │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Cine │ -a·fost │ ?` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦cine-a⟧ │ ·fost │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦cine-a⟧ │ ·fost │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Cine │ - │ a │ ·fost │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Cine │ - │ a │ ·fost │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Cine │ - │ a │ ·fost │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `C │ ine │ -a │ ·fost │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `C │ ine │ -a │ ·fost │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `C │ ine │ -a │ ·fost │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `C │ ine │ -a │ ·fost │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Cine │ - │ a │ ·fost │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Cine │ - │ a │ ·fost │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Cine │ - │ a │ ·fost │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Cine │ - │ a │ ·fost │ ?` |

## Unde-ai fost?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦unde-ai⟧ │ ·fost │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦unde-ai⟧ │ ·fost │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Unde │ - │ ai │ ·fost │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Unde │ - │ ai │ ·fost │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Unde │ - │ ai │ ·fost │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Und │ e- │ ai │ ·fost │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Und │ e- │ ai │ ·fost │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Unde │ - │ ai │ ·fost │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Unde │ - │ ai │ ·fost │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Unde │ - │ ai │ ·fost │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Und │ e │ - │ ai │ ·fost │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `U │ nde │ - │ ai │ ·fost │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Und │ e │ - │ ai │ ·fost │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `U │ nde │ - │ ai │ ·fost │ ?` |

## Cum ți-a mers?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Cum │ ⟦ți-a⟧ │ ·mers │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Cum │ ·ţi-a │ ·mers │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Cum │ ·ți-a │ ·mers │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Cum │ ⟦ți-a⟧ │ ·mers │ ?` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Cum │ ·ți │ -a │ ·mers │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Cum │ ·ţi │ -a │ ·mers │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Cum │ ·ţi │ -a │ ·mers │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Cum │ ·ți │ -a │ ·mers │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Cum │ ·ți │ -a │ ·mers │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Cum │ ·ţi │ -a │ ·mers │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Cum │ ·ţi │ -a │ ·mers │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Cum │ ·ţi │ -a │ ·mers │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Cum │ ·ți │ -a │ ·mers │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Cum │ ·ţi │ -a │ ·mers │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Cum │ ·ţi │ -a │ ·mers │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Cum │ ·ţi │ -a │ ·mers │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Cum │ · │ ţi │ -a │ ·mers │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Cum │ · │ ţi │ -a │ ·mers │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Cum │ · │ ţi │ -a │ ·mers │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Cum │ ·ți │ - │ a │ ·mers │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Cum │ · │ ţi │ - │ a │ ·mers │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Cum │ · │ ţi │ - │ a │ ·mers │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Cum │ · │ ţi │ - │ a │ ·mers │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Cum │ · │ ți │ -a │ ·m │ ers │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Cum │ · │ ți │ -a │ ·m │ ers │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Cum │ · │ ți │ -a │ ·m │ ers │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Cum │ · │ ți │ -a │ ·m │ ers │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Cum │ · │ ți │ - │ a │ ·mers │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Cum │ · │ ți │ - │ a │ ·mers │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `C │ um │ · │ ți │ -a │ ·m │ ers │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Cum │ · │ ți │ - │ a │ ·mer │ s │ ?` |

## Când l-ai văzut?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Când │ ⟦l-ai⟧ │ ·văzut │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Când │ ·l-ai │ ·văzut │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Când │ ·l-ai │ ·văzut │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Când │ ⟦l-ai⟧ │ ·văzut │ ?` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Când │ ·l │ - │ ai │ ·văzut │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Când │ · │ l │ -ai │ ·văzut │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Când │ ·l │ - │ ai │ ·văzut │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Când │ · │ l │ -ai │ ·văzut │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Când │ ·l │ - │ ai │ ·văzut │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Când │ · │ l │ -ai │ ·văzut │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Când │ ·l │ - │ ai │ ·văzut │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Când │ ·l │ - │ ai │ ·văzut │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Când │ ·l │ - │ ai │ ·văzut │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `C │ ând │ ·l │ - │ ai │ ·vă │ zut │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `C │ ând │ ·l │ - │ ai │ ·v │ ă │ zut │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `C │ ând │ ·l │ - │ ai │ ·v │ ă │ z │ ut │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `C │ ând │ ·l │ - │ ai │ ·v │ ă │ z │ ut │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 11 | ✓ | `C │ â │ nd │ ·l │ - │ ai │ ·v │ ă │ z │ ut │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `C │ â │ nd │ ·l │ - │ ai │ ·v │ ă │ z │ ut │ ?` |

## Mi-s dragi.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦mi-s⟧ │ ·dragi │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦mi-s⟧ │ ·dragi │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `Mi │ -s │ ·drag │ i.` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Mi │ - │ s │ ·dragi │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Mi │ - │ s │ ·dragi │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Mi │ - │ s │ ·dragi │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Mi │ - │ s │ ·dragi │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Mi │ - │ s │ ·dragi │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Mi │ - │ s │ ·dragi │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Mi │ -s │ ·drag │ i │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Mi │ -s │ ·drag │ i │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Mi │ -s │ ·drag │ i │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Mi │ -s │ ·dra │ gi │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Mi │ - │ s │ ·dragi │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Mi │ - │ s │ ·dragi │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Mi │ - │ s │ ·dragi │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Mi │ - │ s │ ·drag │ i │ .` |

## Nu-i așa?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧⟦nu-i⟧ │ ·așa │ ?` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Nu │ -i │ ·așa │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦nu-i⟧ │ ·așa │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Nu │ -i │ ·așa │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Nu │ -i │ ·așa │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Nu │ -i │ ·așa │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Nu │ -i │ ·așa │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Nu │ - │ i │ ·aşa │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Nu │ - │ i │ ·aşa │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Nu │ - │ i │ ·aşa │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Nu │ - │ i │ ·aşa │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Nu │ - │ i │ ·aşa │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Nu │ - │ i │ ·aşa │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Nu │ -i │ ·aș │ a │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Nu │ - │ i │ ·așa │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Nu │ - │ i │ ·așa │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Nu │ - │ i │ ·așa │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Nu │ - │ i │ ·așa │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Nu │ -i │ ·a │ ș │ a │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Nu │ -i │ ·a │ ș │ a │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Nu │ -i │ ·a │ ș │ a │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Nu │ - │ i │ ·a │ ș │ a │ ?` |
