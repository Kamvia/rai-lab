# Multi-word expressions (de asemenea, în ceea ce privește)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## de asemenea

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·de │ ·asemenea` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `de │ ·asemenea` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `de │ ·asemenea` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·de │ ·asemenea` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `de │ ·asemenea` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·de │ ·asemenea` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `de │ ·asemenea` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `de │ ·asemenea` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 2 | ✓ | `de │ ·asemenea` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·de │ ·asemenea` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·de │ ·asemenea` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 2 | ✓ | `de │ ·asemenea` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·de │ ·asemenea` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `de │ ·a │ sem │ ene │ a` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `de │ ·a │ sem │ ene │ a` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `de │ ·a │ sem │ ene │ a` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `de │ ·a │ sem │ ene │ a` |

## în ceea ce privește

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `în │ ·ceea·ce·priveşte` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `în │ ·ceea·ce·privește` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `în │ ·ceea·ce·privește` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·privește` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·privește` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·privește` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·privește` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·privește` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·în │ ·ceea │ ·ce │ ·privește` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·în │ ·ceea │ ·ce │ ·privește` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·în │ ·ceea │ ·ce │ ·privește` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `în │ ·ceea │ ·ce │ ·prive │ ște` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `în │ ·ceea │ ·ce │ ·pr │ ive │ ște` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `în │ ·c │ eea │ ·ce │ ·prive │ ș │ te` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `î │ n │ ·c │ eea │ ·ce │ ·prive │ ș │ te` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `î │ n │ ·c │ eea │ ·ce │ ·prive │ ș │ te` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `î │ n │ ·c │ ee │ a │ ·ce │ ·pri │ ve │ ș │ te` |

## în conformitate cu

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `în │ ·conformitate·cu` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `în │ ·conformitate·cu` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `în │ ·conformitate·cu` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·în │ ·conformitate │ ·cu` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·în │ ·conformitate │ ·cu` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·în │ ·conformitate │ ·cu` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·în │ ·conformitate │ ·cu` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·în │ ·conformitate │ ·cu` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·în │ ·conformitate │ ·cu` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `în │ ·conform │ itate │ ·cu` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `în │ ·conform │ itate │ ·cu` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `în │ ·conform │ itate │ ·cu` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `î │ n │ ·conform │ itate │ ·cu` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `î │ n │ ·conform │ itate │ ·cu` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `î │ n │ ·conform │ itate │ ·cu` |

## pe de altă parte

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `pe │ ·de·altă·parte` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `pe │ ·de·altă·parte` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `pe │ ·de·altă·parte` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·pe │ ·de │ ·altă │ ·parte` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·pe │ ·de │ ·altă │ ·parte` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·pe │ ·de │ ·altă │ ·parte` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·pe │ ·de │ ·altă │ ·parte` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·pe │ ·de │ ·altă │ ·parte` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·pe │ ·de │ ·altă │ ·parte` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |

## în același timp

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `în │ ·acelaşi·timp` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `în │ ·același·timp` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `în │ ·același·timp` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `în │ ·același │ ·timp` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `în │ ·acelaşi │ ·timp` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·în │ ·acelaşi │ ·timp` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `în │ ·acelaşi │ ·timp` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `în │ ·același │ ·timp` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `în │ ·același │ ·timp` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `în │ ·același │ ·timp` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `în │ ·acelaşi │ ·timp` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `în │ ·acelaşi │ ·timp` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·în │ ·acelaşi │ ·timp` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `în │ ·acelaşi │ ·timp` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `în │ ·același │ ·timp` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `în │ ·acelaşi │ ·timp` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `în │ ·acelaşi │ ·timp` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·în │ ·acelaşi │ ·timp` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `în │ ·acelaşi │ ·timp` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·în │ ·același │ ·timp` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·în │ ·același │ ·timp` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·în │ ·același │ ·timp` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `în │ ·acelaş │ i │ ·timp` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `în │ ·acelaş │ i │ ·timp` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `în │ ·acelaş │ i │ ·timp` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `în │ ·acela │ și │ ·timp` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `în │ ·acela │ și │ ·timp` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `î │ n │ ·ac │ ela │ și │ ·timp` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `î │ n │ ·ac │ ela │ și │ ·timp` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `în │ ·ace │ la │ și │ ·tim │ p` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `î │ n │ ·ac │ ela │ și │ ·tim │ p` |

## din ce în ce mai mult

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `din │ ·ce │ ·în·ce │ ·mai·mult` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `din │ ·ce │ ·în·ce │ ·mai·mult` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `din │ ·ce │ ·în·ce │ ·mai·mult` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |

## cu toate acestea

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `cu │ ·toate·acestea` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `cu │ ·toate·acestea` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `cu │ ·toate·acestea` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·cu │ ·toate │ ·acestea` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·cu │ ·toate │ ·acestea` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·cu │ ·toate │ ·acestea` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·cu │ ·toate │ ·acestea` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·cu │ ·toate │ ·acestea` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·cu │ ·toate │ ·acestea` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `cu │ ·to │ ate │ ·ace │ ste │ a` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `cu │ ·to │ ate │ ·ace │ ste │ a` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `cu │ ·to │ ate │ ·ac │ est │ ea` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `cu │ ·to │ ate │ ·ac │ est │ ea` |

## în primul rând

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `în │ ·primul·rând` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `în │ ·primul·rând` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `în │ ·primul·rând` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·în │ ·primul │ ·rând` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·în │ ·primul │ ·rând` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·în │ ·primul │ ·rând` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·în │ ·primul │ ·rând` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·în │ ·primul │ ·rând` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `în │ ·primul │ ·rând` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·în │ ·primul │ ·rând` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `în │ ·primul │ ·r │ ând` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `î │ n │ ·prim │ ul │ ·r │ ând` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `î │ n │ ·prim │ ul │ ·r │ ând` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `în │ ·prim │ ul │ ·r │ â │ nd` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `î │ n │ ·prim │ ul │ ·r │ â │ nd` |

## la nivel național

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `la │ ·nivel │ ·național` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·la │ ·nivel │ ·naţional` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `la │ ·nivel │ ·național` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `la │ ·nivel │ ·național` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `la │ ·nivel │ ·național` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·la │ ·nivel │ ·naţional` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `la │ ·nivel │ ·național` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `·la │ ·nivel │ ·naţional` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `la │ ·nivel │ ·național` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `la │ ·nivel │ ·național` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·la │ ·nivel │ ·național` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·la │ ·nivel │ ·național` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·la │ ·nivel │ ·național` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `la │ ·nivel │ ·na │ țional` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `la │ ·nivel │ ·na │ țional` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `la │ ·nivel │ ·na │ ț │ ional` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `la │ ·nivel │ ·na │ ț │ ional` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `la │ ·nivel │ ·na │ ț │ ional` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `la │ ·n │ ivel │ ·na │ ț │ ional` |

## în cazul în care

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `în │ ·cazul·în·care` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `în │ ·cazul·în·care` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `în │ ·cazul·în·care` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·în │ ·cazul │ ·în │ ·care` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·în │ ·cazul │ ·în │ ·care` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·în │ ·cazul │ ·în │ ·care` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·în │ ·cazul │ ·în │ ·care` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·în │ ·cazul │ ·în │ ·care` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·în │ ·cazul │ ·în │ ·care` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `în │ ·caz │ ul │ ·în │ ·care` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `î │ n │ ·caz │ ul │ ·în │ ·care` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `î │ n │ ·caz │ ul │ ·în │ ·care` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `în │ ·c │ az │ ul │ ·în │ ·care` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `î │ n │ ·c │ az │ ul │ ·în │ ·care` |

## Monitorul Oficial al României

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Monitorul │ ·Oficial │ ·al·României` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Monitorul │ ·Oficial │ ·al·României` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Monitorul │ ·Oficial │ ·al·României` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·Românie │ i` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·Românie │ i` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Monitor │ ul │ ·Oficial │ ·al │ ·României` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·României` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·Românie │ i` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·Român │ iei` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·României` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i` |

## Uniunea Europeană

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·Uniunea │ ·Europeană` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·Uniunea │ ·Europeană` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·Uniunea │ ·Europeană` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `Uniunea │ ·Europeană` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·Uniunea │ ·Europeană` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·Uniunea │ ·Europeană` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·Uniunea │ ·Europeană` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `Uniune │ a │ ·Europeană` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `Uniune │ a │ ·Europeană` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `Uniune │ a │ ·Europeană` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `Uni │ unea │ ·European │ ă` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `Uni │ unea │ ·European │ ă` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Uni │ une │ a │ ·European │ ă` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Uni │ une │ a │ ·European │ ă` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Uni │ une │ a │ ·European │ ă` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Uni │ une │ a │ ·European │ ă` |

## Banca Națională a României

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Banca │ ·Naţională │ ·a·României` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Banca │ ·Națională │ ·a·României` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Banca │ ·Națională │ ·a·României` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Banca │ ·Națională │ ·a │ ·României` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Banca │ ·Naţională │ ·a │ ·României` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·Banca │ ·Naţională │ ·a │ ·României` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Banca │ ·Naţională │ ·a │ ·României` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Banca │ ·Națională │ ·a │ ·României` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Banca │ ·Națională │ ·a │ ·României` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Banca │ ·Națională │ ·a │ ·României` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Banca │ ·Naţională │ ·a │ ·României` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Banca │ ·Naţională │ ·a │ ·României` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·Banca │ ·Naţională │ ·a │ ·României` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Banca │ ·Naţională │ ·a │ ·României` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Banca │ ·Națională │ ·a │ ·României` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Banca │ ·Naţională │ ·a │ ·României` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Banca │ ·Naţională │ ·a │ ·României` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·Banca │ ·Naţională │ ·a │ ·României` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Banca │ ·Naţională │ ·a │ ·României` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·Banca │ ·Națională │ ·a │ ·României` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·Banca │ ·Națională │ ·a │ ·României` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Banca │ ·Național │ ă │ ·a │ ·României` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Ban │ ca │ ·Na │ țională │ ·a │ ·României` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Banca │ ·Naţional │ ă │ · │ a │ ·Românie │ i` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Banca │ ·Naţional │ ă │ · │ a │ ·Românie │ i` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Banca │ ·Naţional │ ă │ · │ a │ ·Românie │ i` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `B │ anca │ ·Na │ țională │ ·a │ ·Român │ iei` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `B │ anca │ ·Na │ ț │ ional │ ă │ ·a │ ·României` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `Ban │ ca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `Ban │ ca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `B │ anca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i` |

## Curtea Constituțională

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `Curtea │ ·Constituțională` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `Curtea │ ·Constituţională` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·Curtea │ ·Constituţională` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `Curtea │ ·Constituțională` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `Curtea │ ·Constituțională` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `Curtea │ ·Constituţională` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `Curtea │ ·Constituţională` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·Curtea │ ·Constituţională` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `Curtea │ ·Constituţională` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `Curtea │ ·Constituțională` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `Curtea │ ·Constituţională` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `Curtea │ ·Constituţională` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·Curtea │ ·Constituţională` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `Curtea │ ·Constituţională` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `Curtea │ ·Constituţională` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `Curtea │ ·Constituțională` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `Curtea │ ·Constituțională` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `Curtea │ ·Constituţional │ ă` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `Curtea │ ·Constitu │ ţională` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `Curtea │ ·Constitu │ țională` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `Curtea │ ·Constituţional │ ă` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `Curtea │ ·Constituţional │ ă` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·Curtea │ ·Constitu │ țională` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·Curtea │ ·Constitu │ țională` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `Cur │ tea │ ·Constitu │ țională` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·Curtea │ ·Constit │ u │ țională` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `Cur │ tea │ ·Constitu │ țională` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Cur │ tea │ ·Constitu │ ț │ ional │ ă` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Cur │ tea │ ·Constitu │ ț │ ional │ ă` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Cur │ tea │ ·Constit │ u │ ț │ ional │ ă` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Cur │ tea │ ·Constit │ u │ ț │ ional │ ă` |

## în termen de 30 de zile

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·în │ ·termen │ ·de │ ·30 │ ·de │ ·zile` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `în │ ·termen │ ·de │ · │ 30 │ ·de │ ·zile` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `în │ ·term │ en │ ·de· │ 30 │ ·de │ ·z │ ile` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `în │ ·term │ en │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 30 │ ·de │ ·z │ ile` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 30 │ ·de │ ·z │ ile` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 3 │ 0 │ ·de │ ·z │ ile` |

## potrivit legii

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·potrivit │ ·legii` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `potrivit │ ·legii` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `potrivit │ ·legii` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `potrivit │ ·legii` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `potrivit │ ·legii` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `potrivit │ ·legii` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·potrivit │ ·legii` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `potrivit │ ·legii` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `potrivit │ ·legii` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `potrivit │ ·legii` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `potrivit │ ·legii` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·potrivit │ ·legii` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `potrivit │ ·legii` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `potrivit │ ·legii` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `potrivit │ ·legii` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `potrivit │ ·legii` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·potrivit │ ·legii` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·potrivit │ ·legii` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·potrivit │ ·legii` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `p │ otrivit │ ·legii` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `p │ otrivit │ ·legii` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `potrivit │ · │ legii` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `p │ otrivit │ ·legii` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `potrivit │ · │ legii` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `potrivit │ · │ legii` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `pot │ rivit │ ·leg │ ii` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `pot │ riv │ it │ ·leg │ ii` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `pot │ riv │ it │ ·leg │ ii` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `pot │ riv │ it │ ·leg │ ii` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `pot │ riv │ it │ ·leg │ ii` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `pot │ riv │ it │ ·leg │ ii` |

## s-a dus într-o zi la București

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `⟦s-a⟧·dus │ ⟦într-o⟧·zi │ ·la·București` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `s-a │ ·dus │ ·într-o·zi │ ·la·Bucureşti` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `s-a │ ·dus │ ·într-o·zi │ ·la·București` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦s-a⟧ │ ·dus │ ⟦într-o⟧ │ ·zi │ ·la │ ·București` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·București` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·București` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·București` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·București` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·București` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 10 | ✓ | `·s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 10 | ✓ | `·s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·Bucureşti` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 10 | ✓ | `·s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·Bucureşti` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 10 | ✓ | `·s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·București` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·București` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·București` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 10 | ✓ | `·s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·București` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 11 | ✓ | `s │ -a │ ·d │ us │ ·î │ nt │ r │ -o │ ·zi │ ·la │ ·București` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 13 | ✓ | `s │ -a │ ·dus │ ·în │ tr │ -o │ ·zi │ ·la │ ·B │ uc │ ure │ ș │ ti` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 13 | ✓ | `s │ -a │ ·dus │ ·în │ tr │ -o │ ·zi │ ·la │ ·B │ uc │ ure │ ș │ ti` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 14 | ✓ | `s │ -a │ ·dus │ ·î │ nt │ r │ - │ o │ ·zi │ ·la │ ·Buc │ ure │ ș │ ti` |

## De asemenea, s-a stabilit că nu e cazul.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `De·asemenea, │ ·s-a·stabilit │ ·că·nu·e │ ·cazul │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `De·asemenea, │ ·s-a·stabilit │ ·că │ ·nu·e │ ·cazul │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `De·asemenea, │ ⟦s-a⟧·stabilit │ ·că │ ·nu·e │ ·cazul │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 10 | ✓ | `De │ ·asemenea │ , │ ⟦s-a⟧ │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 12 | ✓ | `·De │ ·asemenea │ , │ ·s │ - │ a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 12 | ✓ | `·De │ ·asemenea │ , │ ·s │ - │ a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 12 | ✓ | `·De │ ·asemenea │ , │ ·s │ - │ a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 12 | ✓ | `·De │ ·asemenea │ , │ ·s │ - │ a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 12 | ✓ | `·De │ ·asemenea │ , │ ·s │ - │ a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 12 | ✓ | `·De │ ·asemenea │ , │ ·s │ - │ a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 13 | ✓ | `De │ ·asemenea │ , │ · │ s │ -a │ ·stabilit │ ·că │ ·nu │ · │ e │ ·cazul │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 13 | ✓ | `De │ ·asemenea │ , │ · │ s │ -a │ ·stabilit │ ·că │ ·nu │ · │ e │ ·cazul │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 13 | ✓ | `De │ ·asemenea │ , │ · │ s │ -a │ ·stabilit │ ·că │ ·nu │ · │ e │ ·cazul │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 13 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabil │ it │ ·că │ ·nu │ ·e │ ·caz │ ul │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 13 | ✓ | `De │ ·asemenea │ , │ ·s │ - │ a │ ·stab │ ilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 16 | ✓ | `De │ ·a │ sem │ ene │ a │ , │ ·s │ -a │ ·stab │ ilit │ ·că │ ·nu │ ·e │ ·caz │ ul │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 16 | ✓ | `De │ ·a │ sem │ ene │ a │ , │ ·s │ -a │ ·stab │ ilit │ ·că │ ·nu │ ·e │ ·caz │ ul │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 17 | ✓ | `De │ ·a │ sem │ ene │ a │ ,·s │ -a │ ·stab │ ilit │ ·c │ ă │ ·nu │ ·e │ ·c │ az │ ul │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 17 | ✓ | `De │ ·a │ sem │ ene │ a, │ ·s │ -a │ ·stab │ ilit │ ·c │ ă │ ·nu │ ·e │ ·c │ az │ ul │ .` |

## În ceea ce mă privește, n-am nimic de adăugat.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 8 | ✓ | `În │ ·ceea·ce │ ·mă │ ·priveşte │ ,·n-am │ ·nimic·de │ ·adăugat │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `În │ ·ceea·ce │ ·mă │ ·privește │ ,·n-am │ ·nimic·de │ ·adăugat │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `În │ ·ceea·ce │ ·mă │ ·privește │ ,⟦n-am⟧ │ ·nimic·de │ ·adăugat │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 11 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ⟦n-am⟧ │ ·nimic │ ·de │ ·adăugat │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 13 | ✓ | `·În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 13 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ · │ n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 13 | ✓ | `·În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 13 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ · │ n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 13 | ✓ | `·În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·adăugat │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 13 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ · │ n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 13 | ✓ | `·În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·adăugat │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 13 | ✓ | `·În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·adăugat │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 14 | ✓ | `·În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·adăuga │ t │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 16 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·prive │ ște │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·ad │ ă │ ugat │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 18 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·pr │ ive │ ște │ , │ ·n │ -am │ ·nim │ ic │ ·de │ ·ad │ ă │ ug │ at │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 21 | ✓ | `Î │ n │ ·c │ eea │ ·ce │ ·m │ ă │ ·prive │ ș │ te │ , │ ·n │ -am │ ·nim │ ic │ ·de │ ·ad │ ă │ ug │ at │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 21 | ✓ | `Î │ n │ ·c │ eea │ ·ce │ ·m │ ă │ ·prive │ ș │ te │ , │ ·n │ -am │ ·nim │ ic │ ·de │ ·ad │ ă │ ug │ at │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 21 | ✓ | `Î │ n │ ·c │ eea │ ·ce │ ·m │ ă │ ·prive │ ș │ te │ ,·n │ - │ am │ ·n │ imic │ ·de │ ·ad │ ă │ ug │ at │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 22 | ✓ | `Î │ n │ ·c │ ee │ a │ ·ce │ ·m │ ă │ ·pri │ ve │ ș │ te │ ,·n │ -am │ ·nim │ ic │ ·de │ ·ad │ ă │ ug │ at │ .` |

## Cu toate acestea, l-am sunat a doua zi.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Cu·toate·acestea, │ ·l-am │ ·sunat │ ·a·doua │ ·zi.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Cu·toate·acestea, │ ·l-am │ ·sunat │ ·a·doua │ ·zi.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `Cu·toate·acestea, │ ⟦l-am⟧ │ ·sunat │ ·a·doua │ ·zi.` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 10 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ⟦l-am⟧ │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 12 | ✓ | `·Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 12 | ✓ | `·Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 12 | ✓ | `·Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 12 | ✓ | `·Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 12 | ✓ | `·Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 13 | ✓ | `Cu │ ·toate │ ·acestea │ , │ · │ l │ -am │ ·sunat │ · │ a │ ·doua │ ·zi │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 13 | ✓ | `Cu │ ·toate │ ·acestea │ , │ · │ l │ -am │ ·sunat │ · │ a │ ·doua │ ·zi │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 13 | ✓ | `Cu │ ·toate │ ·acestea │ , │ · │ l │ -am │ ·sunat │ · │ a │ ·doua │ ·zi │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 13 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sun │ at │ ·a │ ·dou │ a │ ·zi │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 13 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sun │ at │ ·a │ ·doua │ ·zi │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 13 | ✓ | `·Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·suna │ t │ ·a │ ·doua │ ·zi │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 15 | ✓ | `Cu │ ·to │ ate │ ·ac │ est │ ea │ ,·l │ -am │ ·sun │ at │ ·a │ ·dou │ a │ ·zi │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 16 | ✓ | `Cu │ ·to │ ate │ ·ace │ ste │ a │ , │ ·l │ -am │ ·sun │ at │ ·a │ ·dou │ a │ ·zi │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 16 | ✓ | `Cu │ ·to │ ate │ ·ace │ ste │ a │ , │ ·l │ -am │ ·sun │ at │ ·a │ ·dou │ a │ ·zi │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 16 | ✓ | `Cu │ ·to │ ate │ ·ac │ est │ ea │ ,·l │ - │ am │ ·sun │ at │ ·a │ ·dou │ a │ ·zi │ .` |
