# Hyphenated words that are not clitics (nord-est, prim-ministru)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## nord-est

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `nord │ -est` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `nord │ -est` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `nord │ -est` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `nord │ -est` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `nord │ -est` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `nord │ -est` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `nord │ -est` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `nord │ -est` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `nord │ -est` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `n │ ord │ -est` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `n │ ord │ -est` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·nord │ - │ est` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `n │ ord │ -est` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `n │ ord │ -est` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `n │ ord │ -est` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `n │ ord │ -est` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `n │ ord │ -est` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `n │ ord │ -est` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·nord │ - │ est` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `n │ ord │ -est` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·nord │ - │ est` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `n │ ord │ -est` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `n │ ord │ -est` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 3 | ✓ | `n │ ord │ -est` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 3 | ✓ | `nord │ - │ est` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·nord │ - │ est` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·nord │ - │ est` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `nord │ - │ est` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·nord │ - │ est` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `n │ ord │ - │ est` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `n │ ord │ - │ est` |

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

## a II-a oară

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `a │ ·II-a │ ·oară` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `a │ ·II-a │ ·oară` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `a │ ·II-a │ ·oară` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·a │ ·II │ - │ a │ ·oară` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `a │ ·II │ -a │ · │ oară` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·a │ ·II │ - │ a │ ·oară` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `a │ ·II │ -a │ · │ oară` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·a │ ·II │ - │ a │ ·oară` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `a │ ·II │ -a │ · │ oară` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `a │ ·II │ -a │ ·o │ ară` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `a │ ·II │ -a │ ·oar │ ă` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `a │ ·II │ -a │ ·oar │ ă` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·a │ ·II │ - │ a │ ·oară` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `a │ ·II │ -a │ ·o │ ar │ ă` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `a │ ·II │ -a │ ·o │ ar │ ă` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·a │ ·II │ - │ a │ ·o │ ară` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `a │ ·II │ - │ a │ ·o │ ară` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·a │ ·II │ - │ a │ · │ oară` |

## prim-ministru

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `prim │ -ministru` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `prim │ -ministru` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `prim │ -ministru` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `prim │ -ministru` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·prim │ - │ ministru` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·prim │ - │ ministru` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·prim │ - │ ministru` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `prim │ -minist │ ru` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·prim │ - │ ministru` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·prim │ - │ ministru` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `prim │ -min │ ist │ ru` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `prim │ -min │ ist │ ru` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `prim │ - │ minist │ ru` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `prim │ - │ minist │ ru` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·prim │ - │ ministr │ u` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `prim │ - │ minist │ ru` |

## după-amiază

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `după │ -amiază` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `după │ -amiază` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `după │ -amiază` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `după │ -amiază` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `după │ -amiază` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `după │ -amiază` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `după │ -amiază` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `după │ -amiază` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `după │ -amiază` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `după │ -amiază` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `după │ -amiază` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `după │ -amiază` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `după │ -amiază` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `după │ -amiază` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·după │ - │ amiază` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `după │ -am │ iază` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `după │ -am │ iază` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·după │ - │ amiază` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·după │ - │ amiază` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `d │ upă │ -amiaz │ ă` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `d │ upă │ -amiaz │ ă` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `d │ upă │ -amiaz │ ă` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·după │ - │ ami │ ază` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·după │ - │ amia │ ză` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·după │ - │ ami │ ază` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `dup │ ă │ -am │ iaz │ ă` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `dup │ ă │ -am │ iaz │ ă` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `dup │ ă │ -am │ iaz │ ă` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `dup │ ă │ -am │ iaz │ ă` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `dup │ ă │ - │ amia │ ză` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `dup │ ă │ - │ am │ iaz │ ă` |

## bună-dimineața

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `bună │ -diminea │ ța` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `bună │ -dim │ ineața` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `bună │ -dim │ ineaţa` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `bună │ -dim │ ineaţa` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `bună │ -dim │ ineaţa` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `bună │ -dim │ ineața` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `bună │ -dim │ ineața` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `bună │ -dim │ ineața` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `bună │ -dim │ ineaţa` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `bună │ -dim │ ineaţa` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `bună │ -dim │ ineaţa` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `bună │ -dim │ ineaţa` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `b │ ună │ -dim │ ineaţa` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·bună │ - │ diminea │ ţa` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·bună │ - │ diminea │ ţa` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·bună │ - │ diminea │ ţa` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `b │ ună │ -d │ im │ ineața` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `bună │ - │ d │ imineaţ │ a` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `bună │ - │ d │ imineaţ │ a` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `b │ ună │ -dim │ inea │ ța` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `bun │ ă │ -dim │ inea │ ța` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·bună │ - │ dim │ inea │ ța` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `bun │ ă │ - │ d │ imineaţ │ a` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `b │ ună │ - │ dim │ inea │ ţa` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `b │ ună │ - │ dim │ inea │ ța` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·bună │ - │ di │ mine │ a │ ța` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `bun │ ă │ - │ dimin │ ea │ ța` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·bună │ - │ d │ imine │ a │ ța` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `bun │ ă │ - │ dim │ inea │ ț │ a` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `b │ un │ ă │ -d │ im │ inea │ ț │ a` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `b │ un │ ă │ -d │ im │ inea │ ț │ a` |

## floarea-soarelui

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `floarea │ -soarelui` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `f │ loarea │ -soarelui` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·floarea │ - │ soarelui` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `flo │ area │ -soarelui` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `flo │ area │ -soarelui` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `f │ loarea │ -soarelui` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `fl │ oarea │ -soarelui` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·floarea │ - │ soarelui` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `flo │ area │ -soarelui` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `flo │ area │ -soarelui` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `flo │ area │ -soarelui` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `flo │ area │ -soarelui` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `f │ loarea │ -soarelui` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `fl │ oarea │ -soarelui` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·floarea │ - │ soarelui` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `f │ loarea │ -soarelui` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `f │ lo │ area │ -soarelui` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `flo │ area │ -soare │ lui` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `floare │ a │ -soare │ lui` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `floare │ a │ -soare │ lui` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·flo │ area │ - │ soarelui` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `flo │ area │ -s │ oare │ lui` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `flo │ area │ -s │ oare │ lui` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `flo │ area │ -so │ arel │ ui` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `flo │ area │ -so │ arel │ ui` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `flo │ area │ -so │ arel │ ui` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·flo │ area │ - │ so │ arelui` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `f │ lo │ area │ -so │ arel │ ui` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `flo │ area │ -so │ are │ lu │ i` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·flo │ area │ - │ s │ oare │ lui` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `flo │ area │ - │ so │ are │ lui` |

## e-mail

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `e │ -mail` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `e │ -mail` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `e │ -mail` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `e │ -mail` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `e │ -mail` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `e │ -mail` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `e │ -mail` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `e │ -mail` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `e │ -mail` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `e │ -mail` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `e │ -mail` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `e │ -mail` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `e │ -mail` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `e │ -mail` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `e │ -mail` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `e │ -mail` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `e │ -mail` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `e │ -mail` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `e │ -mail` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 2 | ✓ | `e │ -mail` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 2 | ✓ | `e │ -mail` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 2 | ✓ | `e │ -mail` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 2 | ✓ | `e │ -mail` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 2 | ✓ | `e- │ mail` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·e │ - │ mail` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·e │ - │ mail` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·e │ - │ mail` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·e │ - │ mail` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·e │ - │ mail` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `e │ - │ mail` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·e │ - │ mail` |

## ex-ministru

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `ex │ -ministru` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `ex │ -ministru` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `ex │ -ministru` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `ex │ -ministru` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·ex │ - │ ministru` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·ex │ - │ ministru` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·ex │ - │ ministru` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `ex │ -minist │ ru` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·ex │ - │ ministru` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·ex │ - │ ministru` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `ex │ -min │ ist │ ru` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `ex │ -min │ ist │ ru` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `ex │ - │ minist │ ru` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `ex │ - │ minist │ ru` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·ex │ - │ ministr │ u` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `ex │ - │ minist │ ru` |

## Coca-Cola

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `Coca │ -Cola` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `Coca │ -Cola` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `Coca │ -Cola` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `Coca │ -Cola` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `Coca │ -Cola` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `Coca │ -Cola` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `Coca │ -Cola` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `Coca │ -Cola` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `Coca │ -Cola` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 2 | ✓ | `Coca │ -Cola` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·Coca │ - │ Cola` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `Co │ ca │ -Cola` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·Coca │ - │ Cola` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·Coca │ - │ Cola` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 3 | ✓ | `C │ oca │ -Cola` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 3 | ✓ | `Coca │ - │ Cola` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·Coca │ - │ Cola` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·Coca │ - │ Cola` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `Coca │ - │ Cola` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·Coca │ - │ Cola` |

## rămas-bun

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `rămas │ -bun` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·rămas │ - │ bun` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `ră │ mas │ -bun` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `ră │ mas │ -bun` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·rămas │ - │ bun` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `ră │ mas │ -bun` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `ră │ mas │ -bun` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `ră │ mas │ -bun` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `răm │ as │ -bun` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `ră │ mas │ -bun` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `ră │ mas │ -bun` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·rămas │ - │ bun` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `ră │ mas │ -bun` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `ră │ mas │ -bun` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·rămas │ - │ bun` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·rămas │ - │ bun` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·rămas │ - │ bun` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `răm │ as │ -b │ un` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `ră │ mas │ -b │ un` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `ră │ mas │ - │ bun` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `ră │ mas │ - │ bun` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `răm │ as │ -b │ un` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `ră │ mas │ -b │ un` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `răm │ a │ s │ -bun` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `ră │ mas │ - │ bun` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `răm │ a │ s │ - │ bun` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `r │ ă │ mas │ -b │ un` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `r │ ă │ mas │ -b │ un` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `r │ ă │ mas │ -b │ un` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `r │ ă │ mas │ -b │ un` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `r │ ă │ mas │ - │ bun` |

## câine-lup

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·câine │ - │ lup` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·câine │ - │ lup` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `câine │ -l │ up` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·câine │ - │ lup` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `câine │ -l │ up` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·câine │ - │ lup` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `câ │ ine │ -l │ up` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `c │ âine │ -l │ up` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `câ │ ine │ -l │ up` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `câ │ ine │ -l │ up` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `câ │ ine │ -lu │ p` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `câ │ ine │ -l │ up` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `c │ âine │ -l │ up` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `c │ âine │ -l │ up` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `câ │ ine │ -l │ up` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `câ │ ine │ -l │ up` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `câ │ ine │ -l │ up` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `câ │ ine │ -l │ up` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `c │ âine │ -l │ up` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `c │ âine │ -l │ up` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `câ │ ine │ -l │ up` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `c │ âine │ -l │ up` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·câ │ ine │ - │ lup` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·câ │ ine │ - │ lup` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `câ │ ine │ - │ lup` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `c │ â │ ine │ -l │ up` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `c │ â │ ine │ -l │ up` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `c │ â │ ine │ -l │ up` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `c │ â │ ine │ -l │ up` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `c │ â │ ine │ - │ lup` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `c │ â │ in │ e │ -l │ up` |

## sud-vest

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `sud │ -vest` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `sud │ -vest` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `sud │ -vest` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `sud │ -vest` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `sud │ -vest` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `sud │ -vest` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `sud │ -vest` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `s │ ud │ -vest` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·sud │ - │ vest` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·sud │ - │ vest` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·sud │ - │ vest` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `sud │ -v │ est` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 3 | ✓ | `sud │ - │ vest` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·sud │ - │ vest` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·sud │ - │ vest` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `sud │ - │ vest` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·sud │ - │ vest` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `s │ u │ d │ -vest` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `s │ ud │ - │ vest` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `s │ ud │ - │ vest` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `s │ ud │ - │ vest` |

## anti-COVID

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `anti │ -COVID` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `anti │ -COVID` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `anti │ -COVID` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `anti │ -COVID` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 2 | ✓ | `anti │ -COVID` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 2 | ✓ | `anti- │ COVID` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `anti │ -C │ OVID` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·anti │ - │ COVID` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `anti │ -C │ OVID` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `anti │ -CO │ VID` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `anti │ -CO │ VID` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·anti │ - │ COVID` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `anti │ -C │ OVID` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `anti │ -CO │ VID` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 3 | ✓ | `anti │ -C │ OVID` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `anti │ -CO │ VID` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·anti │ - │ COVID` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `anti │ - │ COVID` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·anti │ - │ COVID` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `anti │ -C │ O │ VID` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `anti │ - │ CO │ VID` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `anti │ - │ CO │ VID` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `anti │ -C │ O │ VID` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `anti │ -C │ O │ VID` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `anti │ - │ CO │ VID` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `anti │ -C │ O │ VID` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `anti │ -C │ O │ VID` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `anti │ -C │ O │ VID` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `anti │ -C │ O │ VID` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·anti │ - │ CO │ VID` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·anti │ - │ CO │ VI │ D` |

## la-la-la

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `la │ -la │ -la` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `la │ -la │ -la` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `la │ -la │ -la` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `la │ -la │ -la` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 3 | ✓ | `la │ -la │ -la` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `la │ -la │ -la` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 3 | ✓ | `la │ -la │ -la` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·la │ - │ la │ - │ la` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `la │ -l │ a │ -l │ a` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·la │ - │ la │ - │ la` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `la │ -l │ a │ -l │ a` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·la │ - │ la │ - │ la` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `la │ -l │ a │ -l │ a` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `la │ - │ la │ - │ la` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·la │ - │ la │ - │ la` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·la │ - │ la │ - │ la` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `la │ - │ la │ - │ la` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·la │ - │ la │ - │ la` |
