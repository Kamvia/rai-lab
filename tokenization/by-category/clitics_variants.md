# Clitics: capitals, missing diacritics, dash and apostrophe variants

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## S-A DUS ACASĂ.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `S │ -A │ ·D │ US │ ·AC │ ASĂ │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `S │ -A │ ·D │ US │ ·AC │ ASĂ │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `S │ -A │ ·D │ US │ ·AC │ ASĂ │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 7 | ✓ | `S │ -A │ ·D │ US │ ·AC │ ASĂ │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `S │ -A │ ·D │ US │ ·AC │ ASĂ │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 7 | ✓ | `S │ -A │ ·D │ US │ ·AC │ ASĂ │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `S │ -A │ ·D │ US │ ·AC │ ASĂ │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `⟦^^⟧ │ ⟦s-a⟧ │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `⟦^^⟧ │ ⟦s-a⟧ │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `S │ -A │ ·DUS │ ·AC │ AS │ ‹C4› │ ‹82› │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·S │ - │ A │ ·D │ US │ ·A │ CAS │ Ă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 9 | ✓ | `S │ - │ A │ ·D │ US │ ·A │ CAS │ Ă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·S │ - │ A │ ·D │ US │ · │ ACA │ SĂ │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 9 | ✓ | `S │ - │ A │ ·D │ US │ ·A │ CAS │ Ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·S │ - │ A │ ·D │ US │ · │ ACA │ SĂ │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 9 | ✓ | `S │ - │ A │ ·D │ US │ ·A │ CAS │ Ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ ‹C4› │ ‹82› │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·S │ - │ A │ · │ DUS │ ·A │ CAS │ Ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `S │ - │ A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·S │ - │ A │ ·D │ US │ ·A │ CAS │ Ă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·S │ - │ A │ ·D │ US │ ·AC │ AS │ ‹C4› │ ‹82› │ .` |

## ÎNTR-O ZI.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^^⟧ │ ⟦într-o⟧ │ ·ZI │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^^⟧ │ ⟦într-o⟧ │ ·ZI │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·ÎNTR │ - │ O │ ·ZI │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `ÎN │ TR │ -O │ ·Z │ I │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `ÎN │ TR │ -O │ · │ ZI │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Î │ NT │ R │ -O │ ·ZI │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·ÎNTR │ - │ O │ · │ ZI │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Î │ NT │ R │ -O │ ·ZI │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Î │ NT │ R │ -O │ ·ZI │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Î │ NT │ R │ -O │ ·ZI │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Î │ N │ TR │ -O │ ·Z │ I.` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Î │ N │ TR │ -O │ ·Z │ I.` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·ÎN │ TR │ - │ O │ ·ZI │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·ÎN │ TR │ - │ O │ ·ZI │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·ÎN │ TR │ - │ O │ · │ ZI │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Î │ N │ TR │ -O │ ·Z │ I │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Î │ N │ TR │ -O │ ·Z │ I │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Î │ N │ TR │ -O │ ·Z │ I │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `· │ ÎN │ TR │ - │ O │ · │ ZI │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Î │ N │ TR │ - │ O │ ·Z │ I │ .` |

## s-a dus.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `⟦s-a⟧·dus │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `⟦s-a⟧ │ ·dus │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `s-a │ ·dus │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `s-a │ ·dus │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `s │ -a │ ·dus │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·s │ - │ a │ ·dus │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·s │ - │ a │ ·dus │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·s │ - │ a │ ·dus │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `s │ -a │ ·d │ us │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·s │ - │ a │ ·dus │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·s │ - │ a │ ·dus │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `s │ - │ a │ ·dus │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·s │ - │ a │ ·dus │ .` |

## Sa-mi spui.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦~⟧⟦să-mi⟧ │ ·spui │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Sa │ - │ mi │ ·spui │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `S │ a │ -mi │ ·spui │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦~⟧ │ ⟦să-mi⟧ │ ·spui │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Sa │ - │ mi │ ·spui │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `S │ a │ -mi │ ·spui │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Sa │ - │ mi │ ·spui │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `S │ a │ -mi │ ·spui │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Sa │ -mi │ ·sp │ ui │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Sa │ -mi │ ·sp │ ui │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Sa │ - │ mi │ ·spui │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Sa │ - │ mi │ ·spui │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Sa │ - │ mi │ ·spui │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Sa │ -m │ i │ ·sp │ ui │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Sa │ -m │ i │ ·sp │ ui │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Sa │ - │ mi │ ·sp │ ui │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Sa │ - │ mi │ ·sp │ ui │ .` |

## Si-a luat haina.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦~⟧⟦și-a⟧ │ ·luat │ ·haina │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Si │ - │ a │ ·luat │ ·haina │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Si │ -a │ ·luat │ ·hain │ a │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦~⟧ │ ⟦și-a⟧ │ ·luat │ ·haina │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Si │ - │ a │ ·luat │ ·haina │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Si │ -a │ ·luat │ ·hain │ a │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Si │ - │ a │ ·luat │ ·haina │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Si │ -a │ ·luat │ ·hain │ a │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Si │ -a │ ·lu │ at │ ·h │ aina │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Si │ -a │ ·lu │ at │ ·h │ aina │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Si │ -a │ ·lu │ at │ ·h │ aina │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Si │ -a │ ·lu │ at │ ·h │ aina │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Si │ -a │ ·lu │ at │ ·ha │ ina │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Si │ - │ a │ ·luat │ ·hai │ na │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Si │ - │ a │ ·luat │ ·ha │ ina │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Si │ - │ a │ ·luat │ ·ha │ ina │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Si │ - │ a │ ·luat │ ·ha │ ina │ .` |

## Intr-o zi.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `Intr-o │ ·zi.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `Intr-o │ ·zi.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `⟦^⟧⟦~⟧⟦într-o⟧ │ ·zi.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Intr │ - │ o │ ·zi │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦~⟧ │ ⟦într-o⟧ │ ·zi │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Intr │ - │ o │ ·zi │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Intr │ - │ o │ ·zi │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `In │ tr │ -o │ ·zi │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `In │ tr │ -o │ ·zi │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `In │ tr │ -o │ ·zi │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `Int │ r │ -o │ ·zi │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Intr │ - │ o │ ·zi │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Intr │ - │ o │ ·zi │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Intr │ - │ o │ ·zi │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Intr │ - │ o │ ·zi │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Int │ r │ - │ o │ ·zi │ .` |

## Da-mi-l!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `Da │ -mi │ -l │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `Da │ -m │ i │ -l │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `Da │ -m │ i │ -l │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Da │ - │ mi │ -l │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Da │ - │ mi │ - │ l │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Da │ - │ mi │ - │ l │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Da │ - │ mi │ - │ l │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Da │ - │ mi │ - │ l │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Da │ - │ mi │ - │ l │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Da │ - │ mi │ - │ l │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Da │ - │ mi │ - │ l │ !` |

## Dandu-i-le.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `D │ andu-i │ -le │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `D │ andu-i │ -le │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `D │ andu-i │ -le │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Dan │ du │ -i │ -le │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `D │ and │ u │ -i │ -le │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `D │ and │ u │ -i │ -le │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `D │ andu │ - │ i- │ le │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Da │ ndu │ - │ i │ - │ le │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Da │ ndu │ - │ i │ - │ le │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Da │ ndu │ - │ i │ - │ le │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Da │ ndu │ - │ i │ - │ le │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Da │ ndu │ - │ i │ - │ le │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Da │ ndu │ - │ i │ - │ le │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Dan │ du │ - │ i │ - │ le │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·D │ andu │ - │ i │ - │ le │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `D │ andu │ - │ i │ - │ le │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Dan │ du │ - │ i │ - │ le │ .` |

## Sa-si ia haina.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦~⟧⟦să-și⟧ │ ·ia │ ·haina │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Sa │ - │ si │ ·ia │ ·haina │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦~⟧ │ ⟦să-și⟧ │ ·ia │ ·haina │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Sa │ - │ si │ ·ia │ ·haina │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Sa │ - │ si │ ·ia │ ·haina │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `Sa │ -s │ i │ ·ia │ ·h │ aina │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Sa │ -s │ i │ ·ia │ ·h │ aina │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `Sa │ -s │ i │ ·ia │ ·h │ aina │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Sa │ -s │ i │ ·ia │ ·h │ aina │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Sa │ - │ si │ ·ia │ ·ha │ ina │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Sa │ - │ si │ ·ia │ ·hai │ na │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Sa │ - │ si │ ·ia │ ·ha │ ina │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Sa │ - │ si │ ·ia │ ·ha │ ina │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Sa │ - │ si │ ·i │ a │ ·ha │ ina │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 9 | ✓ | `S │ a │ -si │ · │ i │ a │ ·hain │ a │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 9 | ✓ | `S │ a │ -si │ · │ i │ a │ ·hain │ a │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 9 | ✓ | `S │ a │ -si │ · │ i │ a │ ·hain │ a │ .` |

## S–a dus.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `S │ –a │ ·dus │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦–⟧ │ ⟦s-a⟧·dus │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·S │ – │ a │ ·dus │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦–⟧ │ ⟦s-a⟧ │ ·dus │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·S │ – │ a │ ·dus │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·S │ – │ a │ ·dus │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `S │ –a │ ·d │ us │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·S │ – │ a │ ·dus │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·S │ – │ a │ ·dus │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·S │ – │ a │ ·dus │ .` |

## S‑a dus.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦‑⟧ │ ⟦s-a⟧·dus │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·S │ ‑ │ a │ ·dus │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦‑⟧ │ ⟦s-a⟧ │ ·dus │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·S │ ‑ │ a │ ·dus │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·S │ ‑ │ a │ ·dus │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✗ | `·S │ ‐ │ a │ ·dus │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·S │ ‑ │ a │ ·dus │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·S │ ‑ │ a │ ·dus │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `S │ ‑ │ a │ ·d │ us │ .` |

## S - a dus.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `S │ ·-·a │ ·dus │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `S │ ·-·a │ ·dus │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `S │ ·-·a │ ·dus │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `S │ ·-·a │ ·dus │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `S │ ·-·a │ ·d │ us │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·S │ ·- │ ·a │ ·dus │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·S │ ·- │ ·a │ ·dus │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·S │ ·- │ ·a │ ·dus │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·S │ · │ - │ ·a │ ·dus │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·S │ · │ - │ ·a │ ·dus │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·S │ · │ - │ ·a │ ·dus │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `S │ · │ - │ · │ a │ ·dus │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `S │ · │ - │ · │ a │ ·dus │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `S │ · │ - │ · │ a │ ·dus │ .` |

## Sa dus acasă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Sa │ ·dus │ ·acasă.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·Sa │ ·dus │ ·acasă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·Sa │ ·dus │ ·acasă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·Sa │ ·dus │ ·acasă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·Sa │ ·dus │ ·acasă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·Sa │ ·dus │ ·acasă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·Sa │ ·dus │ ·acasă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Sa │ ·dus │ ·ac │ asă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Sa │ ·dus │ ·ac │ asă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `S │ a │ ·dus │ ·acas │ ă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `S │ a │ ·dus │ ·acas │ ă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `S │ a │ ·dus │ ·acas │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Sa │ ·dus │ ·ac │ as │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Sa │ ·dus │ ·ac │ as │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Sa │ ·dus │ ·ac │ as │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `Sa │ ·d │ us │ ·ac │ as │ ă │ .` |

## S'a dus.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦'⟧ │ ⟦s-a⟧·dus │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·S │ ' │ a │ ·dus │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `S │ ' │ a │ ·dus │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦'⟧ │ ⟦s-a⟧ │ ·dus │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·S │ ' │ a │ ·dus │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `S │ ' │ a │ ·dus │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·S │ ' │ a │ ·dus │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `S │ ' │ a │ ·dus │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `S │ 'a │ ·d │ us │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `S │ ' │ a │ ·dus │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·S │ ' │ a │ ·dus │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·S │ ' │ a │ ·dus │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `S │ ' │ a │ ·dus │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·S │ ' │ a │ ·dus │ .` |

## Într'o zi.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Într │ 'o │ ·zi.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Într │ 'o │ ·zi.` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Într │ 'o │ ·zi │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦'⟧ │ ⟦într-o⟧ │ ·zi.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Într │ ' │ o │ ·zi │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Într │ ' │ o │ ·zi │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Într │ ' │ o │ ·zi │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Într │ ' │ o │ ·zi │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦'⟧ │ ⟦într-o⟧ │ ·zi │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Într │ ' │ o │ ·zi │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Într │ ' │ o │ ·zi │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Într │ ' │ o │ ·zi │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Într │ ' │ o │ ·zi │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `În │ tr │ 'o │ ·zi │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Într │ ' │ o │ ·zi │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Într │ ' │ o │ ·zi │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Într │ ' │ o │ ·zi │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Î │ n │ tr │ 'o │ ·zi │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Î │ n │ tr │ 'o │ ·zi │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Î │ nt │ r │ 'o │ ·zi │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Î │ ntr │ ' │ o │ ·zi │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `Î │ nt │ r │ ' │ o │ ·zi │ .` |
