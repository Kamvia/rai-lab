# Clitics: basics

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## S-a dus acasă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `S-a │ ·dus │ ·acasă.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `S-a │ ·dus │ ·acasă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `S │ -a │ ·dus │ ·acas │ ă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `S │ -a │ ·dus │ ·acas │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `S │ -a │ ·dus │ ·acas │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `S │ -a │ ·dus │ ·ac │ asă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `S │ -a │ ·dus │ ·ac │ as │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `S │ -a │ ·dus │ ·ac │ as │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `S │ -a │ ·dus │ ·ac │ as │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `S │ - │ a │ ·dus │ ·ac │ asă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `S │ -a │ ·d │ us │ ·ac │ as │ ă │ .` |

## L-am văzut ieri.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `L-am │ ·văzut │ ·ieri │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧⟦l-am⟧ │ ·văzut │ ·ieri │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦l-am⟧ │ ·văzut │ ·ieri │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `L │ - │ am │ ·vă │ zut │ ·ieri │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `L │ -am │ ·v │ ă │ zut │ ·i │ eri │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `L │ -am │ ·v │ ă │ z │ ut │ ·i │ eri │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `L │ -am │ ·v │ ă │ z │ ut │ ·i │ eri │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `L │ -am │ ·v │ ă │ z │ ut │ · │ ieri │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `L │ - │ am │ ·v │ ă │ z │ ut │ ·i │ eri │ .` |

## Nu mi-a spus nimic.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Nu │ ·mi-a·spus │ ·nimic.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Nu │ ·mi-a·spus │ ·nimic.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Nu │ ⟦mi-a⟧·spus │ ·nimic.` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Nu │ ⟦mi-a⟧ │ ·spus │ ·nimic │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·nim │ ic │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·nim │ ic │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·nim │ ic │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·nim │ ic │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·n │ imic │ .` |

## Într-o zi de vară.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Într-o │ ·zi·de │ ·vară │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Într-o │ ·zi·de │ ·vară │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧⟦într-o⟧ │ ·zi·de │ ·vară │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦într-o⟧ │ ·zi │ ·de │ ·vară │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·vară │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Într │ -o │ ·zi │ ·de │ · │ vară │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·vară │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Într │ -o │ ·zi │ ·de │ · │ vară │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·vară │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Într │ -o │ ·zi │ ·de │ · │ vară │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·vară │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·vară │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `În │ tr │ -o │ ·zi │ ·de │ ·var │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·var │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `Î │ n │ tr │ -o │ ·zi │ ·de │ ·var │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `Î │ n │ tr │ -o │ ·zi │ ·de │ ·var │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Î │ nt │ r │ -o │ ·zi │ ·de │ ·var │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Î │ ntr │ - │ o │ ·zi │ ·de │ ·var │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `Î │ nt │ r │ - │ o │ ·zi │ ·de │ ·var │ ă │ .` |

## N-am timp acum.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `N-am │ ·timp │ ·acum.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧⟦n-am⟧ │ ·timp │ ·acum.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `N │ -am │ ·timp │ ·acum.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦n-am⟧ │ ·timp │ ·acum │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `N │ - │ am │ ·timp │ ·acum │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `N │ -am │ ·tim │ p │ ·ac │ um │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `N │ - │ am │ ·tim │ p │ ·ac │ um │ .` |

## Să-și ia haina.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Să │ -și │ ·ia │ ·haina │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦să-și⟧ │ ·ia │ ·haina │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Să │ -și │ ·ia │ ·haina │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Să │ -și │ ·ia │ ·haina │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Să │ -și │ ·ia │ ·haina │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Să │ -și │ ·ia │ ·haina │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦să-și⟧ │ ·ia │ ·haina │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Să │ - │ şi │ ·ia │ ·haina │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Să │ - │ şi │ ·ia │ ·haina │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Să │ - │ şi │ ·ia │ ·haina │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `S │ ă │ -și │ ·ia │ ·h │ aina │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Să │ - │ și │ ·ia │ ·hai │ na │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Să │ - │ și │ ·ia │ ·ha │ ina │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Să │ - │ și │ ·ia │ ·ha │ ina │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `Să │ -şi │ · │ i │ a │ ·hain │ a │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `Să │ -şi │ · │ i │ a │ ·hain │ a │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `Să │ -şi │ · │ i │ a │ ·hain │ a │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `S │ ă │ - │ și │ ·ia │ ·h │ aina │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `S │ ă │ - │ și │ ·ia │ ·h │ aina │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `S │ ă │ - │ și │ ·ia │ ·h │ aina │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `S │ ă │ - │ și │ ·ia │ ·ha │ ina │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Să │ - │ și │ ·i │ a │ ·ha │ ina │ .` |

## Spune-mi-o!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Sp │ une │ -mi │ -o │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Sp │ une │ -mi │ -o │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Spune │ - │ mi │ - │ o │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Spune │ - │ mi │ - │ o │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Spune │ - │ mi │ - │ o │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Sp │ une │ -m │ i │ -o │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Sp │ une │ -m │ i │ -o │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Spune │ - │ mi │ - │ o │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Sp │ une │ - │ mi │ - │ o │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Sp │ une │ - │ mi │ - │ o │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Sp │ une │ - │ mi │ - │ o │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Spun │ e │ - │ mi │ - │ o │ !` |

## Dându-i-le, a plecat.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `D │ ându-i │ -le │ ,·a │ ·plecat │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `D │ ându-i │ -le │ ,·a │ ·plecat │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `D │ ându-i │ -le │ ,·a │ ·plecat │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·ple │ cat │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `D │ ând │ u │ -i │ -le │ , │ ·a │ ·ple │ cat │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `D │ ând │ u │ -i │ -le │ , │ ·a │ ·ple │ cat │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `D │ â │ nd │ u │ -i │ -le │ ,·a │ ·ple │ cat │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 11 | ✓ | `D │ ându │ - │ i │ - │ le │ , │ · │ a │ ·plecat │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 11 | ✓ | `D │ ându │ - │ i │ - │ le │ , │ · │ a │ ·plecat │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 11 | ✓ | `D │ ându │ - │ i │ - │ le │ , │ · │ a │ ·plecat │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `D │ â │ nd │ u │ - │ i- │ le │ ,·a │ ·ple │ cat │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `D │ ându │ - │ i │ - │ le │ , │ ·a │ ·ple │ cat │ .` |

## Ce-ai făcut?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Ce │ - │ ai │ ·făcut │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Ce │ - │ ai │ ·făcut │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Ce │ - │ ai │ ·f │ ă │ cut │ ?` |

## Dintr-un oraș mic.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Dintr │ -un │ ·oraş │ ·mic.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Dintr │ -un │ ·oraș │ ·mic.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦dintr-un⟧ │ ·oraș │ ·mic.` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦dintr-un⟧ │ ·oraș │ ·mic │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Dintr │ -un │ ·oraș │ ·mic │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Dintr │ -un │ ·oraș │ ·mic │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Dintr │ -un │ ·oraș │ ·mic │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Din │ tr │ -un │ ·oraș │ ·mic │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Dintr │ - │ un │ ·oraş │ ·mic │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Dintr │ - │ un │ ·oraş │ ·mic │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Dintr │ - │ un │ ·oraş │ ·mic │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Din │ tr │ -un │ ·oraș │ ·mic │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `D │ intr │ -un │ ·ora │ ș │ ·mic │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `D │ intr │ -un │ ·ora │ ș │ ·mic │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `D │ intr │ -un │ ·ora │ ș │ ·mic │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Din │ tr │ - │ un │ ·oraș │ ·mic │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Din │ tr │ - │ un │ ·oraș │ ·mic │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Din │ tr │ - │ un │ ·oraș │ ·mic │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Din │ tr │ - │ un │ ·oraș │ ·mic │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `D │ intr │ - │ un │ ·ora │ ș │ ·mic │ .` |

## M-aș duce mâine.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `M │ -aș │ ·duce │ ·mâine │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦m-aș⟧ │ ·duce │ ·mâine │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `M │ -aș │ ·duce │ ·mâine │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `M │ -aș │ ·duce │ ·mâine │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `M │ -aș │ ·duce │ ·mâine │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `M │ -aș │ ·duce │ ·mâine │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦m-aș⟧ │ ·duce │ ·mâine │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·M │ - │ aş │ ·duce │ ·mâine │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `M │ -aş │ ·duce │ ·mâin │ e │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·M │ - │ aş │ ·duce │ ·mâine │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `M │ -aş │ ·duce │ ·mâin │ e │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·M │ - │ aş │ ·duce │ ·mâine │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `M │ -aş │ ·duce │ ·mâin │ e │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·M │ - │ aș │ ·duce │ ·mâine │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·M │ - │ aș │ ·duce │ ·mâin │ e │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·mâ │ ine │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·mâ │ ine │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·mâ │ ine │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·M │ - │ a │ ș │ ·duce │ ·mâ │ ine │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `M │ - │ a │ ș │ ·duce │ ·mâ │ ine │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·m │ â │ ine │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·m │ â │ ine │ .` |

## I-am dat cartea.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦i-am⟧·dat │ ·cartea │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦i-am⟧ │ ·dat │ ·cartea │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `I │ -am │ ·dat │ ·carte │ a │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `I │ -am │ ·dat │ ·carte │ a │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `I │ -am │ ·dat │ ·carte │ a │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `I │ -am │ ·dat │ ·cart │ ea │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `I │ -am │ ·dat │ ·carte │ a │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `I │ -am │ ·dat │ ·cart │ ea │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `I │ -am │ ·dat │ ·cart │ ea │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `I │ - │ am │ ·dat │ ·cart │ ea │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `I │ - │ am │ ·dat │ ·carte │ a │ .` |
