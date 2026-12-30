# Inflection (one word, several forms)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## casă casa casei caselor

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·casă │ ·casa │ ·casei │ ·caselor` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `casă │ ·casa │ ·casei │ ·caselor` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·casă │ ·casa │ ·casei │ ·caselor` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `casă │ ·casa │ ·casei │ ·caselor` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `casă │ ·casa │ ·casei │ ·caselor` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `casă │ ·casa │ ·casei │ ·caselor` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `casă │ ·casa │ ·casei │ ·caselor` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·casă │ ·casa │ ·casei │ ·caselor` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `casă │ ·casa │ ·casei │ ·caselor` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `casă │ ·casa │ ·casei │ ·case │ lor` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `casă │ ·casa │ ·casei │ ·case │ lor` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `casă │ ·casa │ ·casei │ ·case │ lor` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·casă │ ·casa │ ·casei │ ·cas │ elor` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·casă │ ·casa │ ·casei │ ·case │ lor` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·casă │ ·casa │ ·case │ i │ ·case │ lor` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·cas │ elor` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·cas │ elor` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·cas │ elor` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·cas │ elor` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·cas │ elor` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·case │ lor` |

## copil copilul copilului copiilor

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `cop │ il │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `cop │ il │ ·copilul │ ·copilului │ ·copiilor` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `cop │ il │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `cop │ il │ ·copilul │ ·copilului │ ·copiilor` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `copil │ ·copilul │ ·copilulu │ i │ ·copii │ lor` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `copil │ ·copilul │ ·copilulu │ i │ ·copii │ lor` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `copil │ ·copilul │ ·copilulu │ i │ ·copii │ lor` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `cop │ il │ ·copil │ ul │ ·copil │ ului │ ·copi │ ilor` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `cop │ il │ ·cop │ il │ ul │ ·cop │ il │ ului │ ·cop │ i │ ilor` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `cop │ il │ ·cop │ il │ ul │ ·cop │ il │ ului │ ·cop │ i │ ilor` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `cop │ il │ ·cop │ il │ ul │ ·cop │ il │ ului │ ·cop │ i │ ilor` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 11 | ✓ | `cop │ il │ ·cop │ il │ ul │ ·cop │ il │ ului │ ·cop │ i │ ilor` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `cop │ il │ ·cop │ il │ ul │ ·cop │ il │ ului │ ·cop │ i │ ilor` |

## frumos frumoasă frumoși frumoaselor

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frum │ oaselor` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·frumos │ ·frumoasă │ ·frumoşi │ ·frumoase │ lor` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frumoase │ lor` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frum │ oaselor` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frumo │ aselor` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·frumos │ ·frumoasă │ ·frumoşi │ ·frumoase │ lor` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frumoase │ lor` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frum │ oaselor` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frumo │ aselor` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·frumos │ ·frumoasă │ ·frumoşi │ ·frumoase │ lor` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frumoase │ lor` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frum │ oaselor` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `f │ rumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `frumos │ ·frumoas │ ă │ ·frumoşi │ ·frumoase │ lor` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `frumos │ ·frumoas │ ă │ ·frumoşi │ ·frumoase │ lor` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `frumos │ ·frumoas │ ă │ ·frumoşi │ ·frumoase │ lor` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·frumos │ ·frumoasă │ ·frumo │ și │ ·frumo │ aselor` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·frumos │ ·frumoasă │ ·frumo │ și │ ·frumoase │ lor` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·frumos │ ·frumoasă │ ·frum │ o │ și │ ·frumoase │ lor` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `fr │ umos │ ·frumo │ asă │ ·frumo │ și │ ·frumo │ ase │ lor` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 13 | ✓ | `fr │ um │ os │ ·fr │ umo │ asă │ ·fr │ umo │ și │ ·fr │ umo │ as │ elor` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 14 | ✓ | `fr │ um │ os │ ·fr │ umo │ as │ ă │ ·fr │ umo │ și │ ·fr │ umo │ as │ elor` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 14 | ✓ | `fr │ um │ os │ ·fr │ umo │ as │ ă │ ·fr │ umo │ și │ ·fr │ umo │ as │ elor` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 14 | ✓ | `f │ rum │ os │ ·fr │ umo │ as │ ă │ ·fr │ umo │ și │ ·fr │ umo │ asel │ or` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 14 | ✓ | `f │ rum │ os │ ·fr │ umo │ as │ ă │ ·fr │ umo │ și │ ·fr │ umo │ asel │ or` |

## lucrez lucrăm lucraserăm lucrând

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·lucrez │ ·lucrăm │ ·lucrase │ răm │ ·lucrând` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·lucrez │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `lu │ crez │ ·lucrăm │ ·lucra │ serăm │ ·lucrând` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·lucrez │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `lucrez │ ·lucră │ m │ ·lucrase │ răm │ ·lucrând` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `lucrez │ ·lucră │ m │ ·lucrase │ răm │ ·lucrând` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·lucra │ ser │ ăm │ ·lucrând` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·luc │ ras │ erăm │ ·lucrând` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·lucra │ ser │ ăm │ ·lucrând` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·luc │ ras │ erăm │ ·lucrând` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·lucra │ ser │ ăm │ ·lucrând` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·luc │ ras │ erăm │ ·lucrând` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·luc │ ras │ erăm │ ·lucrând` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `luc │ rez │ ·lucră │ m │ ·lucra │ seră │ m │ ·lucrând` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `lu │ cre │ z │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `lu │ cre │ z │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `luc │ rez │ ·lucrăm │ ·luc │ ras │ er │ ăm │ ·lucrând` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `lu │ cre │ z │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `lu │ cre │ z │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `lu │ cre │ z │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `luc │ rez │ ·lucrăm │ ·luc │ ras │ er │ ăm │ ·lucrând` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `lu │ cre │ z │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·lucrez │ ·lucr │ ăm │ ·lucra │ seră │ m │ ·lucr │ ând` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `·luc │ rez │ ·lucr │ ăm │ ·luc │ raser │ ăm │ ·lucr │ ând` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `lu │ cre │ z │ ·lucr │ ăm │ ·lucr │ aser │ ăm │ ·lucr │ ând` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `lu │ cre │ z │ ·lucr │ ăm │ ·lucr │ aser │ ăm │ ·lucr │ ând` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 10 | ✓ | `·lucrez │ ·lu │ cr │ ăm │ ·lucra │ ser │ ăm │ ·lu │ cr │ ând` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `lu │ cre │ z │ ·lucr │ ăm │ ·luc │ ras │ er │ ăm │ ·lucr │ ând` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `lu │ cre │ z │ ·lucr │ ăm │ ·luc │ ra │ ser │ ăm │ ·lucr │ ând` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 15 | ✓ | `luc │ rez │ ·luc │ r │ ă │ m │ ·luc │ r │ aser │ ă │ m │ ·luc │ r │ â │ nd` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 16 | ✓ | `lu │ cre │ z │ ·luc │ r │ ă │ m │ ·luc │ ras │ er │ ă │ m │ ·luc │ r │ â │ nd` |

## știu știm știuserăm știind

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·ştiu │ ·ştim │ ·ştiu │ seră │ m │ ·ştiind` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `știu │ ·știm │ ·ști │ us │ erăm │ ·știind` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `ştiu │ ·ştim │ ·şti │ us │ erăm │ ·ştiind` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·ştiu │ ·ştim │ ·ştiu │ seră │ m │ ·ştiind` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `știu │ ·știm │ ·ști │ user │ ăm │ ·știind` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `ştiu │ ·ştim │ ·şti │ us │ erăm │ ·ştiind` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `ştiu │ ·ştim │ ·şti │ user │ ăm │ ·ştiind` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·ştiu │ ·ştim │ ·ştiu │ seră │ m │ ·ştiind` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `ştiu │ ·ştim │ ·şti │ us │ erăm │ ·ştiind` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `ști │ u │ ·știm │ ·ști │ user │ ăm │ ·știind` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `şti │ u │ ·ştim │ ·şti │ us │ erăm │ ·ştiind` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `şti │ u │ ·ştim │ ·şti │ useră │ m │ ·ştiind` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `ști │ u │ ·știm │ ·ști │ useră │ m │ ·știind` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `ști │ u │ ·știm │ ·ști │ user │ ăm │ ·știind` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `şti │ u │ ·ştim │ ·şti │ user │ ăm │ ·ştiind` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `ştiu │ ·şti │ m │ ·ştiu │ seră │ m │ ·ştiind` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `şti │ u │ ·ştim │ ·şti │ useră │ m │ ·ştiind` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `ști │ u │ ·știm │ ·ști │ useră │ m │ ·știind` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `ști │ u │ ·știm │ ·ști │ useră │ m │ ·știind` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `ştiu │ ·şti │ m │ ·ştiu │ seră │ m │ ·ştiind` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `şti │ u │ ·ştim │ ·şti │ useră │ m │ ·ştiind` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `şti │ u │ ·şti │ m │ ·ştiu │ seră │ m │ ·ştiind` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·știu │ ·ș │ tim │ ·ști │ user │ ăm │ ·ști │ ind` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·știu │ ·ști │ m │ ·știu │ seră │ m │ ·ști │ ind` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `ști │ u │ ·ș │ tim │ ·ști │ user │ ăm │ ·ști │ ind` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·știu │ · │ ști │ m │ ·știu │ ser │ ăm │ ·știi │ nd` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `ști │ u │ ·ș │ tim │ ·ști │ user │ ăm │ ·ști │ ind` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 15 | ✓ | `ș │ ti │ u │ · │ ș │ tim │ · │ ș │ ti │ user │ ăm │ · │ ș │ ti │ ind` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 15 | ✓ | `ș │ ti │ u │ · │ ș │ tim │ · │ ș │ ti │ user │ ăm │ · │ ș │ ti │ ind` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 15 | ✓ | `ști │ u │ · │ ș │ tim │ · │ ș │ t │ ius │ er │ ă │ m │ · │ ști │ ind` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 15 | ✓ | `ș │ ti │ u │ · │ ș │ tim │ · │ ș │ t │ iuser │ ă │ m· │ ș │ ti │ ind` |

## hotărăsc hotărâm hotărâserăm hotărând

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·hotărăsc │ ·hot │ ă │ râm │ ·hotărâse │ răm │ ·hotărând` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 9 | ✓ | `ho │ tă │ răsc │ ·hotărâ │ m │ ·hotărâ │ serăm │ ·hotăr │ ând` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 9 | ✓ | `hot │ ă │ răsc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotărând` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| [roen-64k](../tokenizers/roen-64k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ s │ erăm │ ·hotăr │ ând` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 10 | ✓ | `hot │ ă │ răsc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotărâ │ nd` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotăr │ ând` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotăr │ ând` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| [roen-96k](../tokenizers/roen-96k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ s │ erăm │ ·hotăr │ ând` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 10 | ✓ | `hot │ ă │ răsc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotărâ │ nd` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotăr │ ând` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotăr │ ând` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotăr │ ând` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| [roen-128k](../tokenizers/roen-128k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ s │ erăm │ ·hotăr │ ând` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotăr │ ând` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ s │ erăm │ ·hotăr │ ând` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·hot │ ără │ sc │ ·hotăr │ âm │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✓ | `·hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotărâ │ nd` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 12 | ✓ | `·hotărăsc │ ·hot │ ă │ râm │ ·hot │ ăr │ â │ seră │ m │ ·hot │ ă │ rând` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 14 | ✓ | `hot │ ără │ sc │ ·hot │ ăr │ âm │ ·hot │ ăr │ â │ ser │ ăm │ ·hot │ ăr │ ând` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 14 | ✓ | `hot │ ără │ sc │ ·hot │ ăr │ âm │ ·hot │ ăr │ â │ ser │ ăm │ ·hot │ ăr │ ând` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 15 | ✓ | `·hot │ ă │ ră │ sc │ ·hot │ ă │ râm │ ·hot │ ăr │ â │ seră │ m │ ·hot │ ă │ rând` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 15 | ✓ | `hot │ ăr │ ă │ sc │ ·hot │ ăr │ âm │ ·hot │ ăr │ â │ ser │ ăm │ ·hot │ ăr │ ând` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 15 | ✓ | `hot │ ăr │ ă │ sc │ ·hot │ ăr │ âm │ ·hot │ ăr │ â │ ser │ ăm │ ·hot │ ăr │ ând` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 15 | ✓ | `·hot │ ără │ sc │ ·ho │ tă │ râm │ ·ho │ tă │ râ │ ser │ ăm │ ·ho │ tă │ r │ ând` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 18 | ✓ | `hot │ ăr │ ă │ sc │ ·hot │ ăr │ â │ m │ ·hot │ ăr │ â │ ser │ ă │ m │ ·hot │ ăr │ â │ nd` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 21 | ✓ | `hot │ ă │ r │ ă │ sc │ ·hot │ ă │ r │ âm │ ·hot │ ă │ r │ â │ ser │ ă │ m │ ·hot │ ă │ r │ â │ nd` |

## țară țara țării țărilor

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `țară │ ·țara │ ·țării │ ·țărilor` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `țară │ ·țara │ ·țării │ ·țărilor` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `ț │ ară │ ·țara │ ·țării │ ·țărilor` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `ţ │ ară │ ·ţara │ ·ţării │ ·ţărilor` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `ț │ ară │ ·țara │ ·țării │ ·țărilor` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `ț │ ară │ ·țara │ ·țării │ ·țărilor` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `ţ │ ară │ ·ţara │ ·ţării │ ·ţărilor` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `ț │ ară │ ·țara │ ·țării │ ·țărilor` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `ț │ ară │ ·țara │ ·țării │ ·țărilor` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţări │ lor` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·țară │ ·țara │ ·țării │ ·ț │ ărilor` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·țară │ ·țara │ ·țării │ ·țări │ lor` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `ţar │ ă │ ·ţara │ ·ţării │ ·ţări │ lor` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `ţar │ ă │ ·ţara │ ·ţării │ ·ţări │ lor` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·țară │ ·țara │ ·țări │ i │ ·țări │ lor` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `ț │ ară │ ·ț │ ara │ ·ță │ rii │ ·ță │ rilor` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `ț │ ară │ ·ț │ ara │ ·ț │ ării │ ·ț │ ărilor` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 15 | ✓ | `ț │ ar │ ă │ · │ ț │ ara │ · │ ț │ ă │ rii │ · │ ț │ ă │ ril │ or` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 15 | ✓ | `ț │ ar │ ă │ · │ ț │ ara │ · │ ț │ ă │ rii │ · │ ț │ ă │ ril │ or` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 16 | ✓ | `ț │ ar │ ă │ · │ ț │ ara │ · │ ț │ ă │ ri │ i │ · │ ț │ ă │ ril │ or` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 16 | ✓ | `ț │ ar │ ă │ · │ ț │ ara │ · │ ț │ ă │ ri │ i │ · │ ț │ ă │ ril │ or` |

## pădure pădurea pădurii pădurilor

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·pădure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·pădure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·pădure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `pădure │ ·pădure │ a │ ·pădurii │ ·păduri │ lor` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·pădure │ ·pădure │ a │ ·pădur │ ii │ ·pădur │ ilor` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `pă │ dur │ e │ ·pădure │ a │ ·pădurii │ ·păduri │ lor` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `pă │ dur │ e │ ·pădure │ a │ ·pădurii │ ·păduri │ lor` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·pădure │ ·pă │ du │ rea │ ·pă │ du │ rii │ ·pă │ d │ urilor` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 12 | ✓ | `p │ ăd │ ure │ ·pă │ d │ urea │ ·pă │ dur │ ii │ ·pă │ dur │ ilor` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 12 | ✓ | `·pă │ dur │ e │ ·pă │ du │ rea │ ·pă │ du │ rii │ ·pă │ d │ urilor` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 12 | ✓ | `pă │ dure │ ·pă │ dure │ a │ ·pă │ du │ rii │ ·pă │ du │ ri │ lor` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 16 | ✓ | `p │ ă │ d │ ure │ ·p │ ă │ d │ urea │ ·p │ ă │ dur │ ii │ ·p │ ă │ dur │ ilor` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 16 | ✓ | `p │ ă │ d │ ure │ ·p │ ă │ d │ urea │ ·p │ ă │ dur │ ii │ ·p │ ă │ dur │ ilor` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 17 | ✓ | `p │ ă │ d │ ure │ ·p │ ă │ d │ ure │ a │ ·p │ ă │ dur │ ii │ ·p │ ă │ dur │ ilor` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 17 | ✓ | `p │ ă │ d │ ure │ ·p │ ă │ d │ ure │ a │ ·p │ ă │ dur │ ii │ ·p │ ă │ dur │ ilor` |
