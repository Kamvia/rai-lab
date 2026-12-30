# Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Spune-mi adevărul!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Spune │ - │ mi │ ·adevărul │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Spune │ - │ mi │ ·adevărul │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Spune │ - │ mi │ ·adevărul │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Sp │ une │ - │ mi │ ·adevărul │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Spun │ e │ - │ mi │ ·adevărul │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Spune │ - │ mi │ · │ adevăr │ ul │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Sp │ une │ - │ mi │ ·adev │ ărul │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `Sp │ une │ -mi │ ·a │ dev │ ăr │ ul │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Sp │ une │ -mi │ ·ad │ ev │ ă │ rul │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `Sp │ une │ -m │ i │ ·a │ dev │ ăr │ ul │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `Sp │ une │ -m │ i │ ·a │ dev │ ăr │ ul │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `Sp │ une │ - │ mi │ ·ad │ ev │ ă │ rul │ !` |

## Dă-mi-l!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `D │ ă │ -mi │ -l │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `D │ ă │ -mi │ -l │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `D │ ă │ -mi │ -l │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `D │ ă │ -mi │ -l │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `D │ ă │ -mi │ -l │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Dă │ - │ mi │ - │ l │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Dă │ - │ mi │ - │ l │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `D │ ă │ -m │ i │ -l │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `D │ ă │ -m │ i │ -l │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `D │ ă │ - │ mi │ -l │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Dă │ - │ mi │ - │ l │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·D │ ă │ - │ mi │ - │ l │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·D │ ă │ - │ mi │ - │ l │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `D │ ă │ - │ mi │ - │ l │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·D │ ă │ - │ mi │ - │ l │ !` |

## Adu-mi-o aici.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Adu │ -mi │ -o │ ·aici.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Adu │ -mi │ -o │ ·aici.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Adu │ -mi │ -o │ ·aici.` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Adu │ -mi │ -o │ ·aici │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Adu │ -mi │ -o │ ·aici │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Adu │ -mi │ -o │ ·aici │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Adu │ -mi │ -o │ ·aici │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Adu │ -mi │ -o │ ·aici │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Adu │ -mi │ -o │ ·aici │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Ad │ u │ -mi │ -o │ ·aici │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `A │ d │ u │ -mi │ -o │ ·aici │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Adu │ - │ mi │ - │ o │ ·aici │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Adu │ - │ mi │ - │ o │ ·aici │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `A │ du │ -mi │ -o │ ·a │ ici │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `A │ du │ -mi │ -o │ ·a │ ici │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Adu │ - │ mi │ - │ o │ ·aici │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Adu │ - │ mi │ - │ o │ ·aici │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·A │ du │ - │ mi │ - │ o │ ·aici │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `A │ du │ -m │ i │ -o │ ·a │ ici │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `A │ du │ -m │ i │ -o │ ·a │ ici │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·A │ du │ - │ mi │ - │ o │ ·aici │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `A │ du │ - │ mi │ - │ o │ ·aici │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `A │ du │ - │ mi │ - │ o │ ·a │ ici │ .` |

## Du-te acasă!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Du │ - │ te │ ·acasă │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Du │ -te │ ·acas │ ă │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Du │ - │ te │ ·acasă │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Du │ -te │ ·acas │ ă │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Du │ - │ te │ ·acasă │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Du │ -te │ ·acas │ ă │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Du │ -te │ ·ac │ asă │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Du │ - │ te │ ·acasă │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Du │ - │ te │ ·acasă │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Du │ - │ te │ ·acasă │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Du │ -te │ ·ac │ as │ ă │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Du │ -te │ ·ac │ as │ ă │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Du │ -te │ ·ac │ as │ ă │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Du │ - │ te │ ·ac │ asă │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Du │ - │ te │ ·ac │ as │ ă │ !` |

## Uită-te la mine.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `U │ ită │ -te·la │ ·mine.` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Uită │ -te │ ·la │ ·mine │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Uită │ -te │ ·la │ ·mine │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `U │ ită │ -te │ ·la·mine │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `U │ ită │ -te │ ·la·mine │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Uit │ ă │ -te │ ·la │ ·mine │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Uit │ ă │ -te │ ·la │ ·mine │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Uit │ ă │ -te │ ·la │ ·mine │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `U │ it │ ă │ -te │ ·la │ ·mine.` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·U │ ită │ - │ te │ ·la │ ·mine │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·U │ ită │ - │ te │ ·la │ ·mine │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `· │ Uită │ - │ te │ ·la │ ·mine │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `U │ it │ ă │ -te │ ·la │ ·mine │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `U │ it │ ă │ -te │ ·la │ ·mine │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·U │ ită │ - │ te │ ·la │ ·mine │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·U │ ită │ - │ te │ ·la │ ·mine │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `U │ ită │ - │ te │ ·la │ ·mine │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Uit │ ă │ - │ te │ ·la │ ·mine │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `U │ it │ ă │ - │ te │ ·la │ ·mine │ .` |

## Ia-l cu tine.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Ia │ -l │ ·cu·tine │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Ia │ -l │ ·cu·tine │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Ia │ -l │ ·cu·tine │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Ia │ - │ l │ ·cu │ ·tine │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `I │ a │ -l │ ·cu │ ·tine │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Ia │ - │ l │ ·cu │ ·tine │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `I │ a │ -l │ ·cu │ ·tine │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Ia │ - │ l │ ·cu │ ·tine │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `I │ a │ -l │ ·cu │ ·tine │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Ia │ - │ l │ ·cu │ ·tine │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Ia │ - │ l │ ·cu │ ·tine │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Ia │ - │ l │ ·cu │ ·tine │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `I │ a │ -l │ ·cu │ ·t │ ine │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `I │ a │ -l │ ·cu │ ·t │ ine │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `I │ a │ -l │ ·cu │ ·t │ ine │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·I │ a │ - │ l │ ·cu │ ·tine │ .` |

## Lasă-mă în pace.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Lasă │ -mă │ ·în·pace │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `L │ asă │ -mă │ ·în │ ·pace │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `L │ asă │ -mă │ ·în │ ·pace │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Lasă │ - │ mă │ ·în │ ·pace │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Lasă │ - │ mă │ ·în │ ·pace │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `· │ Lasă │ - │ mă │ ·în │ ·pace │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `La │ s │ ă │ -mă │ ·în │ ·pace │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `· │ Lasă │ - │ mă │ ·în │ ·pace │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `La │ s │ ă │ -mă │ ·în │ ·pace │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `La │ s │ ă │ -mă │ ·în │ ·pace │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Las │ ă │ -m │ ă │ ·în │ ·pace │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Las │ ă │ -m │ ă │ ·în │ ·pace │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Las │ ă │ -m │ ă │ ·în │ ·pace │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Las │ ă │ -m │ ă │ ·în │ ·pace │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Las │ ă │ -m │ ă │ ·în │ ·pace │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Las │ ă │ - │ mă │ ·în │ ·pace │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Las │ ă │ - │ mă │ ·în │ ·pace │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Las │ ă │ - │ mă │ ·în │ ·pace │ .` |

## Fă-o acum.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Fă │ -o │ ·acum.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Fă │ -o │ ·acum.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Fă │ -o │ ·acum.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Fă │ - │ o │ ·acum │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `F │ ă │ -o │ ·acum │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Fă │ - │ o │ ·acum │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `F │ ă │ -o │ ·acum │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Fă │ - │ o │ ·acum │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `F │ ă │ -o │ ·acum │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `F │ ă │ -o │ ·acum │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `F │ ă │ -o │ ·acum │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `F │ ă │ -o │ ·acum │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Fă │ - │ o │ ·acum │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Fă │ - │ o │ ·acum │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `F │ ă │ -o │ ·ac │ um │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·F │ ă │ - │ o │ ·acum │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `F │ ă │ - │ o │ ·acum │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `F │ ă │ - │ o │ ·ac │ um │ .` |

## Spuneți-mi!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Spuneţi │ -mi │ !` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Spune │ ţi │ - │ mi │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `· │ Spuneţi │ - │ mi │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `· │ Spuneţi │ - │ mi │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Sp │ une │ ți │ -mi │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Sp │ une │ ți │ -mi │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Spune │ ți │ - │ mi │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Spun │ eți │ - │ mi │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Sp │ une │ ți │ -m │ i │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Sp │ une │ ți │ -m │ i │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Sp │ une │ ți │ - │ mi │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Sp │ une │ ți │ - │ mi │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Sp │ une │ ți │ - │ mi │ !` |

## Dați-mi-le!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Dați │ -mi │ -le │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Daţi │ -mi │ -le │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Dați │ -mi │ -le │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Daţi │ -mi │ -le │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Daţi │ -mi │ -le │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Daţi │ -mi │ -le │ !` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `D │ ați │ -mi │ -le │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `D │ aţi │ -mi │ -le │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Da │ ţi │ -mi │ -le │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Da │ ți │ -mi │ -le │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `D │ ați │ -mi │ -le │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `D │ aţi │ -mi │ -le │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Da │ ţi │ -mi │ -le │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Da │ ţi │ -mi │ -le │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Da │ ți │ -mi │ -le │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Da │ ți │ -mi │ -le │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Da │ ți │ -mi │ -le │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Da │ ți │ -mi │ -le │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `D │ aţi │ -mi │ - │ le │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Daţi │ - │ mi │ - │ le │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `D │ aţi │ -mi │ - │ le │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Daţi │ - │ mi │ - │ le │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Da │ ţi │ -mi │ - │ le │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Da │ ți │ -m │ i │ -le │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Da │ ți │ -m │ i │ -le │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Da │ ţi │ - │ mi │ - │ le │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Da │ ți │ - │ mi │ - │ le │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Da │ ți │ - │ mi │ - │ le │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Da │ ți │ - │ mi │ - │ le │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Da │ ți │ - │ mi │ - │ le │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·D │ ați │ - │ mi │ - │ le │ !` |

## Zi-i ce vrei.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Zi │ -i │ ·ce·vrei │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Zi │ -i │ ·ce·vrei │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Zi │ -i │ ·ce·vrei │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Zi │ - │ i │ ·ce │ ·vrei │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Zi │ - │ i │ ·ce │ ·vrei │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Zi │ - │ i │ ·ce │ ·vrei │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Zi │ -i │ ·ce │ ·v │ rei │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Zi │ - │ i │ ·ce │ ·vrei │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Zi │ - │ i │ ·ce │ ·vrei │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Zi │ - │ i │ ·ce │ ·vrei │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Zi │ - │ i │ ·ce │ · │ vrei │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Zi │ - │ i │ ·ce │ · │ vrei │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Zi │ - │ i │ ·ce │ · │ vrei │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Z │ i │ -i │ ·ce │ ·v │ rei │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Z │ i │ -i │ ·ce │ ·v │ rei │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Z │ i │ -i │ ·ce │ ·v │ rei │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Zi │ - │ i │ ·ce │ ·v │ rei │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Zi │ - │ i │ ·ce │ ·v │ rei │ .` |

## Las-o baltă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Las │ -o │ ·bal │ tă.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Las │ -o │ ·bal │ tă.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Las │ -o │ ·bal │ tă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Las │ -o │ ·bal │ tă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Las │ -o │ ·bal │ tă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Las │ -o │ ·bal │ tă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Las │ - │ o │ ·baltă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Las │ -o │ ·balt │ ă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Las │ - │ o │ ·bal │ tă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `La │ s │ -o │ ·bal │ tă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Las │ - │ o │ ·bal │ tă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `La │ s │ -o │ ·balt │ ă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `La │ s │ -o │ ·balt │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Las │ -o │ ·b │ alt │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Las │ -o │ ·b │ alt │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Las │ -o │ ·b │ alt │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Las │ - │ o │ ·balt │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Las │ - │ o │ ·bal │ tă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Las │ - │ o │ ·balt │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Las │ - │ o │ ·bal │ tă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Las │ - │ o │ ·balt │ ă │ .` |

## Ajută-ne!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Ajută │ -ne │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `Ajută │ -ne │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Ajută │ -ne │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Ajută │ -ne │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Ajută │ -ne │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Ajută │ -ne │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Ajută │ -ne │ !` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Aj │ ută │ -ne │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Aj │ ută │ -ne │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Ajut │ ă │ -ne │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `A │ jută │ -ne │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Aj │ ută │ -ne │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Aj │ ută │ -ne │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Ajut │ ă │ -ne │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `A │ jută │ -ne │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Ajut │ ă │ -ne │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `A │ jută │ -ne │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `A │ jută │ -ne │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Aj │ ută │ -ne │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Ajut │ ă │ - │ ne │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Ajut │ ă │ - │ ne │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Aj │ ut │ ă │ -ne │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `A │ jut │ ă │ -ne │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Aj │ ut │ ă │ -ne │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Aj │ ut │ ă │ -ne │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Ajut │ ă │ - │ ne │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Aj │ ută │ - │ ne │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `· │ Ajut │ ă │ - │ ne │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Aj │ ut │ ă │ - │ ne │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·A │ ju │ tă │ - │ ne │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `A │ jut │ ă │ - │ ne │ !` |

## Întoarce-te!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `În │ toarce │ -te │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Î │ ntoarce │ - │ te │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Î │ ntoarce │ - │ te │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Î │ ntoarce │ - │ te │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·În │ toarce │ - │ te │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `În │ to │ ar │ ce │ -te │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Î │ nto │ ar │ ce │ -te │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·În │ toa │ rce │ - │ te │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·În │ to │ arce │ - │ te │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Î │ nt │ o │ ar │ ce │ -te │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Î │ nt │ o │ ar │ ce │ -te │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Î │ nto │ ar │ ce │ - │ te │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Î │ nto │ ar │ ce │ - │ te │ !` |

## Gândește-te bine.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Gândește │ -te │ ·bine │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `G │ ândeşte │ -te │ ·bine.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `G │ ândește │ -te │ ·bine.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `G │ ândește │ -te │ ·bine.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `G │ ândește │ -te │ ·bine │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `G │ ândeşte │ -te │ ·bine │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `G │ ândeşte │ -te │ ·bine │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `G │ ândește │ -te │ ·bine │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `G │ ândește │ -te │ ·bine │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `G │ ândește │ -te │ ·bine │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `G │ ândeşte │ -te │ ·bine │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `G │ ândeşte │ -te │ ·bine │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `G │ ândeşte │ -te │ ·bine │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `G │ ândeşte │ -te │ ·bine │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `G │ ândeşte │ -te │ ·bine │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `G │ ândeşte │ -te │ ·bine │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·G │ ândeşte │ - │ te │ ·bine │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `G │ ând │ eşte │ -te │ ·bine │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·G │ ândeşte │ - │ te │ ·bine │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `G │ ând │ eşte │ -te │ ·bine │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·G │ ândeşte │ - │ te │ ·bine │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `G │ ând │ eşte │ -te │ ·bine │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·G │ ând │ ește │ - │ te │ ·bine │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·G │ ânde │ ște │ - │ te │ ·bine │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·G │ ând │ ește │ - │ te │ ·bine │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `G │ ând │ e │ ște │ -te │ ·b │ ine │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `G │ â │ nde │ ște │ - │ te │ ·bine │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `G │ â │ nde │ ș │ te │ -te │ ·b │ ine │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `G │ â │ nde │ ș │ te │ -te │ ·b │ ine │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `G │ â │ nde │ ș │ te │ -te │ ·b │ ine │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `G │ â │ nde │ ș │ te │ - │ te │ ·b │ ine │ .` |

## Spunându-mi asta, a plecat.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `Spun │ ându │ -mi │ ·asta │ ,·a │ ·plecat │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `Spun │ ându │ -mi │ ·asta │ ,·a │ ·plecat │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `Spun │ ându │ -mi │ ·asta │ ,·a │ ·plecat │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 9 | ✓ | `Sp │ un │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 9 | ✓ | `Sp │ un │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 9 | ✓ | `S │ pun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 9 | ✓ | `S │ pun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 9 | ✓ | `Sp │ un │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·Spun │ ându │ - │ mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 9 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ · │ a │ ·plecat │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 9 | ✓ | `S │ pun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·Spun │ ându │ - │ mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 9 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ · │ a │ ·plecat │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·Spun │ ându │ - │ mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 10 | ✓ | `·Sp │ un │ ându │ - │ mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 10 | ✓ | `S │ pun │ ându │ -mi │ ·asta │ , │ · │ a │ ·plecat │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 10 | ✓ | `·S │ pun │ ându │ - │ mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·Sp │ un │ ându │ - │ mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `Sp │ un │ ându │ -mi │ ·a │ sta │ , │ ·a │ ·ple │ cat │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `Sp │ un │ ându │ - │ mi │ ·asta │ , │ ·a │ ·ple │ cat │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 12 | ✓ | `Sp │ un │ â │ nd │ u │ -mi │ ·ast │ a │ ,·a │ ·ple │ cat │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 13 | ✓ | `Sp │ un │ ând │ u │ -m │ i │ ·ast │ a │ , │ ·a │ ·ple │ cat │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 13 | ✓ | `Sp │ un │ ând │ u │ -m │ i │ ·ast │ a │ , │ ·a │ ·ple │ cat │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 13 | ✓ | `Sp │ un │ â │ nd │ u │ - │ mi │ ·ast │ a │ ,·a │ ·ple │ cat │ .` |

## Făcându-se seară.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Făc │ ându │ - │ se │ ·seară │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Făcând │ u │ -se │ ·sear │ ă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Făc │ ându │ - │ se │ ·seară │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Făcând │ u │ -se │ ·sear │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Făc │ ându │ - │ se │ ·seară │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Făcând │ u │ -se │ ·sear │ ă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Fă │ c │ ându │ - │ se │ ·seară │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Fă │ când │ u │ - │ se │ ·seară │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `F │ ă │ c │ ându │ -se │ ·se │ ară │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·F │ ă │ când │ u │ - │ se │ ·se │ ară │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `F │ ă │ c │ ându │ - │ se │ ·sear │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `F │ ă │ c │ ând │ u │ -se │ ·se │ ar │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `F │ ă │ c │ ând │ u │ -se │ ·se │ ar │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `F │ ă │ c │ â │ nd │ u │ -se │ ·sear │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `F │ ă │ c │ â │ nd │ u │ - │ se │ ·sear │ ă │ .` |

## Dându-și seama de greșeală.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `D │ ându-şi │ ·seama·de │ ·greşeală │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `D │ ându-și │ ·seama·de │ ·greșeală │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `D │ ându-și │ ·seama·de │ ·greșeală │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `D │ ându │ -și │ ·seama │ ·de │ ·greșeală │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `D │ ându │ -și │ ·seama │ ·de │ ·greșeală │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `D │ ându │ -și │ ·seama │ ·de │ ·greșeală │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `D │ ându │ -și │ ·seama │ ·de │ ·greșeală │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `D │ ându │ -și │ ·seama │ ·de │ ·greșeală │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·D │ ându │ - │ şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeal │ ă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·D │ ându │ - │ şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeal │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·D │ ându │ - │ şi │ ·seama │ ·de │ ·greşeală │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeal │ ă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·de │ ·greș │ eală │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 10 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·de │ ·gre │ șe │ ală │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·de │ ·gre │ șe │ ală │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `D │ ându │ - │ și │ ·sea │ ma │ ·de │ ·gre │ șe │ ală │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 12 | ✓ | `D │ ându │ -și │ ·se │ ama │ ·de │ ·gre │ ș │ e │ al │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 14 | ✓ | `D │ ând │ u │ - │ și │ ·se │ ama │ ·de │ ·gre │ ș │ e │ al │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 14 | ✓ | `D │ ând │ u │ - │ și │ ·se │ ama │ ·de │ ·gre │ ș │ e │ al │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 14 | ✓ | `D │ â │ nd │ u │ - │ și │ ·se │ ama │ ·de │ ·gre │ ș │ eal │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 14 | ✓ | `D │ â │ nd │ u │ - │ și │ ·se │ ama │ ·de │ ·gre │ ș │ eal │ ă │ .` |

## Fără a-l întreba.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Fără │ ⟦a-l⟧ │ ·întreba │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Fără │ ⟦a-l⟧ │ ·întreba │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Fără │ ·a │ - │ l │ ·întreba │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Fără │ ·a │ - │ l │ ·întreba │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `· │ Fără │ ·a │ - │ l │ ·întreba │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Făr │ ă │ · │ a │ -l │ ·întreba │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `· │ Fără │ ·a │ - │ l │ ·întreba │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Făr │ ă │ · │ a │ -l │ ·întreba │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `· │ Fără │ ·a │ - │ l │ ·întreba │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Făr │ ă │ · │ a │ -l │ ·întreba │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `F │ ără │ ·a │ -l │ ·între │ ba │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·F │ ără │ ·a │ - │ l │ ·întreb │ a │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `F │ ără │ ·a │ - │ l │ ·între │ ba │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `F │ ăr │ ă │ ·a │ -l │ ·înt │ re │ ba │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `F │ ăr │ ă │ ·a │ -l │ ·înt │ re │ ba │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `F │ ăr │ ă │ ·a │ -l │ ·î │ nt │ re │ ba │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `F │ ă │ r │ ă │ ·a │ -l │ ·î │ nt │ re │ ba │ .` |

## Înainte de a-și da seama.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Înainte │ ·de·a-şi │ ·da·seama │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Înainte │ ·de·a-și │ ·da·seama │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Înainte │ ·de⟦a-și⟧ │ ·da·seama │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `Înainte │ ·de │ ⟦a-și⟧ │ ·da │ ·seama │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -și │ ·da │ ·seama │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -și │ ·da │ ·seama │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -și │ ·da │ ·seama │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -și │ ·da │ ·seama │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Înainte │ ·de │ ·a │ - │ şi │ ·da │ ·seama │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `Înainte │ ·de │ · │ a │ -şi │ ·da │ ·seama │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Înainte │ ·de │ ·a │ - │ şi │ ·da │ ·seama │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `Înainte │ ·de │ · │ a │ -şi │ ·da │ ·seama │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Înainte │ ·de │ ·a │ - │ şi │ ·da │ ·seama │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `Înainte │ ·de │ · │ a │ -şi │ ·da │ ·seama │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Înainte │ ·de │ ·a │ - │ și │ ·da │ ·seama │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·Înainte │ ·de │ ·a │ - │ și │ ·da │ ·seama │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Înainte │ ·de │ ·a │ - │ și │ ·da │ ·seama │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `În │ ainte │ ·de │ ·a │ -și │ ·da │ ·se │ ama │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 11 | ✓ | `Î │ n │ ainte │ ·de │ ·a │ - │ și │ ·da │ ·se │ ama │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `Î │ na │ inte │ ·de │ ·a │ - │ și │ ·da │ ·sea │ ma │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 12 | ✓ | `Î │ n │ aint │ e │ ·de │ ·a │ - │ și │ ·da │ ·se │ ama │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 12 | ✓ | `Î │ n │ aint │ e │ ·de │ ·a │ - │ și │ ·da │ ·se │ ama │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `Î │ n │ ain │ te │ ·de │ ·a │ - │ și │ ·da │ ·se │ ama │ .` |
