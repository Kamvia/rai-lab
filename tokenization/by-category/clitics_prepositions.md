# Clitics: prepositions and articles (într-un, de-a, pe-un)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Într-un an.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `Într-un │ ·an.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `Într-un │ ·an.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `⟦^⟧⟦într-un⟧ │ ·an.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦într-un⟧ │ ·an │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Într │ -un │ ·an │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Într │ - │ un │ ·an │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Într │ - │ un │ ·an │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Într │ - │ un │ ·an │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `În │ tr │ -un │ ·an │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Într │ - │ un │ ·an │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Într │ - │ un │ ·an │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Într │ - │ un │ ·an │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Î │ n │ tr │ -un │ ·an │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Î │ n │ tr │ -un │ ·an │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Î │ nt │ r │ -un │ ·an │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Î │ ntr │ - │ un │ ·an │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Î │ nt │ r │ - │ un │ ·an │ .` |

## Dintr-o dată.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦dintr-o⟧ │ ·dată │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦dintr-o⟧ │ ·dată │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Din │ tr │ -o │ ·dată │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Dintr │ - │ o │ ·dată │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Dintr │ - │ o │ ·dată │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Dintr │ - │ o │ ·dată │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `D │ intr │ -o │ ·dat │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Din │ tr │ -o │ ·dat │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `D │ intr │ -o │ ·dat │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `D │ intr │ -o │ ·dat │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Din │ tr │ - │ o │ ·dată │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Din │ tr │ - │ o │ ·dată │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Din │ tr │ - │ o │ ·dată │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Din │ tr │ - │ o │ ·dată │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `D │ intr │ - │ o │ ·dat │ ă │ .` |

## Printr-un miracol.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦printr-un⟧ │ ·miracol │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦printr-un⟧ │ ·miracol │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Prin │ tr │ -un │ ·miracol │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Prin │ tr │ -un │ ·miracol │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Prin │ tr │ -un │ ·miracol │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Printr │ - │ un │ ·miracol │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Printr │ - │ un │ ·miracol │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `· │ Printr │ - │ un │ ·miracol │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Pr │ intr │ -un │ ·mirac │ ol │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Prin │ tr │ -un │ ·mirac │ ol │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Pr │ intr │ -un │ ·mirac │ ol │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Print │ r │ -un │ ·mirac │ ol │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Print │ r │ - │ un │ ·miracol │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Print │ r │ - │ un │ ·mirac │ ol │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Print │ r │ - │ un │ ·mira │ col │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Prin │ tr │ - │ un │ ·mira │ col │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Prin │ tr │ - │ un │ ·mira │ col │ .` |

## Printr-o fereastră.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦printr-o⟧ │ ·fereastră │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦printr-o⟧ │ ·fereastră │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Prin │ tr │ -o │ ·fereastră │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Prin │ tr │ -o │ ·fereastră │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Printr │ -o │ ·fereastr │ ă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Prin │ tr │ -o │ ·fereastră │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Printr │ - │ o │ ·fereastră │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Printr │ -o │ ·fereastr │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Printr │ - │ o │ ·fereastră │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Printr │ -o │ ·fereastr │ ă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `· │ Printr │ - │ o │ ·fereastră │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Print │ r │ - │ o │ ·fereastră │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Prin │ tr │ - │ o │ ·fere │ astră │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Print │ r │ - │ o │ ·fereastr │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Pr │ intr │ -o │ ·f │ ere │ astr │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `Prin │ tr │ -o │ ·f │ ere │ astr │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Pr │ intr │ -o │ ·f │ ere │ astr │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Print │ r │ -o │ ·fe │ reast │ r │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Prin │ tr │ - │ o │ ·fer │ ea │ str │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `Print │ r │ - │ o │ ·fe │ re │ ast │ r │ ă │ .` |

## Dintr-un motiv.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦dintr-un⟧ │ ·motiv │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦dintr-un⟧ │ ·motiv │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Din │ tr │ -un │ ·motiv │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Dintr │ - │ un │ ·motiv │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Dintr │ - │ un │ ·motiv │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Dintr │ - │ un │ ·motiv │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `D │ intr │ -un │ ·motiv │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Din │ tr │ -un │ ·motiv │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `D │ intr │ -un │ ·motiv │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `D │ intr │ -un │ ·motiv │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `D │ intr │ - │ un │ ·motiv │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Din │ tr │ - │ un │ ·motiv │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Din │ tr │ - │ un │ ·motiv │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Din │ tr │ - │ un │ ·motiv │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Din │ tr │ - │ un │ ·motiv │ .` |

## De-a lungul râului.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `De-a·lungul │ ·râului │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `De-a·lungul │ ·râului │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦de-a⟧·lungul │ ·râului │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦de-a⟧ │ ·lungul │ ·râului │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·De │ - │ a │ ·lungul │ ·râului │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `De │ -a │ ·lungul │ ·râ │ ului │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·De │ - │ a │ ·lungul │ ·râului │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `De │ -a │ ·lungul │ ·râ │ ului │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·De │ - │ a │ ·lungul │ ·râului │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `De │ -a │ ·lungul │ ·râ │ ului │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·De │ - │ a │ ·lungul │ ·râ │ ului │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·De │ - │ a │ ·lungul │ ·râ │ ului │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·De │ - │ a │ ·lungul │ ·râ │ ului │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `De │ -a │ ·lung │ ul │ ·r │ â │ ului │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `De │ -a │ ·lung │ ul │ ·r │ â │ ului │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `De │ -a │ ·lung │ ul │ ·r │ â │ ului │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `De │ -a │ ·lung │ ul │ ·r │ â │ ului │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `De │ -a │ ·lung │ ul │ ·r │ â │ ului │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `De │ - │ a │ ·lung │ ul │ ·râ │ ului │ .` |

## Pe-a doua zi.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Pe │ -a │ ·doua │ ·zi.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Pe │ -a │ ·doua │ ·zi.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦pe-a⟧ │ ·doua │ ·zi.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦pe-a⟧ │ ·doua │ ·zi │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Pe │ - │ a │ ·doua │ ·zi │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Pe │ - │ a │ ·doua │ ·zi │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Pe │ - │ a │ ·doua │ ·zi │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Pe │ -a │ ·dou │ a │ ·zi │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Pe │ -a │ ·dou │ a │ ·zi │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Pe │ -a │ ·dou │ a │ ·zi │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Pe │ -a │ ·dou │ a │ ·zi │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Pe │ -a │ ·dou │ a │ ·zi │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Pe │ - │ a │ ·doua │ ·zi │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Pe │ - │ a │ ·doua │ ·zi │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Pe │ - │ a │ ·doua │ ·zi │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Pe │ - │ a │ ·doua │ ·zi │ .` |

## De-a dreptul.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦de-a⟧·dreptul │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦de-a⟧ │ ·dreptul │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·De │ - │ a │ ·dreptul │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·De │ - │ a │ ·dreptul │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·De │ - │ a │ ·dreptul │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `De │ -a │ ·drept │ ul │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·De │ - │ a │ ·dreptul │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·De │ - │ a │ ·dreptul │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·De │ - │ a │ ·dreptul │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `De │ -a │ ·dre │ pt │ ul │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `De │ -a │ ·dre │ pt │ ul │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `De │ -a │ ·dre │ pt │ ul │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `De │ -a │ ·dre │ pt │ ul │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `De │ - │ a │ ·drept │ ul │ .` |

## De-un an.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `De │ -un │ ·an.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `De │ -un │ ·an.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦de-un⟧ │ ·an.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦de-un⟧ │ ·an │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `De │ -un │ ·an │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·De │ - │ un │ ·an │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·De │ - │ un │ ·an │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·De │ - │ un │ ·an │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `De │ - │ un │ ·an │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·De │ - │ un │ ·an │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·De │ - │ un │ ·an │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `De │ - │ un │ ·an │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·De │ - │ un │ ·an │ .` |

## Pe-un drum lung.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦pe-un⟧ │ ·drum │ ·lung │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦pe-un⟧ │ ·drum │ ·lung │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Pe │ - │ un │ ·drum │ ·lung │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Pe │ - │ un │ ·drum │ ·lung │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Pe │ - │ un │ ·drum │ ·lung │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Pe │ - │ un │ ·drum │ ·lung │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Pe │ - │ un │ ·drum │ ·lung │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Pe │ - │ un │ ·drum │ ·lung │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Pe │ - │ un │ ·drum │ ·lung │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Pe │ - │ un │ ·drum │ ·lung │ .` |

## Câte-o dată.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Cât │ e │ -o │ ·dată │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Câ │ te │ -o │ ·dată │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Câ │ te │ -o │ ·dată │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Cât │ e │ -o │ ·dată │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Câte │ - │ o │ ·dată │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Cât │ e │ - │ o │ ·dată │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Cât │ e │ - │ o │ ·dată │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `C │ âte │ -o │ ·dat │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `C │ âte │ -o │ ·dat │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `C │ âte │ -o │ ·dat │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `C │ âte │ -o │ ·dat │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Cât │ e │ - │ o │ ·dată │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Câ │ te │ - │ o │ ·dată │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `C │ âte │ - │ o │ ·dată │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Cât │ e │ - │ o │ ·dată │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `C │ âte │ - │ o │ ·dat │ ă │ .` |

## Într-însul.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Într │ -însul │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Într │ -îns │ ul │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Într │ -îns │ ul │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Într │ -în │ sul │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦într-⟧ │ în │ sul │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦într-⟧ │ în │ sul │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Într │ - │ în │ sul │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Într │ - │ în │ sul │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Într │ - │ în │ s │ ul │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Într │ - │ în │ s │ ul │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Într │ - │ în │ s │ ul │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Într │ - │ în │ s │ ul │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Într │ - │ î │ ns │ ul │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `În │ tr │ - │ î │ ns │ ul │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Î │ ntr │ - │ î │ ns │ ul │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Î │ n │ tr │ - │ î │ ns │ ul │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Î │ n │ tr │ - │ î │ ns │ ul │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Î │ nt │ r │ - │ î │ ns │ ul │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Î │ nt │ r │ - │ î │ ns │ ul │ .` |

## La-nceput a fost cuvântul.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `La │ -nceput │ ·a·fost │ ·cuvântul │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `La │ -nceput │ ·a·fost │ ·cuvântul │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `La │ -nceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `La │ -nceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `La │ -nceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `La │ -nceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `La │ -nceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `La │ -n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `La │ -n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·La │ - │ nceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `La │ -n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `La │ -n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `La │ -n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·La │ - │ nceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `La │ -nceput │ · │ a │ ·fost │ ·cuvântul │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `La │ -n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `La │ -n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·La │ - │ nceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `La │ -nceput │ · │ a │ ·fost │ ·cuvântul │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `⟦^⟧ │ ⟦la-⟧ │ n │ ceput │ ·a·fost │ ·cuvântul │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `La │ - │ nceput │ · │ a │ ·fost │ ·cuvântul │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `⟦^⟧ │ ⟦la-⟧ │ n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·La │ - │ nce │ put │ ·a │ ·fost │ ·cuvântul │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·La │ - │ nce │ put │ ·a │ ·fost │ ·cuvântul │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·La │ - │ nce │ put │ ·a │ ·fost │ ·cuvânt │ ul │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `La │ -n │ ce │ put │ ·a │ ·fost │ ·cuv │ ânt │ ul │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `La │ - │ nce │ put │ ·a │ ·fost │ ·cu │ vânt │ ul │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `La │ -n │ ce │ put │ ·a │ ·fost │ ·cu │ v │ ânt │ ul │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 12 | ✓ | `La │ -n │ ce │ put │ ·a │ ·fost │ ·cu │ v │ â │ nt │ ul │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 12 | ✓ | `La │ -n │ ce │ put │ ·a │ ·fost │ ·cu │ v │ â │ nt │ ul │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `La │ - │ nce │ put │ ·a │ ·fost │ ·c │ uv │ â │ nt │ ul │ .` |
