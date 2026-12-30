# Names and places

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Ștefan cel Mare

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `Ștefan │ ·cel·Mare` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `Ștefan │ ·cel·Mare` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `Ştefan │ ·cel·Mare` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `Ștefan │ ·cel │ ·Mare` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·Ştefan │ ·cel │ ·Mare` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Ștefan │ ·cel │ ·Mare` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `Ștefan │ ·cel │ ·Mare` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·Ştefan │ ·cel │ ·Mare` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Ștefan │ ·cel │ ·Mare` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·Ştefan │ ·cel │ ·Mare` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·Ștefan │ ·cel │ ·Mare` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Ş │ tefan │ ·cel │ ·Mare` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Ș │ tefan │ ·cel │ ·Mare` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `Ș │ tefan │ ·cel │ ·Mare` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `‹C8› │ ‹98› │ tefan │ ·cel │ ·Mare` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Ș │ te │ fan │ ·cel │ ·Mare` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `‹C8› │ ‹98› │ tefan │ ·cel │ ·Mare` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Ș │ te │ fan │ ·cel │ ·Mare` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `‹C8› │ ‹98› │ te │ fan │ ·cel │ ·Mare` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `‹C8› │ ‹98› │ te │ fan │ ·cel │ ·Mare` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `· │ ‹C8› │ ‹98› │ tefan │ ·cel │ ·Mare` |

## Mihai Eminescu

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 1 | ✓ | `Mihai·Eminescu` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 1 | ✓ | `Mihai·Eminescu` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·Mihai │ ·Eminescu` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·Mihai │ ·Eminescu` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·Mihai │ ·Eminescu` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `Mihai │ ·Eminescu` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·Mihai │ ·Eminescu` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·Mihai │ ·Eminescu` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·Mihai │ ·Eminescu` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `Mihai │ ·Eminesc │ u` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `Mihai │ ·Eminesc │ u` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `Mihai │ ·Eminesc │ u` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `Mih │ ai │ ·Em │ inescu` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `M │ ih │ ai │ ·Emin │ escu` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Mih │ ai │ ·Em │ ines │ cu` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Mi │ hai │ ·E │ mines │ cu` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `M │ ih │ ai │ ·Emin │ esc │ u` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `M │ ih │ ai │ ·Emin │ esc │ u` |

## Cluj-Napoca

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `Cluj │ -Napoca` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·Cluj │ - │ Napoca` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `C │ luj │ -Napoca` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `C │ luj │ -Napoca` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·Cluj │ - │ Napoca` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·Cluj │ - │ Napoca` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·Cluj │ - │ Napoca` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·Cluj │ - │ Napoca` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·Cluj │ - │ Napoca` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Cluj │ - │ Napoc │ a` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Cluj │ - │ Napoc │ a` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Cluj │ - │ Napoc │ a` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Cl │ uj │ -N │ ap │ oca` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Cl │ uj │ -N │ ap │ oca` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Cl │ uj │ -N │ ap │ oca` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Cl │ uj │ - │ Nap │ oca` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Clu │ j │ - │ Na │ poca` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `C │ lu │ j │ -N │ ap │ oca` |

## Bistrița-Năsăud

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·Bistriţa │ - │ Năsăud` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Bi │ strița │ -Năsăud` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·Bistriţa │ - │ Năsăud` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Bist │ rița │ -Năsăud` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·Bistriţa │ - │ Năsăud` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `B │ ist │ rița │ -Năsăud` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `B │ ist │ riţa │ -Năsăud` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `B │ ist │ rița │ -Năsăud` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `B │ ist │ riţa │ -Năsăud` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `B │ istri │ ţa │ -Năsăud` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `B │ ist │ riţa │ -Năsăud` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `B │ istri │ ţa │ -Năsăud` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Bistriţ │ a │ -N │ ăsăud` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `B │ ist │ riţa │ -Năsăud` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `B │ i │ str │ iţa │ -N │ ăsăud` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `B │ i │ str │ iţa │ -N │ ăsăud` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `B │ istri │ ţa │ -N │ ă │ săud` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `B │ istri │ ța │ -N │ ă │ săud` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `B │ istri │ ța │ -N │ ă │ săud` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `B │ istri │ ţa │ -N │ ă │ săud` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Bistri │ ța │ - │ N │ ăsă │ ud` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `B │ istri │ ţa │ -N │ ă │ să │ ud` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `B │ istri │ ța │ -N │ ă │ să │ ud` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Bistri │ ța │ - │ N │ ă │ să │ ud` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `B │ ist │ ri │ ța │ -N │ ă │ să │ ud` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Bistri │ ța │ - │ N │ ă │ s │ ă │ ud` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `B │ ist │ ri │ ța │ -N │ ă │ s │ ă │ ud` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `B │ ist │ ri │ ța │ - │ N │ ă │ să │ ud` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `B │ ist │ ri │ ț │ a │ -N │ ă │ s │ ă │ ud` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `B │ ist │ ri │ ț │ a │ -N │ ă │ s │ ă │ ud` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `B │ ist │ ri │ ț │ a- │ N │ ă │ s │ ă │ ud` |

## Târgu Mureș

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·Târgu │ ·Mureş` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `Târgu │ ·Mureş` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·Târgu │ ·Mureş` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `Târgu │ ·Mureş` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·Târgu │ ·Mureş` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `Târgu │ ·Mureş` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·Târgu │ ·Mureș` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `Târ │ gu │ ·Mureș` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `Târ │ gu │ ·Mureş` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Târ │ gu │ ·Mureș` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `Târ │ gu │ ·Mureș` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Târ │ gu │ ·Mureş` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `Târ │ gu │ ·Mureş` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Târ │ gu │ ·Mureș` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Târ │ gu │ ·Mureş` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Târ │ gu │ ·Mureş` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Târ │ gu │ ·Mureş` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Târ │ gu │ ·Mureş` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·Târgu │ ·M │ ureș` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `T │ âr │ gu │ ·Mureş` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `T │ âr │ gu │ ·Mureș` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `T │ âr │ gu │ ·Mureş` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `T │ âr │ gu │ ·Mureș` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `T │ âr │ gu │ ·Mureș` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·Târgu │ ·Mur │ e │ ș` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `T │ âr │ gu │ ·Mure │ ș` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `T │ âr │ gu │ ·Mure │ ș` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `T │ âr │ gu │ ·M │ ure │ ș` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `T │ âr │ gu │ ·M │ ure │ ș` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `T │ â │ rg │ u │ ·M │ ure │ ș` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `T │ â │ rg │ u │ ·M │ ure │ ș` |

## Dunărea

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 1 | ✓ | `Dunărea` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 1 | ✓ | `Dunărea` |
| [roen-96k](../tokenizers/roen-96k.md) | 1 | ✓ | `Dunărea` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 1 | ✓ | `·Dunărea` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 1 | ✓ | `Dunărea` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 1 | ✓ | `Dunărea` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 1 | ✓ | `Dunărea` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 1 | ✓ | `Dunărea` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 1 | ✓ | `Dunărea` |
| [roen-128k](../tokenizers/roen-128k.md) | 1 | ✓ | `Dunărea` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 1 | ✓ | `Dunărea` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 1 | ✓ | `·Dunărea` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 1 | ✓ | `Dunărea` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 1 | ✓ | `Dunărea` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 1 | ✓ | `Dunărea` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `· │ Dunărea` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 2 | ✓ | `Dun │ ărea` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `D │ ună │ rea` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `D │ ună │ rea` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `D │ ună │ rea` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `D │ ună │ rea` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `D │ ună │ rea` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `D │ ună │ rea` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `D │ ună │ rea` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 3 | ✓ | `Dun │ ă │ rea` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·Du │ nă │ rea` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·Dun │ ă │ rea` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `Dun │ ă │ rea` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·Dun │ ă │ rea` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `D │ un │ ă │ rea` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `D │ un │ ă │ rea` |

## Munții Făgăraș

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `Munţii │ ·Făgăraş` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `Munţii │ ·Făgăraş` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `Mun │ ții │ ·Făgăraș` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `Mun │ ţii │ ·Făgăraş` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `Munţi │ i │ ·Făgăraş` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Mun │ ții │ ·Făgăraș` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `Mun │ ții │ ·Făgăraș` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Mun │ ţii │ ·Făgăraş` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `Mun │ ţii │ ·Făgăraş` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `Munţi │ i │ ·Făgăraş` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `Munţii │ ·Făgă │ raş` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Munții │ ·Făgă │ raș` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Munții │ ·Făgă │ raș` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Mun │ ții │ ·Făgăraș` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Mun │ ţii │ ·Făgăraş` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `Munţi │ i │ ·Făgăraş` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Mun │ ţii │ ·Făgăraş` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `· │ Munţii │ · │ Făgăraş` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Mun │ ţii │ ·Făgă │ raş` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Mun │ ții │ ·Făgă │ raș` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `· │ Munţii │ · │ Făgăraş` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `· │ Munţii │ · │ Făgăraş` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Mun │ ții │ ·Fă │ găr │ aș` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Mun │ ții │ ·F │ ăg │ ăra │ ș` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Mun │ ții │ ·F │ ă │ gă │ ra │ ș` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Mun │ ții │ ·F │ ă │ g │ ă │ ra │ ș` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `M │ un │ ții │ ·F │ ă │ g │ ă │ ra │ ș` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Mun │ ț │ ii │ ·F │ ă │ g │ ă │ ra │ ș` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `Mun │ ț │ ii │ ·F │ ă │ g │ ă │ ra │ ș` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `M │ un │ ț │ ii │ ·F │ ă │ g │ ă │ ra │ ș` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `M │ un │ ț │ ii │ ·F │ ă │ g │ ă │ ra │ ș` |

## Iași

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 1 | ✓ | `·Iaşi` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 1 | ✓ | `Iași` |
| [roen-96k](../tokenizers/roen-96k.md) | 1 | ✓ | `Iaşi` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 1 | ✓ | `Iaşi` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 1 | ✓ | `·Iaşi` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 1 | ✓ | `Iași` |
| [roen-128k](../tokenizers/roen-128k.md) | 1 | ✓ | `Iaşi` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 1 | ✓ | `Iaşi` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 1 | ✓ | `·Iaşi` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 1 | ✓ | `Iaşi` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 1 | ✓ | `Iaşi` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 1 | ✓ | `·Iași` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 1 | ✓ | `·Iași` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `I │ ași` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `I │ aşi` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `Ia │ şi` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `I │ ași` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `I │ ași` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `Ia │ şi` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `Ia │ și` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `I │ ași` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `Ia │ şi` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 2 | ✓ | `Ia │ și` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 2 | ✓ | `Ia │ și` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·Ia │ și` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 2 | ✓ | `Ia │ și` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `I │ a │ şi` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `I │ a │ şi` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 3 | ✓ | `I │ a │ și` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `I │ a │ și` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 3 | ✓ | `I │ a │ și` |

## Timișoara

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 1 | ✓ | `Timişoara` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 1 | ✓ | `·Timişoara` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 1 | ✓ | `Timișoara` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 1 | ✓ | `Timișoara` |
| [roen-96k](../tokenizers/roen-96k.md) | 1 | ✓ | `Timişoara` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 1 | ✓ | `Timişoara` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 1 | ✓ | `·Timişoara` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 1 | ✓ | `Timișoara` |
| [roen-128k](../tokenizers/roen-128k.md) | 1 | ✓ | `Timişoara` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 1 | ✓ | `Timişoara` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 1 | ✓ | `·Timişoara` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 1 | ✓ | `Timişoara` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 1 | ✓ | `Timişoara` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 1 | ✓ | `·Timișoara` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 1 | ✓ | `·Timișoara` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 1 | ✓ | `·Timișoara` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `Tim │ ișoara` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `Timişoar │ a` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `Timişoar │ a` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `T │ imişoara` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `T │ imișoara` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `T │ imișoara` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `Timişoar │ a` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `T │ imiş │ oara` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `T │ imiș │ oara` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 3 | ✓ | `Tim │ iș │ oara` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `T │ imi │ ș │ oara` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Tim │ i │ ș │ o │ ara` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `T │ imi │ ș │ o │ ara` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Tim │ i │ ș │ o │ ara` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Tim │ i │ ș │ o │ ara` |

## Constanța

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 1 | ✓ | `·Constanţa` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 1 | ✓ | `Constanța` |
| [roen-96k](../tokenizers/roen-96k.md) | 1 | ✓ | `Constanţa` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 1 | ✓ | `·Constanţa` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 1 | ✓ | `Constanţa` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 1 | ✓ | `Constanța` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 1 | ✓ | `Constanța` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 1 | ✓ | `Constanța` |
| [roen-128k](../tokenizers/roen-128k.md) | 1 | ✓ | `Constanţa` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 1 | ✓ | `Constanţa` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 1 | ✓ | `·Constanţa` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 1 | ✓ | `Constanţa` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 1 | ✓ | `Constanţa` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 1 | ✓ | `·Constanța` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 1 | ✓ | `·Constanța` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 1 | ✓ | `·Constanța` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `Con │ stanța` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `Con │ stanţa` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `Constanţ │ a` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `Constan │ ţa` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `Constan │ ța` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `Con │ stanța` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `Con │ stanţa` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `Constanţ │ a` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `Constanţ │ a` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `Con │ stan │ ța` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 3 | ✓ | `Con │ stan │ ța` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `Const │ an │ ța` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `Const │ an │ ț │ a` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `Const │ an │ ț │ a` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `Con │ stan │ ț │ a` |
