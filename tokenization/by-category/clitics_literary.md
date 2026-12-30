# Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Dusu-s-a.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Dus │ u │ -s │ -a │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `D │ usu │ -s │ - │ a.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Du │ su │ - │ s │ - │ a │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Du │ s │ u │ - │ s │ -a │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Du │ su │ - │ s │ - │ a │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Du │ s │ u │ - │ s │ -a │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Du │ su │ - │ s │ - │ a │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Du │ s │ u │ - │ s │ -a │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Du │ su │ - │ s │ - │ a │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·D │ usu │ - │ s │ - │ a │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `D │ usu │ - │ s │ - │ a │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Dus │ u │ - │ s │ - │ a │ .` |

## Văzutu-l-am.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `V │ ă │ z │ utu │ -l │ -am │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `V │ ă │ z │ utu │ -l │ -am │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Vă │ zut │ u │ - │ l │ - │ am │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Vă │ zut │ u │ - │ l │ - │ am │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Vă │ zut │ u │ - │ l │ - │ am │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `V │ ă │ z │ ut │ u │ -l │ -am │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `V │ ă │ z │ ut │ u │ -l │ -am │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `V │ ă │ z │ utu │ -l │ - │ am │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Vă │ zu │ tu │ - │ l │ - │ am │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·Vă │ z │ utu │ - │ l │ - │ am │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Vă │ zu │ tu │ - │ l │ - │ am │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `V │ ă │ z │ utu │ - │ l │ - │ am │ .` |

## Fost-a odată ca niciodată.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată.` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată.` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Fost │ - │ a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Fost │ - │ a │ ·odată │ ·ca │ ·niciodată │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·Fost │ - │ a │ ·odată │ ·ca │ ·niciodată │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Fost │ - │ a │ ·odată │ ·ca │ ·niciodată │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Fost │ - │ a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `· │ Fost │ - │ a │ ·odată │ ·ca │ ·niciodată │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `Fost │ -a │ ·odat │ ă │ ·ca │ ·niciodat │ ă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `Fost │ -a │ ·odat │ ă │ ·ca │ ·niciodat │ ă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `Fost │ -a │ ·odat │ ă │ ·ca │ ·niciodat │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 10 | ✓ | `F │ ost │ -a │ ·od │ ată │ ·ca │ ·nici │ od │ ată │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `F │ ost │ - │ a │ ·od │ ată │ ·ca │ ·nicio │ dată │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 11 | ✓ | `F │ ost │ -a │ ·o │ dat │ ă │ ·ca │ ·nic │ iod │ ată │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `F │ ost │ -a │ ·o │ dat │ ă │ ·ca │ ·nic │ iod │ ată │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 12 | ✓ | `F │ ost │ -a │ ·od │ at │ ă │ ·ca │ ·nic │ iod │ at │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `F │ ost │ -a │ ·od │ at │ ă │ ·ca │ ·nic │ iod │ at │ ă │ .` |

## Inima-mi bate.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `In │ ima │ -mi │ ·bate │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Inim │ a │ -mi │ ·bate │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Inima │ - │ mi │ ·bate │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Inim │ a │ -mi │ ·bate │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Inima │ - │ mi │ ·bate │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Inim │ a │ -mi │ ·bate │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `In │ ima │ -mi │ ·bate │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `In │ ima │ -mi │ ·bate │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `· │ Inima │ - │ mi │ ·bate │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·In │ ima │ - │ mi │ ·bate │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·In │ ima │ - │ mi │ ·bate │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `In │ ima │ - │ mi │ ·bate │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·In │ ima │ - │ mi │ ·bate │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `In │ ima │ -m │ i │ ·b │ ate │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `In │ ima │ -m │ i │ ·b │ ate │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `In │ ima │ - │ mi │ ·b │ ate │ .` |

## Mama-ți spune.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Mama │ -ți │ ·spune │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Mama │ -ți │ ·spune │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Mama │ -ți │ ·spune │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Mama │ -ți │ ·spune │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Mama │ -ți │ ·spune │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `Mama │ -ți │ ·spune │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Mama │ -ți │ ·spune │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Mama │ - │ ţi │ ·spune │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Mama │ - │ ţi │ ·spune │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Mama │ - │ ţi │ ·spune │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Mama │ - │ ți │ ·spune │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Mama │ - │ ți │ ·spune │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Mama │ - │ ți │ ·spune │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Mama │ - │ ți │ ·spune │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Mama │ - │ ți │ ·sp │ une │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Mama │ - │ ți │ ·sp │ une │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `M │ ama │ - │ ți │ ·sp │ une │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `M │ ama │ - │ ți │ ·sp │ une │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `M │ ama │ - │ ți │ ·sp │ une │ .` |

## Casa-i mare.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Casa │ -i │ ·mare.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Casa │ -i │ ·mare.` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Casa │ -i │ ·mare.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Casa │ - │ i │ ·mare │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Casa │ - │ i │ ·mare │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Casa │ - │ i │ ·mare │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Casa │ - │ i │ ·mare │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Casa │ - │ i │ ·mare │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Casa │ - │ i │ ·mare │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `C │ asa │ -i │ ·mare │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `C │ asa │ -i │ ·mare │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `Casa │ - │ i │ ·mare │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Casa │ - │ i │ ·mare │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Casa │ - │ i │ ·mare │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Casa │ - │ i │ ·mare │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Casa │ - │ i │ ·mare │ .` |

## Uite-l!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `Uite │ -l │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Uite │ -l │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Uite │ -l │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·Uite │ - │ l │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Uit │ e │ -l │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·Uite │ - │ l │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Uit │ e │ -l │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·Uite │ - │ l │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Uit │ e │ -l │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `U │ ite │ -l │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `U │ ite │ -l │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `U │ ite │ -l │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `U │ ite │ -l │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `U │ ite │ -l │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·Uite │ - │ l │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Uit │ e │ - │ l │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `U │ ite │ - │ l │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Uit │ e │ - │ l │ !` |

## Iată-l!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `Iată │ -l │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `Iată │ -l │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `Iată │ -l │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·Iată │ - │ l │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `I │ ată │ -l │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·Iată │ - │ l │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `I │ ată │ -l │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·Iată │ - │ l │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `I │ ată │ -l │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `I │ ată │ -l │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `I │ ată │ -l │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `I │ ată │ -l │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·Iată │ - │ l │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·Iată │ - │ l │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·Iată │ - │ l │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `I │ at │ ă │ -l │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `I │ at │ ă │ -l │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `I │ ată │ - │ l │ !` |

## Iat-o!

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `I │ at │ -o │ !` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·I │ at │ - │ o │ !` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·I │ at │ - │ o │ !` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·I │ at │ - │ o │ !` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `I │ at │ - │ o │ !` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·I │ at │ - │ o │ !` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·I │ at │ - │ o │ !` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `I │ at │ - │ o │ !` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·I │ at │ - │ o │ !` |

## Adu-ți aminte.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Adu │ -ţi │ ·aminte │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Adu │ -ţi │ ·aminte │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Adu │ -ţi │ ·aminte │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Adu │ -ţi │ ·aminte │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Adu │ -ţi │ ·aminte │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Adu │ -ţi │ ·aminte │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Adu │ -ţi │ ·aminte │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `A │ du │ -ți │ ·aminte │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `A │ du │ -ţi │ ·aminte │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `A │ du │ -ţi │ ·aminte │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `A │ du │ -ți │ ·aminte │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `A │ du │ -ți │ ·aminte │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `A │ du │ -ți │ ·aminte │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Ad │ u │ -ţi │ ·aminte │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Adu │ - │ ţi │ ·aminte │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `A │ du │ -ţi │ ·aminte │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `A │ du │ -ți │ ·aminte │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `A │ du │ -ți │ ·aminte │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `A │ du │ -ți │ ·aminte │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Adu │ - │ ţi │ ·aminte │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Adu │ - │ ți │ ·aminte │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Adu │ - │ ți │ ·aminte │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·A │ du │ - │ ţi │ ·aminte │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `A │ d │ u │ -ţi │ ·aminte │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·A │ du │ - │ ți │ ·aminte │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `A │ du │ - │ ți │ ·am │ inte │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `A │ du │ - │ ți │ ·am │ inte │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `A │ du │ - │ ți │ ·am │ inte │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `A │ du │ - │ ți │ ·am │ inte │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `A │ du │ - │ ți │ ·am │ inte │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `A │ du │ - │ ți │ ·amin │ te │ .` |
