# English

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## the

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 1 | ✓ | `the` |
| [roen-64k](../tokenizers/roen-64k.md) | 1 | ✓ | `the` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 1 | ✓ | `·the` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 1 | ✓ | `the` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 1 | ✓ | `the` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 1 | ✓ | `the` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 1 | ✓ | `the` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 1 | ✓ | `the` |
| [roen-96k](../tokenizers/roen-96k.md) | 1 | ✓ | `the` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 1 | ✓ | `the` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 1 | ✓ | `·the` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 1 | ✓ | `the` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 1 | ✓ | `the` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 1 | ✓ | `the` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 1 | ✓ | `the` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 1 | ✓ | `the` |
| [roen-128k](../tokenizers/roen-128k.md) | 1 | ✓ | `the` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 1 | ✓ | `the` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 1 | ✓ | `·the` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 1 | ✓ | `the` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 1 | ✓ | `the` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 1 | ✓ | `the` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 1 | ✓ | `the` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 1 | ✓ | `the` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 1 | ✓ | `the` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 1 | ✓ | `the` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 1 | ✓ | `the` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 1 | ✓ | `·the` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 1 | ✓ | `·the` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 1 | ✓ | `the` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 1 | ✓ | `·the` |

## internationalization

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·international │ ization` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `international │ ization` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·international │ ization` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `international │ ization` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·international │ ization` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `international │ ization` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 2 | ✓ | `international │ ization` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 2 | ✓ | `international │ ization` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 2 | ✓ | `international │ ization` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 2 | ✓ | `international │ ization` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·international │ ization` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·internation │ alization` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 2 | ✓ | `international │ ization` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·international │ ization` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `intern │ ation │ alization` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `intern │ ation │ alization` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `intern │ ation │ alization` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `intern │ ation │ alization` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `intern │ ation │ alization` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `interna │ tion │ alization` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `interna │ tion │ alization` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `interna │ tion │ alization` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `intern │ ation │ alization` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `intern │ ation │ alization` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `intern │ ation │ alization` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `interna │ tion │ alization` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `intern │ ation │ alization` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `intern │ ational │ ization` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `in │ terna │ tion │ alization` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `in │ terna │ tion │ alization` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `interna │ tiona │ liza │ tion` |

## doesn't

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 1 | ✓ | `doesn't` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `does │ n't` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `does │ n't` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `does │ n't` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `does │ n't` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `does │ n't` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `does │ n't` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 2 | ✓ | `doesn │ 't` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 2 | ✓ | `doesn │ 't` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 2 | ✓ | `doesn │ 't` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `does │ n │ 't` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `do │ es │ n't` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·doesn │ ' │ t` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `does │ n │ 't` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·doesn │ ' │ t` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `do │ es │ n't` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `do │ es │ n't` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `do │ es │ n't` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `does │ n │ 't` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·doesn │ ' │ t` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `does │ n │ 't` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·doesn │ ' │ t` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·doesn │ ' │ t` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `doesn │ ' │ t` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·doesn │ ' │ t` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `do │ es │ n │ 't` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `do │ es │ n │ 't` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `do │ es │ n │ 't` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `d │ o │ e │ s │ n │ 't` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `d │ o │ e │ s │ n │ 't` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `d │ o │ e │ s │ n │ 't` |

## Tokenization splits text into pieces.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces.` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `Token │ ization │ ·sp │ lits │ ·text │ ·into │ ·pieces │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `T │ oken │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `T │ oken │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Token │ ization │ ·split │ s │ ·text │ ·into │ ·pieces │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 8 | ✓ | `T │ oken │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·Token │ ization │ ·spl │ its │ ·text │ ·into │ ·pieces │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Token │ ization │ · │ splits │ ·text │ ·into │ ·pieces │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·To │ ken │ ization │ ·split │ s │ ·text │ ·into │ ·pieces │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·To │ ken │ ization │ ·split │ s │ ·text │ ·into │ ·pieces │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 9 | ✓ | `Token │ ization │ ·split │ s │ ·text │ ·into │ ·piece │ s │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 9 | ✓ | `Token │ ization │ ·split │ s │ ·text │ ·into │ ·piece │ s │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·To │ ken │ ization │ ·split │ s │ ·text │ ·into │ ·pieces │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 10 | ✓ | `T │ oken │ ization │ ·sp │ l │ its │ ·text │ ·into │ ·pieces │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 10 | ✓ | `To │ ken │ ization │ ·split │ s │ ·text │ ·into │ ·piece │ s │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 10 | ✓ | `Tok │ eni │ zation │ ·split │ s │ ·text │ ·into │ ·pie │ ces │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 10 | ✓ | `T │ ok │ eni │ zation │ ·spli │ ts │ ·text │ ·into │ ·pieces │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 10 | ✓ | `T │ ok │ eni │ zation │ ·spli │ ts │ ·text │ ·into │ ·pieces │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 10 | ✓ | `T │ ok │ eni │ zation │ ·spli │ ts │ ·text │ ·into │ ·pieces │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 11 | ✓ | `T │ ok │ eni │ zation │ ·sp │ li │ ts │ ·text │ ·into │ ·pieces │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 11 | ✓ | `T │ ok │ eni │ zation │ ·sp │ li │ ts │ ·text │ ·into │ ·pieces │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 11 | ✓ | `T │ ok │ eni │ zation │ ·sp │ li │ ts │ ·text │ ·into │ ·pieces │ .` |

## The quick brown fox jumps over the lazy dog.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 9 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over·the │ ·lazy │ ·dog │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over·the │ ·lazy │ ·dog │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over·the │ ·lazy │ ·dog │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 11 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jum │ ps │ ·over·the │ ·la │ zy │ ·dog │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 11 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jum │ ps │ ·over·the │ ·la │ zy │ ·dog │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 12 | ✓ | `The │ ·quick │ ·brown │ ·fo │ x │ ·jum │ ps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 12 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jum │ ps │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 12 | ✓ | `·The │ ·quick │ ·brown │ ·fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 12 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jum │ ps │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 12 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jum │ ps │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 12 | ✓ | `·The │ ·quick │ ·brown │ ·fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 12 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 12 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jum │ ps │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 12 | ✓ | `·The │ ·quick │ ·brown │ ·fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 12 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 12 | ✓ | `·The │ ·quick │ ·brown │ ·fo │ x │ ·jum │ ps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 13 | ✓ | `The │ ·quick │ ·brown │ · │ fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 13 | ✓ | `·The │ ·quick │ ·brown │ · │ fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 13 | ✓ | `·The │ ·quick │ ·brown │ · │ fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 14 | ✓ | `The │ ·quick │ ·bro │ wn │ ·fo │ x │ ·ju │ mps │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |

## Romanian uses five letters with diacritics.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacritics │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacritics │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 8 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·dia │ critic │ s │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 9 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 9 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 9 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diac │ ri │ tics │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·dia │ critic │ s │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 9 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 9 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 9 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 9 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diac │ ri │ tics │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·dia │ critic │ s │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `·Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·dia │ crit │ ics │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·dia │ critic │ s │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 10 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diac │ ri │ tics │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 10 | ✓ | `Romanian │ ·uses │ ·fi │ ve │ ·let │ ters │ ·with │ ·diacri │ tics │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 10 | ✓ | `Romanian │ ·use │ s │ ·five │ ·letter │ s │ ·with │ ·diacritic │ s │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `Roman │ ian │ ·uses │ ·five │ ·letters │ ·with │ ·di │ acri │ tics │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `Roman │ ian │ ·uses │ ·five │ ·letters │ ·with │ ·di │ ac │ rit │ ics │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `Roman │ ian │ ·uses │ ·five │ ·letters │ ·with │ ·di │ ac │ rit │ ics │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `Roman │ ian │ ·uses │ ·five │ ·letters │ ·with │ ·di │ ac │ rit │ ics │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 11 | ✓ | `·Romania │ n │ ·use │ s │ ·five │ ·letters │ ·with │ ·dia │ cri │ tics │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 13 | ✓ | `Romania │ n │ ·use │ s │ ·five │ ·letter │ s │ ·with │ ·di │ a │ critic │ s │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 13 | ✓ | `Romania │ n │ ·use │ s │ ·five │ ·letter │ s │ ·with │ ·di │ a │ critic │ s │ .` |
