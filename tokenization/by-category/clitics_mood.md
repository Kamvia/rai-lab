# Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## M-aș bucura.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `M │ -aș │ ·bucura │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦m-aș⟧ │ ·bucura │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `M │ -aș │ ·bucura │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `M │ -aș │ ·bucura │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `M │ -aș │ ·bucura │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `M │ -aș │ ·bucura │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦m-aș⟧ │ ·bucura │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·M │ - │ aş │ ·bucura │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·M │ - │ aş │ ·bucura │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·M │ - │ aş │ ·bucura │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·M │ - │ aș │ ·bucura │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·M │ - │ aș │ ·bucura │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `M │ -a │ ș │ ·bu │ cura │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `M │ -a │ ș │ ·buc │ ura │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `M │ -a │ ș │ ·bu │ cura │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `M │ -a │ ș │ ·buc │ ura │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `M │ -a │ ș │ ·buc │ ura │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·M │ - │ a │ ș │ ·bucura │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `M │ - │ a │ ș │ ·bu │ cura │ .` |

## L-aș întreba.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `L │ -aș │ ·întreba │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦l-aș⟧ │ ·întreba │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `L │ -aș │ ·întreba │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `L │ -aș │ ·întreba │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `L │ -aș │ ·întreba │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `L │ -aș │ ·întreba │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦l-aș⟧ │ ·întreba │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·L │ - │ aş │ ·întreba │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·L │ - │ aş │ ·întreba │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·L │ - │ aş │ ·întreba │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·L │ - │ aș │ ·întreba │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·L │ - │ aș │ ·întreba │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `L │ -a │ ș │ ·între │ ba │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `L │ -a │ ș │ ·înt │ re │ ba │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `L │ -a │ ș │ ·înt │ re │ ba │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·L │ - │ a │ ș │ ·întreb │ a │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `L │ - │ a │ ș │ ·între │ ba │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `L │ -a │ ș │ ·î │ nt │ re │ ba │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `L │ -a │ ș │ ·î │ nt │ re │ ba │ .` |

## S-ar putea.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `S │ -ar·putea │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `S │ -ar·putea │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦s-ar⟧·putea │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦s-ar⟧ │ ·putea │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·S │ - │ ar │ ·putea │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·S │ - │ ar │ ·putea │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·S │ - │ ar │ ·putea │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `S │ -ar │ ·pute │ a │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `S │ -ar │ ·pute │ a │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `S │ -ar │ ·pute │ a │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `S │ -ar │ ·p │ ute │ a.` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·S │ - │ ar │ ·putea │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·S │ - │ ar │ ·putea │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `S │ - │ ar │ ·putea │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·S │ - │ ar │ ·putea │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `S │ - │ ar │ ·p │ ute │ a.` |

## I-ar plăcea.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦i-ar⟧ │ ·plăcea │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦i-ar⟧ │ ·plăcea │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·I │ - │ ar │ ·plăcea │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·I │ - │ ar │ ·plăcea │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·I │ - │ ar │ ·plăcea │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·I │ - │ ar │ ·plăcea │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `I │ -ar │ ·pl │ ă │ cea │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `I │ -ar │ ·pl │ ă │ cea │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `I │ -ar │ ·pl │ ă │ cea │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `I │ -ar │ ·pl │ ă │ cea │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·I │ - │ ar │ ·plă │ cea │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `I │ - │ ar │ ·plă │ cea │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·I │ - │ ar │ ·plăce │ a │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `I │ - │ ar │ ·pl │ ă │ cea │ .` |

## Ne-am duce dacă am putea.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Ne-am │ ·duce │ ·dacă │ ·am·putea │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Ne-am │ ·duce │ ·dacă │ ·am·putea │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧⟦ne-am⟧ │ ·duce │ ·dacă │ ·am·putea │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `⟦^⟧ │ ⟦ne-am⟧ │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `Ne │ -am │ ·du │ ce │ ·dacă │ ·am │ ·pute │ a │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `Ne │ -am │ ·du │ ce │ ·dac │ ă │ ·am │ ·pute │ a │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `Ne │ -am │ ·du │ ce │ ·dac │ ă │ ·am │ ·pute │ a │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 11 | ✓ | `Ne │ -am │ ·du │ ce │ ·d │ ac │ ă │ ·am │ ·p │ ute │ a.` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `Ne │ - │ am │ ·du │ ce │ ·dac │ ă │ ·am │ ·p │ ute │ a.` |

## V-ați supăra?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `V │ -ați │ ·supăra │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `V │ -ați │ ·supăra │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `V │ -ați │ ·supăra │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `V │ -ați │ ·sup │ ăra │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `V │ -aţi │ ·sup │ ăra │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `V │ -aţi │ ·supă │ ra │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦v-ați⟧ │ ·supă │ ra │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·V │ - │ aţi │ ·supăra │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `V │ -aţi │ ·supă │ ra │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·V │ - │ aţi │ ·supăra │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `V │ -ați │ ·supă │ ra │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦v-ați⟧ │ ·supă │ ra │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·V │ - │ aţi │ ·supă │ ra │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·V │ - │ ați │ ·sup │ ăra │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·V │ - │ ați │ ·sup │ ăra │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `V │ -a │ ți │ ·sup │ ă │ ra │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `V │ -a │ ți │ ·sup │ ă │ ra │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `V │ -a │ ți │ ·sup │ ă │ ra │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `V │ -a │ ți │ ·sup │ ă │ ra │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `V │ -a │ ți │ ·sup │ ă │ ra │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·V │ - │ ați │ ·su │ păr │ a │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `V │ - │ a │ ți │ ·sup │ ă │ ra │ ?` |

## Să-mi spui tot.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦să-mi⟧ │ ·spui │ ·tot │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦să-mi⟧ │ ·spui │ ·tot │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Să │ - │ mi │ ·spui │ ·tot │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Să │ - │ mi │ ·spui │ ·tot │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Să │ - │ mi │ ·spui │ ·tot │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Să │ - │ mi │ ·spui │ ·tot │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Să │ - │ mi │ ·spui │ ·tot │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Să │ - │ mi │ ·spui │ ·tot │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `S │ ă │ -mi │ ·sp │ ui │ ·tot │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `S │ ă │ -mi │ ·sp │ ui │ ·tot │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Să │ - │ mi │ ·sp │ ui │ ·tot │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `S │ ă │ -m │ i │ ·sp │ ui │ ·tot │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `S │ ă │ -m │ i │ ·sp │ ui │ ·tot │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `S │ ă │ - │ mi │ ·sp │ ui │ ·tot │ .` |

## Să-ți fie de bine.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Să │ -ți │ ·fie │ ·de │ ·bine.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦să-ți⟧ │ ·fie │ ·de │ ·bine.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Să │ -ți │ ·fie │ ·de │ ·bine │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦să-ți⟧ │ ·fie │ ·de │ ·bine │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Să │ -ți │ ·fie │ ·de │ ·bine │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Să │ -ți │ ·fie │ ·de │ ·bine │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Să │ -ți │ ·fie │ ·de │ ·bine │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Să │ - │ ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Să │ - │ ţi │ ·fie │ ·de │ ·bine │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Să │ - │ ţi │ ·fie │ ·de │ ·bine │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Să │ - │ ți │ ·fie │ ·de │ ·bine │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Să │ - │ ți │ ·fie │ ·de │ ·bine │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Să │ - │ ți │ ·fie │ ·de │ ·bine │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Să │ - │ ți │ ·fie │ ·de │ ·bine │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `S │ ă │ - │ ți │ ·fie │ ·de │ ·b │ ine │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `S │ ă │ - │ ți │ ·fie │ ·de │ ·b │ ine │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `S │ ă │ - │ ți │ ·fie │ ·de │ ·b │ ine │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `S │ ă │ - │ ți │ ·fie │ ·de │ ·b │ ine │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `S │ ă │ - │ ți │ ·fie │ ·de │ ·b │ ine │ .` |

## Să-i spunem.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦să-i⟧ │ ·spunem │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦să-i⟧ │ ·spunem │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Să │ - │ i │ ·spunem │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Să │ - │ i │ ·spunem │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Să │ - │ i │ ·spunem │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Să │ - │ i │ ·spunem │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Să │ - │ i │ ·spunem │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Să │ - │ i │ ·spunem │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Să │ - │ i │ ·spunem │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `S │ ă │ -i │ ·spun │ em │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `S │ ă │ -i │ ·spun │ em │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `S │ ă │ -i │ ·spun │ em │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `S │ ă │ -i │ ·spun │ em │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Să │ - │ i │ ·spune │ m │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Să │ - │ i │ ·spune │ m │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Să │ - │ i │ ·spune │ m │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `S │ ă │ - │ i │ ·spun │ em │ .` |

## Să-l chemăm.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Să │ -l │ ·chemăm │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Să │ -l │ ·chemăm │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Să │ -l │ ·chemăm │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Să │ -l │ ·chem │ ăm │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Să │ -l │ ·chem │ ăm │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Să │ -l │ ·che │ măm │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Să │ -l │ ·chem │ ăm │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Să │ -l │ ·chem │ ăm │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Să │ -l │ ·chem │ ăm │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Să │ -l │ ·che │ măm │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Să │ -l │ ·chem │ ăm │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Să │ -l │ ·chemă │ m │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Să │ -l │ ·che │ măm │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Să │ -l │ ·che │ măm │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦să-l⟧ │ ·che │ măm │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Să │ -l │ ·chem │ ă │ m │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Să │ -l │ ·che │ mă │ m │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦să-l⟧ │ ·che │ mă │ m │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Să │ -l │ ·chem │ ă │ m │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Să │ - │ l │ ·chemă │ m │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `S │ ă │ -l │ ·chem │ ăm │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `S │ ă │ -l │ ·chem │ ăm │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `S │ ă │ -l │ ·chem │ ăm │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `S │ ă │ -l │ ·chem │ ă │ m.` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Să │ - │ l │ ·chem │ ăm │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Să │ - │ l │ ·chem │ ăm │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Să │ - │ l │ · │ chem │ ăm │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Să │ - │ l │ · │ chem │ ăm │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `S │ ă │ -l │ ·chem │ ă │ m │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Să │ - │ l │ ·che │ m │ ăm │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Să │ - │ l │ ·che │ m │ ăm │ .` |

## Să-și facă temele.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦să-și⟧·facă │ ·temele │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Să │ -și │ ·facă │ ·temele │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦să-și⟧ │ ·facă │ ·temele │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Să │ -și │ ·facă │ ·temele │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Să │ -și │ ·facă │ ·temele │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Să │ -și │ ·facă │ ·temele │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Să │ -și │ ·facă │ ·temele │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Să │ - │ şi │ ·facă │ ·temele │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Să │ - │ şi │ ·facă │ ·temele │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Să │ - │ şi │ ·facă │ ·temele │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Să │ -şi │ ·fac │ ă │ ·teme │ le │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Să │ -şi │ ·fac │ ă │ ·teme │ le │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Să │ -şi │ ·fac │ ă │ ·teme │ le │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Să │ - │ și │ ·facă │ ·temel │ e │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Să │ - │ și │ ·facă │ ·tem │ ele │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Să │ - │ și │ ·facă │ ·temel │ e │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `S │ ă │ -și │ ·fac │ ă │ ·tem │ ele │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Să │ - │ și │ ·fac │ ă │ ·te │ mele │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `S │ ă │ - │ și │ ·fac │ ă │ ·tem │ ele │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `S │ ă │ - │ și │ ·fac │ ă │ ·tem │ ele │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `S │ ă │ - │ și │ ·fac │ ă │ ·tem │ ele │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `S │ ă │ - │ și │ ·fac │ ă │ ·tem │ ele │ .` |

## O să-l sun.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `O │ ⟦să-l⟧ │ ·sun │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `O │ ·să-l │ ·sun │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `O │ ·să-l │ ·sun │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `O │ ⟦să-l⟧ │ ·sun │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `O │ ·s │ ă │ -l │ ·sun.` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·O │ ·să │ - │ l │ ·sun │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·O │ ·să │ - │ l │ ·sun │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·O │ ·să │ - │ l │ ·sun │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·O │ ·să │ - │ l │ ·sun │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·O │ ·să │ - │ l │ ·sun │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `O │ ·să │ - │ l │ ·sun │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·O │ ·să │ - │ l │ ·sun │ .` |

## Am să-ți scriu.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Am │ ⟦să-ți⟧ │ ·scriu │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Am │ ·să-ţi │ ·scriu │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Am │ ·să-ți │ ·scriu │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Am │ ⟦să-ți⟧ │ ·scriu │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Am │ ·să │ -ți │ ·scriu │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Am │ ·să │ -ţi │ ·scriu │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Am │ ·să │ -ţi │ ·scriu │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Am │ ·să │ -ți │ ·scriu │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Am │ ·să │ -ți │ ·scriu │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Am │ ·să │ -ţi │ ·scriu │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Am │ ·să │ -ţi │ ·scriu │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Am │ ·să │ -ţi │ ·scriu │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Am │ ·să │ -ți │ ·scriu │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Am │ ·să │ -ţi │ ·scriu │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Am │ ·să │ -ţi │ ·scriu │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Am │ ·să │ -ţi │ ·scriu │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Am │ ·să │ - │ ţi │ ·scriu │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Am │ ·să │ -ţi │ ·scri │ u │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Am │ ·să │ - │ ţi │ ·scriu │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Am │ ·să │ -ţi │ ·scri │ u │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Am │ ·să │ - │ ţi │ ·scriu │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Am │ ·să │ -ţi │ ·scri │ u │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Am │ ·să │ - │ ți │ ·scriu │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Am │ ·să │ - │ ți │ ·scriu │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Am │ ·să │ - │ ți │ ·scriu │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Am │ ·să │ - │ ți │ ·scri │ u │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Am │ ·să │ - │ ți │ ·scri │ u │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Am │ ·să │ - │ ți │ ·scri │ u │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Am │ ·să │ - │ ți │ ·scri │ u │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Am │ ·să │ - │ ți │ ·sc │ ri │ u │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Am │ ·s │ ă │ - │ ți │ ·sc │ ri │ u │ .` |

## Hai s-o facem!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Hai │ ⟦s-o⟧ │ ·facem │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Hai │ ·s-o │ ·facem │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Hai │ ·s-o │ ·facem │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Hai │ ⟦s-o⟧ │ ·facem │ !` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Hai │ ·s │ - │ o │ ·facem │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Hai │ · │ s │ -o │ ·facem │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Hai │ ·s │ - │ o │ ·facem │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Hai │ · │ s │ -o │ ·facem │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Hai │ ·s │ - │ o │ ·facem │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Hai │ · │ s │ -o │ ·facem │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Hai │ ·s │ -o │ ·fac │ em │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Hai │ ·s │ - │ o │ ·facem │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Hai │ ·s │ - │ o │ ·facem │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Hai │ ·s │ - │ o │ ·facem │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `H │ ai │ ·s │ -o │ ·fac │ em │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `H │ ai │ ·s │ -o │ ·fac │ em │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `H │ ai │ ·s │ -o │ ·face │ m │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Hai │ ·s │ - │ o │ ·face │ m │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Hai │ ·s │ - │ o │ ·face │ m │ !` |

## Ar fi bine s-o știi.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Ar·fi │ ·bine │ ·s-o │ ·ştii │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `Ar │ ·fi │ ·bine │ ⟦s-o⟧ │ ·știi │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Ar │ ·fi │ ·bine │ ·s-o │ ·știi │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Ar │ ·fi │ ·bine │ ⟦s-o⟧ │ ·știi │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·știi │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·știi │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·știi │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·știi │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·ştii │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `Ar │ ·fi │ ·bine │ · │ s │ -o │ ·ştii │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·ştii │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `Ar │ ·fi │ ·bine │ · │ s │ -o │ ·ştii │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·ştii │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `Ar │ ·fi │ ·bine │ · │ s │ -o │ ·ştii │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·știi │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·știi │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·știi │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `Ar │ ·fi │ ·b │ ine │ ·s │ -o │ ·ști │ i │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·ști │ i │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `Ar │ ·fi │ ·b │ ine │ ·s │ -o │ · │ ș │ t │ ii │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `Ar │ ·fi │ ·b │ ine │ ·s │ -o │ · │ ș │ t │ ii │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 11 | ✓ | `Ar │ ·fi │ ·b │ ine │ ·s │ -o │ · │ ș │ t │ ii │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `Ar │ ·fi │ ·b │ ine │ ·s │ - │ o │ · │ ș │ t │ ii │ .` |
