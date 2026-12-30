# Clitics: negation (n-am, nu-i, nu-mi)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## N-am înțeles.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `N-am │ ·înţeles │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧⟦n-am⟧ │ ·înțeles │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `N │ -am │ ·înțeles │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦n-am⟧ │ ·înțeles │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `N │ -am │ ·înțeles │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `N │ -am │ ·înțeles │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `N │ -am │ ·înțeles │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `N │ -am │ ·înțeles │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·N │ - │ am │ ·înţeles │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·N │ - │ am │ ·înţeles │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·N │ - │ am │ ·înţeles │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·N │ - │ am │ ·înțeles │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·N │ - │ am │ ·înțeles │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·N │ - │ am │ ·înțeles │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `N │ -am │ ·în │ ț │ eles │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `N │ -am │ ·în │ ț │ eles │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `N │ -am │ ·în │ ț │ e │ les │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `N │ -am │ ·în │ ț │ e │ les │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `N │ - │ am │ ·în │ ț │ eles │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `N │ - │ am │ ·în │ ț │ eles │ .` |

## N-a venit nimeni.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦n-a⟧ │ ·venit │ ·nimeni │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦n-a⟧ │ ·venit │ ·nimeni │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·N │ - │ a │ ·venit │ ·nimeni │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·N │ - │ a │ ·venit │ ·nimeni │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·N │ - │ a │ ·venit │ ·nimeni │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·N │ - │ a │ ·venit │ ·nimeni │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·N │ - │ a │ ·venit │ ·nimeni │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·N │ - │ a │ ·venit │ ·nimeni │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `N │ -a │ ·ven │ it │ ·nim │ eni │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `N │ -a │ ·ven │ it │ ·n │ imen │ i.` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `N │ -a │ ·ven │ it │ ·n │ imen │ i.` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `N │ - │ a │ ·venit │ ·n │ imeni │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `N │ -a │ ·ven │ it │ ·n │ imen │ i │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `N │ -a │ ·ven │ it │ ·n │ imen │ i │ .` |

## N-au plecat încă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦n-au⟧ │ ·plecat │ ·încă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦n-au⟧ │ ·plecat │ ·încă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·N │ - │ au │ ·plecat │ ·încă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·N │ - │ au │ ·plecat │ ·încă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·N │ - │ au │ ·plecat │ ·încă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `N │ -au │ ·ple │ cat │ ·încă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·N │ - │ au │ ·plecat │ ·încă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·N │ - │ au │ ·plecat │ ·încă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·N │ - │ au │ ·plecat │ ·încă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `N │ - │ au │ ·ple │ cat │ ·încă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `N │ -au │ ·ple │ cat │ ·î │ nc │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `N │ -au │ ·ple │ cat │ ·î │ nc │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `N │ -au │ ·ple │ cat │ ·î │ nc │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `N │ - │ au │ ·ple │ cat │ ·î │ nc │ ă │ .` |

## N-ai dreptate.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `N │ -ai │ ·dreptate.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `N │ -ai │ ·dreptate.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦n-ai⟧ │ ·dreptate.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦n-ai⟧ │ ·dreptate │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·N │ - │ ai │ ·dreptate │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·N │ - │ ai │ ·dreptate │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·N │ - │ ai │ ·dreptate │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·N │ - │ ai │ ·dreptate │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·N │ - │ ai │ ·dreptate │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·N │ - │ ai │ ·dreptate │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `N │ - │ ai │ ·drept │ ate │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `N │ - │ ai │ ·drept │ ate │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `N │ - │ ai │ ·dre │ pt │ ate │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `N │ - │ ai │ ·dre │ pt │ ate │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `N │ - │ ai │ ·dre │ pt │ ate │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `N │ - │ ai │ ·dre │ pt │ ate │ .` |

## N-ați auzit?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `N │ -ați │ ·auzit │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦n-ați⟧ │ ·auzit │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `N │ -ați │ ·auzit │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `N │ -ați │ ·auzit │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `N │ -ați │ ·auzit │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `N │ -ați │ ·auzit │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦n-ați⟧ │ ·auzit │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·N │ - │ aţi │ ·auzit │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·N │ - │ aţi │ ·auzit │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·N │ - │ aţi │ ·auzit │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·N │ - │ ați │ ·auzit │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·N │ - │ ați │ ·auzit │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·N │ - │ ați │ ·auzit │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `N │ -a │ ți │ ·a │ uz │ it │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `N │ -a │ ți │ ·au │ z │ it │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `N │ -a │ ți │ ·a │ uz │ it │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `N │ -a │ ți │ ·a │ uz │ it │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `N │ -a │ ți │ ·a │ uz │ it │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `N │ - │ a │ ți │ ·au │ zit │ ?` |

## N-aș zice asta.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `N │ -aş │ ·zice │ ·asta.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `N │ -aș │ ·zice │ ·asta.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦n-aș⟧ │ ·zice │ ·asta.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `N │ -aș │ ·zice │ ·asta │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦n-aș⟧ │ ·zice │ ·asta │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `N │ -aș │ ·zice │ ·asta │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `N │ -aș │ ·zice │ ·asta │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `N │ -aș │ ·zice │ ·asta │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·N │ - │ aş │ ·zice │ ·asta │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·N │ - │ aş │ ·zice │ ·asta │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·N │ - │ aş │ ·zice │ ·asta │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·N │ - │ aș │ ·zice │ ·asta │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·N │ - │ aș │ ·zice │ ·asta │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `N │ -a │ ș │ ·z │ ice │ ·ast │ a.` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `N │ -a │ ș │ ·z │ ice │ ·ast │ a.` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·N │ - │ a │ ș │ ·zice │ ·asta │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `N │ -a │ ș │ ·z │ ice │ ·ast │ a │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `N │ -a │ ș │ ·z │ ice │ ·a │ sta │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `N │ -a │ ș │ ·z │ ice │ ·ast │ a │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `N │ - │ a │ ș │ ·z │ ice │ ·asta │ .` |

## N-o cunosc.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦n-o⟧ │ ·cunosc │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦n-o⟧ │ ·cunosc │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·N │ - │ o │ ·cunosc │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·N │ - │ o │ ·cunosc │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·N │ - │ o │ ·cunosc │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `N │ -o │ ·cun │ osc │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·N │ - │ o │ ·cunosc │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·N │ - │ o │ ·cunosc │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·N │ - │ o │ ·cunosc │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `N │ -o │ ·c │ un │ osc │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `N │ -o │ ·c │ un │ osc │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `N │ -o │ ·c │ un │ osc │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `N │ - │ o │ ·cun │ osc │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `N │ - │ o │ ·cunos │ c │ .` |

## N-are rost.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `N │ -are │ ·rost │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦n-⟧are │ ·rost │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·N │ - │ are │ ·rost │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦n-⟧ │ are │ ·rost │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·N │ - │ are │ ·rost │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·N │ - │ are │ ·rost │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `N │ -are │ ·ro │ st │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·N │ - │ are │ ·rost │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·N │ - │ are │ ·rost │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·N │ - │ are │ ·rost │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `N │ - │ are │ ·ro │ st │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `N │ - │ are │ ·ro │ st │ .` |

## Nu-i nimic.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `⟦^⟧⟦nu-i⟧ │ ·nimic.` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Nu │ -i │ ·nimic.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Nu │ -i │ ·nimic.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦nu-i⟧ │ ·nimic │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Nu │ - │ i │ ·nimic │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Nu │ - │ i │ ·nimic │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Nu │ - │ i │ ·nimic │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Nu │ - │ i │ ·nimic │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Nu │ - │ i │ ·nimic │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Nu │ - │ i │ ·nimic │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Nu │ -i │ ·nim │ ic │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Nu │ -i │ ·nim │ ic │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Nu │ -i │ ·nim │ ic │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Nu │ -i │ ·nim │ ic │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Nu │ - │ i │ ·nimic │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Nu │ - │ i │ ·nimic │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Nu │ - │ i │ ·nimic │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Nu │ - │ i │ ·nimic │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Nu │ - │ i │ ·n │ imic │ .` |

## Nu-l mai văd.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦nu-l⟧ │ ·mai │ ·văd │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦nu-l⟧ │ ·mai │ ·văd │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Nu │ - │ l │ ·mai │ ·văd │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Nu │ - │ l │ ·mai │ ·văd │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Nu │ - │ l │ ·mai │ ·văd │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Nu │ -l │ ·mai │ ·v │ ăd │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Nu │ -l │ ·mai │ ·v │ ă │ d.` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Nu │ -l │ ·mai │ ·v │ ă │ d.` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Nu │ - │ l │ ·mai │ ·văd │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Nu │ - │ l │ ·mai │ ·văd │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Nu │ - │ l │ ·mai │ ·văd │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Nu │ -l │ ·mai │ ·v │ ă │ d │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Nu │ -l │ ·mai │ ·v │ ă │ d │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Nu │ - │ l │ ·mai │ ·vă │ d │ .` |

## Nu-mi place.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Nu │ -mi │ ·place.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Nu │ -mi │ ·place.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦^⟧ │ ⟦nu-mi⟧ │ ·place.` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 3 | ✓ | `Nu │ -mi │ ·place.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦nu-mi⟧ │ ·place │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `Nu │ - │ mi │ ·place.` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Nu │ - │ mi │ ·place │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Nu │ - │ mi │ ·place │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Nu │ - │ mi │ ·place │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Nu │ -m │ i │ ·place │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Nu │ -m │ i │ ·place │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Nu │ - │ mi │ ·place │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Nu │ - │ mi │ ·place │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Nu │ - │ mi │ ·place │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Nu │ - │ mi │ ·place │ .` |

## Nu-ți face griji.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Nu │ -ți │ ·face │ ·griji │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦nu-ți⟧ │ ·face │ ·griji │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Nu │ -ți │ ·face │ ·griji │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Nu │ -ți │ ·face │ ·griji │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Nu │ -ți │ ·face │ ·griji │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Nu │ -ți │ ·face │ ·griji │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦nu-ți⟧ │ ·face │ ·griji │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Nu │ - │ ţi │ ·face │ ·griji │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Nu │ - │ ţi │ ·face │ ·griji │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Nu │ - │ ţi │ ·face │ ·griji │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Nu │ - │ ți │ ·face │ ·griji │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Nu │ - │ ți │ ·face │ · │ griji │ .` |

## Nu-s acasă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Nu │ -s │ ·acasă.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦nu-s⟧ │ ·acasă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦nu-s⟧ │ ·acasă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Nu │ - │ s │ ·acasă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Nu │ - │ s │ ·acasă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Nu │ - │ s │ ·acasă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Nu │ -s │ ·ac │ asă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Nu │ - │ s │ ·acasă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Nu │ - │ s │ ·acasă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Nu │ - │ s │ ·acasă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Nu │ - │ s │ ·acas │ ă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Nu │ - │ s │ ·acas │ ă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Nu │ - │ s │ ·acas │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Nu │ -s │ ·ac │ as │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Nu │ -s │ ·ac │ as │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Nu │ -s │ ·ac │ as │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Nu │ -s │ ·ac │ as │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Nu │ - │ s │ ·ac │ asă │ .` |

## N-o să meargă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `N │ -o │ ·să·meargă │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `N │ -o │ ·să·meargă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦n-o⟧ │ ·să·meargă │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦n-o⟧ │ ·să │ ·meargă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·N │ - │ o │ ·să │ ·meargă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `N │ -o │ ·să │ ·mearg │ ă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·N │ - │ o │ ·să │ ·meargă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `N │ -o │ ·să │ ·mearg │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·N │ - │ o │ ·să │ ·meargă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `N │ -o │ ·să │ ·mearg │ ă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·N │ - │ o │ ·să │ ·meargă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `N │ -o │ ·să │ ·me │ arg │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·N │ - │ o │ ·să │ ·mear │ gă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·N │ - │ o │ ·să │ ·mearg │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `N │ -o │ ·să │ ·m │ ear │ g │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `N │ -o │ ·să │ ·m │ ear │ g │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `N │ - │ o │ ·să │ ·me │ arg │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `N │ - │ o │ ·să │ ·me │ arg │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `N │ -o │ ·s │ ă │ ·m │ ear │ g │ ă │ .` |
