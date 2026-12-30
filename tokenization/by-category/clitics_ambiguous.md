# Clitic or not: same letters, different words (ia / i-a, sa / s-a)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Ia cartea. I-a dat cartea.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Ia │ ·cartea │ .⟦^⟧ │ ⟦i-a⟧·dat │ ·cartea │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `Ia │ ·cartea │ .·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `Ia │ ·cartea │ .·I │ -a │ ·dat │ ·cartea │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ⟦^⟧ │ ⟦i-a⟧ │ ·dat │ ·cartea │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·Ia │ ·cartea │ . │ ·I │ - │ a │ ·dat │ ·cartea │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·Ia │ ·cartea │ . │ ·I │ - │ a │ ·dat │ ·cartea │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·Ia │ ·cartea │ . │ ·I │ - │ a │ ·dat │ ·cartea │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Ia │ ·cart │ ea │ .·I │ -a │ ·dat │ ·cart │ ea │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `Ia │ ·cart │ ea │ .·I │ -a │ ·dat │ ·cart │ ea │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·Ia │ ·cartea │ . │ ·I │ - │ a │ ·dat │ ·cartea │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `·Ia │ ·cartea │ . │ ·I │ - │ a │ ·dat │ ·cartea │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✓ | `·I │ a │ ·cartea │ . │ ·I │ - │ a │ ·dat │ ·cartea │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 11 | ✓ | `I │ a │ ·carte │ a │ . │ ·I │ -a │ ·dat │ ·carte │ a │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 11 | ✓ | `I │ a │ ·carte │ a │ . │ ·I │ -a │ ·dat │ ·carte │ a │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 11 | ✓ | `I │ a │ ·carte │ a │ . │ ·I │ -a │ ·dat │ ·carte │ a │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `I │ a │ ·cart │ ea │ . │ ·I │ -a │ ·dat │ ·cart │ ea │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `I │ a │ ·carte │ a │ . │ ·I │ -a │ ·dat │ ·carte │ a │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `I │ a │ ·cart │ ea │ . │ ·I │ -a │ ·dat │ ·cart │ ea │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `Ia │ ·carte │ a │ . │ ·I │ - │ a │ ·dat │ ·carte │ a │ .` |

## Casa sa. S-a dus acasă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Casa │ ·sa │ .·S-a │ ·dus │ ·acasă.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Casa │ ·sa │ .·S-a │ ·dus │ ·acasă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Casa │ ·sa │ .⟦^⟧⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `Casa │ ·sa │ . │ ⟦^⟧ │ ⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·acasă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 9 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acas │ ă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·acasă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 9 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acas │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·acasă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 9 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acas │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·ac │ asă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `Casa │ ·sa │ .·S │ -a │ ·dus │ ·ac │ as │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·acasă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `·Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·acasă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·acasă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `Casa │ ·sa │ .·S │ -a │ ·d │ us │ ·ac │ as │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·ac │ asă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `C │ asa │ ·sa │ . │ ·S │ -a │ ·dus │ ·ac │ as │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `C │ asa │ ·sa │ . │ ·S │ -a │ ·dus │ ·ac │ as │ ă │ .` |

## Merg la mare. L-a văzut.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Merg │ ·la·mare │ .·L │ -a │ ·văzut │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Merg │ ·la·mare │ .·L │ -a │ ·văzut │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Merg │ ·la·mare │ .⟦^⟧ │ ⟦l-a⟧ │ ·văzut │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ⟦^⟧ │ ⟦l-a⟧ │ ·văzut │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 9 | ✓ | `Mer │ g │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 9 | ✓ | `Mer │ g │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·Merg │ ·la │ ·mare │ . │ ·L │ - │ a │ ·văzut │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·Merg │ ·la │ ·mare │ . │ ·L │ - │ a │ ·văzut │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `·Merg │ ·la │ ·mare │ . │ ·L │ - │ a │ ·văzut │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·Merg │ ·la │ ·mare │ . │ ·L │ - │ a │ ·văzut │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 10 | ✓ | `· │ Merg │ ·la │ ·mare │ . │ ·L │ - │ a │ ·văzut │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 10 | ✓ | `·Mer │ g │ ·la │ ·mare │ . │ ·L │ - │ a │ ·văzut │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `M │ erg │ ·la │ ·mare │ . │ ·L │ -a │ ·v │ ă │ zut │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 11 | ✓ | `M │ erg │ ·la │ ·mare │ .·L │ -a │ ·v │ ă │ z │ ut │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `M │ erg │ ·la │ ·mare │ .·L │ -a │ ·v │ ă │ z │ ut │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `Mer │ g │ ·la │ ·mare │ . │ ·L │ - │ a │ ·vă │ zut │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 12 | ✓ | `M │ erg │ ·la │ ·mare │ . │ ·L │ -a │ ·v │ ă │ z │ ut │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 12 | ✓ | `M │ erg │ ·la │ ·mare │ . │ ·L │ -a │ ·v │ ă │ z │ ut │ .` |

## Mama. M-am dus.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Mama │ .·M-am │ ·dus │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Mama │ .·M-am │ ·dus │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Mama │ .⟦^⟧⟦m-am⟧ │ ·dus │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `Mama │ . │ ⟦^⟧ │ ⟦m-am⟧ │ ·dus │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Mama │ .·M │ -am │ ·d │ us │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Mama │ .·M │ - │ am │ ·dus │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Mama │ . │ ·M │ - │ am │ ·dus │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Mama │ . │ ·M │ - │ am │ ·dus │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Mama │ . │ ·M │ - │ am │ ·dus │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `M │ ama │ . │ ·M │ -am │ ·dus │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `M │ ama │ . │ ·M │ -am │ ·dus │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `M │ ama │ . │ ·M │ -am │ ·dus │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Mama │ . │ ·M │ - │ am │ ·dus │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Mama │ . │ ·M │ - │ am │ ·dus │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Mama │ . │ ·M │ - │ am │ ·dus │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Mama │ . │ ·M │ - │ am │ ·dus │ .` |

## Nea Ion. Ne-a sunat.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Nea │ ·Ion │ .·Ne │ -a │ ·sunat │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Nea │ ·Ion │ .·Ne │ -a │ ·sunat │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Nea │ ·Ion │ .⟦^⟧ │ ⟦ne-a⟧ │ ·sunat │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ⟦^⟧ │ ⟦ne-a⟧ │ ·sunat │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `N │ ea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Nea │ ·Ion │ . │ ·Ne │ - │ a │ ·sunat │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Nea │ ·Ion │ . │ ·Ne │ - │ a │ ·sunat │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·Ne │ a │ ·Ion │ . │ ·Ne │ - │ a │ ·sunat │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sun │ at │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sun │ at │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sun │ at │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sun │ at │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sun │ at │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·Ne │ a │ ·Ion │ . │ ·Ne │ - │ a │ ·sunat │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `·Ne │ a │ ·Ion │ . │ ·Ne │ - │ a │ ·sunat │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ - │ a │ ·sun │ at │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✓ | `·Ne │ a │ ·Ion │ . │ ·Ne │ - │ a │ ·suna │ t │ .` |

## Vă rog. V-a sunat cineva.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `Vă │ ·rog │ .·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `Vă │ ·rog │ .·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `Vă │ ·rog │ .⟦^⟧ │ ⟦v-a⟧ │ ·sunat │ ·cineva │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `Vă │ ·rog │ . │ ⟦^⟧ │ ⟦v-a⟧ │ ·sunat │ ·cineva │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·Vă │ ·rog │ . │ ·V │ - │ a │ ·sunat │ ·cineva │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·Vă │ ·rog │ . │ ·V │ - │ a │ ·sunat │ ·cineva │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·Vă │ ·rog │ . │ ·V │ - │ a │ ·sunat │ ·cineva │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·Vă │ ·rog │ . │ ·V │ - │ a │ ·sunat │ ·cineva │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `·Vă │ ·rog │ . │ ·V │ - │ a │ ·sunat │ ·cineva │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `V │ ă │ ·rog │ .·V │ -a │ ·sun │ at │ ·cine │ va │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `V │ ă │ ·rog │ .·V │ -a │ ·sun │ at │ ·cine │ va │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✓ | `·Vă │ ·rog │ . │ ·V │ - │ a │ ·suna │ t │ ·cineva │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `V │ ă │ ·rog │ . │ ·V │ -a │ ·sun │ at │ ·cine │ va │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `V │ ă │ ·rog │ . │ ·V │ -a │ ·sun │ at │ ·cine │ va │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 12 | ✓ | `V │ ă │ ·ro │ g │ . │ ·V │ -a │ ·sun │ at │ ·cine │ va │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 12 | ✓ | `V │ ă │ ·rog │ . │ ·V │ - │ a │ ·sun │ at │ ·cine │ va │ .` |

## Sau poate. S-au dus.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Sau │ ·poate │ .·S-au │ ·dus │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Sau │ ·poate │ .·S-au │ ·dus │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Sau │ ·poate │ .⟦^⟧⟦s-au⟧ │ ·dus │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `Sau │ ·poate │ . │ ⟦^⟧ │ ⟦s-au⟧ │ ·dus │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `S │ au │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Sau │ ·po │ ate │ .·S │ -au │ ·d │ us │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Sau │ ·po │ ate │ .·S │ - │ au │ ·dus │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |

## Ceai. Ce-ai făcut?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Ceai │ .·Ce │ -ai │ ·făcut │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Ceai │ .·Ce │ -ai │ ·făcut │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Ceai │ .⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `Cea │ i │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Cea │ i │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `Cea │ i │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `Cea │ i │ . │ ⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Cea │ i │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Cea │ i │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Ceai │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Cea │ i │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Cea │ i │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Cea │ i │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `Ce │ ai │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Cea │ i │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·Ce │ ai │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Cea │ i │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `C │ ea │ i │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `Ce │ ai │ . │ ·Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `Ce │ ai │ . │ ·Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `Ce │ ai │ . │ ·Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `Ce │ ai │ . │ ·Ce │ - │ ai │ ·f │ ă │ cut │ ?` |

## Mai vino. M-ai uitat?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Mai │ ·vino │ .·M │ -ai │ ·uitat │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Mai │ ·vino │ .·M │ -ai │ ·uitat │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Mai │ ·vino │ .⟦^⟧ │ ⟦m-ai⟧ │ ·uitat │ ?` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `Mai │ ·vino │ . │ ⟦^⟧ │ ⟦m-ai⟧ │ ·uitat │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Mai │ ·vino │ . │ ·M │ - │ ai │ ·uitat │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Mai │ ·vino │ . │ ·M │ - │ ai │ ·uitat │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Mai │ ·vino │ . │ ·M │ - │ ai │ ·uitat │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Mai │ ·vino │ .·M │ - │ ai │ ·u │ itat │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Mai │ ·vino │ . │ ·M │ - │ ai │ ·uitat │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·Mai │ ·vino │ . │ ·M │ - │ ai │ ·uitat │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Mai │ ·vino │ . │ ·M │ - │ ai │ ·uitat │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `Mai │ ·vino │ . │ ·M │ - │ ai │ ·uit │ at │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Mai │ ·v │ ino │ .·M │ - │ ai │ ·u │ itat │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Mai │ ·vino │ . │ ·M │ - │ ai │ ·uit │ at │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `M │ ai │ ·v │ ino │ . │ ·M │ - │ ai │ ·uit │ at │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `M │ ai │ ·v │ ino │ . │ ·M │ - │ ai │ ·uit │ at │ ?` |
