# Numbers, dates, money

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## 12.345,67 lei

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·12. │ 345 │ , │ 67 │ ·lei` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `12 │ . │ 345 │ , │ 67 │ ·lei` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `12 │ . │ 345 │ , │ 67 │ ·lei` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `12 │ . │ 345 │ , │ 67 │ ·lei` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `12 │ . │ 34 │ 5 │ , │ 67 │ ·lei` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-64k](../tokenizers/roen-64k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-96k](../tokenizers/roen-96k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-128k](../tokenizers/roen-128k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 11 | ✓ | `· │ 1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 11 | ✓ | `· │ 1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 11 | ✓ | `· │ 1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 11 | ✓ | `· │ 1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 11 | ✓ | `· │ 1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |

## 1 decembrie 1918

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·1 │ ·decembrie │ ·1918` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `1 │ ·decembrie │ · │ 19 │ 18` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `1 │ ·dec │ emb │ rie │ · │ 191 │ 8` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `1 │ ·dece │ mb │ rie │ · │ 191 │ 8` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `1 │ ·dece │ mb │ rie │ · │ 1 │ 918` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `· │ 1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `· │ 1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `· │ 1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `· │ 1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `· │ 1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `1 │ ·dec │ emb │ rie │ · │ 1 │ 9 │ 1 │ 8` |

## ora 07:42

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·ora │ ·07 │ :42` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `ora │ · │ 07 │ : │ 42` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `ora │ · │ 07 │ : │ 42` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `ora │ · │ 07 │ : │ 42` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `ora │ · │ 07 │ : │ 42` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `or │ a │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `or │ a │ · │ 0 │ 7 │ : │ 4 │ 2` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `or │ a │ · │ 0 │ 7 │ : │ 4 │ 2` |

## 3,5%

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `· │ 3,5%` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `3 │ , │ 5 │ %` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `· │ 3 │ , │ 5 │ %` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `· │ 3 │ , │ 5 │ %` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `· │ 3 │ , │ 5 │ %` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `· │ 3 │ , │ 5 │ %` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `· │ 3 │ , │ 5 │ %` |

## 2026-12-30

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·20 │ 26 │ -12- │ 30` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `20 │ 26 │ - │ 12 │ - │ 30` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `202 │ 6 │ - │ 12 │ - │ 30` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `202 │ 6 │ - │ 12 │ - │ 30` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `2 │ 026 │ - │ 12 │ - │ 30` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-64k](../tokenizers/roen-64k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-96k](../tokenizers/roen-96k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-128k](../tokenizers/roen-128k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 11 | ✓ | `· │ 2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 11 | ✓ | `· │ 2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 11 | ✓ | `· │ 2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 11 | ✓ | `· │ 2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 11 | ✓ | `· │ 2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |

## 1.000.000

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·1. │ 000.000` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `1 │ . │ 000 │ . │ 000` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `1 │ . │ 000 │ . │ 000` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `1 │ . │ 000 │ . │ 000` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `1 │ . │ 00 │ 0 │ . │ 00 │ 0` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-64k](../tokenizers/roen-64k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-96k](../tokenizers/roen-96k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-128k](../tokenizers/roen-128k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 10 | ✓ | `· │ 1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 10 | ✓ | `· │ 1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 10 | ✓ | `· │ 1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `· │ 1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✓ | `· │ 1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |

## a XX-a

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 3 | ✓ | `a │ ·XX │ -a` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·a │ ·XX │ - │ a` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·a │ ·XX │ - │ a` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·a │ ·XX │ - │ a` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·a │ ·XX │ - │ a` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·a │ ·XX │ - │ a` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `a │ ·XX │ - │ a` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·a │ ·XX │ - │ a` |

## Anul 2026

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·Anul │ ·20 │ 26` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Anul │ · │ 20 │ 26` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `An │ ul │ · │ 202 │ 6` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `An │ ul │ · │ 202 │ 6` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `An │ ul │ · │ 2 │ 026` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Anul │ · │ 2 │ 0 │ 2 │ 6` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `An │ ul │ · │ 2 │ 0 │ 2 │ 6` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `An │ ul │ · │ 2 │ 0 │ 2 │ 6` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `An │ ul │ · │ 2 │ 0 │ 2 │ 6` |

## tel. 0721 000 000

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·tel │ . │ ·07 │ 21 │ ·000 │ ·000` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `tel │ .· │ 0 │ 721 │ · │ 000 │ · │ 000` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `tel │ . │ · │ 072 │ 1 │ · │ 000 │ · │ 000` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `tel │ . │ · │ 072 │ 1 │ · │ 000 │ · │ 000` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 11 | ✓ | `tel │ . │ · │ 07 │ 21 │ · │ 00 │ 0 │ · │ 00 │ 0` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-64k](../tokenizers/roen-64k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 15 | ✓ | `·tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-96k](../tokenizers/roen-96k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 15 | ✓ | `·tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-128k](../tokenizers/roen-128k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 15 | ✓ | `·tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 15 | ✓ | `·tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 15 | ✓ | `·tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |
