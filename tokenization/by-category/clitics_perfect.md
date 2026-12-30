# Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## M-a sunat aseară.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦m-a⟧ │ ·sunat │ ·aseară │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·M │ - │ a │ ·sunat │ ·aseară │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `M │ -a │ ·sunat │ ·asear │ ă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `M │ -a │ ·sunat │ ·ase │ ară │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦m-a⟧ │ ·sunat │ ·ase │ ară │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·M │ - │ a │ ·sunat │ ·aseară │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `M │ -a │ ·sunat │ ·asear │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·M │ - │ a │ ·sunat │ ·aseară │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `M │ -a │ ·sunat │ ·asear │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `M │ -a │ ·sun │ at │ ·ase │ ară │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·M │ - │ a │ ·sunat │ ·ase │ ară │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `M │ -a │ ·sun │ at │ ·ase │ ar │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `M │ -a │ ·sun │ at │ ·ase │ ar │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·M │ - │ a │ ·sunat │ ·a │ se │ ară │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `M │ - │ a │ ·sun │ at │ ·ase │ ară │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `M │ -a │ ·sun │ at │ ·a │ se │ ar │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `M │ -a │ ·sun │ at │ ·a │ se │ ar │ ă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·M │ - │ a │ ·suna │ t │ ·a │ se │ ară │ .` |

## Te-a căutat cineva.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦te-a⟧ │ ·căutat │ ·cineva │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦te-a⟧ │ ·căutat │ ·cineva │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Te │ - │ a │ ·căutat │ ·cineva │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Te │ - │ a │ ·căutat │ ·cineva │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Te │ - │ a │ ·căutat │ ·cineva │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Te │ - │ a │ ·căutat │ ·cineva │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Te │ -a │ ·că │ utat │ ·cine │ va │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Te │ - │ a │ ·căuta │ t │ ·cineva │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Te │ -a │ ·că │ ut │ at │ ·cine │ va │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Te │ -a │ ·că │ ut │ at │ ·cine │ va │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Te │ - │ a │ ·că │ uta │ t │ ·cineva │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Te │ - │ a │ ·că │ utat │ ·cine │ va │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Te │ -a │ ·c │ ă │ ut │ at │ ·cine │ va │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `Te │ -a │ ·c │ ă │ ut │ at │ ·cine │ va │ .` |

## L-au prins pe hoț.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoț │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoț │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoţ │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoţ │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoț │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoţ │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoţ │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoţ │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoţ │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `L │ -au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `L │ -au │ ·prins │ ·pe │ ·ho │ ţ │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `L │ -au │ ·prin │ s │ ·pe │ ·hoţ │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `L │ -au │ ·prins │ ·pe │ ·ho │ ţ │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `⟦^⟧ │ ⟦l-au⟧ │ ·prins │ ·pe │ ·ho │ ț │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·L │ - │ au │ ·prins │ ·pe │ ·hoţ │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `L │ -au │ ·prin │ s │ ·pe │ ·hoţ │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `L │ -au │ ·prins │ ·pe │ ·ho │ ţ │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·L │ - │ au │ ·prins │ ·pe │ ·hoţ │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `L │ -au │ ·prin │ s │ ·pe │ ·hoţ │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `L │ -au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `⟦^⟧ │ ⟦l-au⟧ │ ·prins │ ·pe │ ·ho │ ț │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `L │ -au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·L │ - │ au │ ·prins │ ·pe │ ·ho │ ţ │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `L │ -au │ ·pr │ ins │ ·pe │ ·ho │ ț │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `L │ -au │ ·pr │ ins │ ·pe │ ·ho │ ț │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `L │ -au │ ·pr │ ins │ ·pe │ ·ho │ ț │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·L │ - │ au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·L │ - │ au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `L │ - │ au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·L │ - │ au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `L │ - │ au │ ·pr │ ins │ ·pe │ ·ho │ ț │ .` |

## I-au scris o scrisoare.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `I │ -au │ ·scris │ ·o·scrisoare │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `I │ -au │ ·scris │ ·o·scrisoare │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦i-au⟧ │ ·scris │ ·o·scrisoare │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦i-au⟧ │ ·scris │ ·o │ ·scrisoare │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·I │ - │ au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `I │ -au │ ·scris │ · │ o │ ·scrisoare │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·I │ - │ au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `I │ -au │ ·scris │ · │ o │ ·scrisoare │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·I │ - │ au │ ·scris │ ·o │ ·scrisoare │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `I │ -au │ ·scris │ · │ o │ ·scrisoare │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `I │ -au │ ·scris │ ·o │ ·scris │ oare │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·I │ - │ au │ ·scris │ ·o │ ·scrisoare │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·I │ - │ au │ ·scris │ ·o │ ·scrisoare │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·I │ - │ au │ ·scris │ ·o │ ·scrisoare │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `I │ - │ au │ ·scris │ ·o │ ·sc │ riso │ are │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `I │ -au │ ·sc │ ris │ ·o │ ·sc │ ris │ o │ are │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `I │ -au │ ·sc │ ris │ ·o │ ·sc │ ris │ o │ are │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `I │ -au │ ·sc │ ris │ ·o │ ·sc │ ris │ o │ are │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `I │ - │ au │ ·sc │ ris │ ·o │ ·sc │ ris │ o │ are │ .` |

## Ne-a invitat la masă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Ne │ -a │ ·invitat │ ·la·masă │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦ne-a⟧ │ ·invitat │ ·la │ ·masă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `⟦^⟧ │ ⟦ne-a⟧ │ ·invitat │ ·la │ ·masă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Ne │ - │ a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·mas │ ă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Ne │ - │ a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·mas │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Ne │ - │ a │ ·invitat │ ·la │ ·masă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·mas │ ă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Ne │ - │ a │ ·invitat │ ·la │ ·masă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Ne │ - │ a │ ·invitat │ ·la │ ·masă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Ne │ -a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `Ne │ -a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Ne │ -a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Ne │ -a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Ne │ -a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·Ne │ - │ a │ ·invita │ t │ ·la │ ·mas │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Ne │ - │ a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |

## V-a plăcut filmul?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦v-a⟧ │ ·plăcut │ ·filmul │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦v-a⟧ │ ·plăcut │ ·filmul │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·V │ - │ a │ ·plăcut │ ·filmul │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·V │ - │ a │ ·plăcut │ ·filmul │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·V │ - │ a │ ·plăcut │ ·filmul │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·V │ - │ a │ ·plăcut │ ·filmul │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·V │ - │ a │ ·plăcut │ ·filmul │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·V │ - │ a │ ·plăcut │ ·filmul │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `V │ -a │ ·pl │ ă │ cut │ ·film │ ul │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `V │ -a │ ·pl │ ă │ cut │ ·film │ ul │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `V │ -a │ ·pl │ ă │ cut │ ·film │ ul │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `V │ -a │ ·pl │ ă │ cut │ ·film │ ul │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `V │ -a │ ·pl │ ă │ cut │ ·film │ ul │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `V │ - │ a │ ·plă │ cut │ ·film │ ul │ ?` |

## Le-am spus adevărul.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Le │ -am·spus │ ·adevărul │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Le │ -am·spus │ ·adevărul │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦le-am⟧ │ ·spus │ ·adevărul │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦le-am⟧ │ ·spus │ ·adevărul │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Le │ - │ am │ ·spus │ ·adevărul │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Le │ - │ am │ ·spus │ ·adevărul │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Le │ - │ am │ ·spus │ ·adevărul │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Le │ - │ am │ ·spus │ ·adevărul │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Le │ - │ am │ ·spus │ ·adevărul │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `Le │ - │ am │ ·spus │ ·adev │ ărul │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Le │ - │ am │ ·spus │ · │ adevăr │ ul │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `Le │ -am │ ·sp │ us │ ·a │ dev │ ăr │ ul │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `Le │ -am │ ·sp │ us │ ·a │ dev │ ăr │ ul │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `Le │ -am │ ·sp │ us │ ·a │ dev │ ăr │ ul │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `Le │ -am │ ·sp │ us │ ·ad │ ev │ ă │ rul │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `Le │ - │ am │ ·sp │ us │ ·ad │ ev │ ă │ rul │ .` |

## Ți-am adus ceva.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Ţi │ -am │ ·adus │ ·ceva.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Ți │ -am │ ·adus │ ·ceva.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦ți-am⟧ │ ·adus │ ·ceva.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Ți │ -am │ ·adus │ ·ceva │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦ți-am⟧ │ ·adus │ ·ceva │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Ți │ -am │ ·adus │ ·ceva │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Ți │ -am │ ·adus │ ·ceva │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Ți │ -am │ ·adus │ ·ceva │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Ţi │ - │ am │ ·adus │ ·ceva │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Ţi │ - │ am │ ·adus │ ·ceva │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Ţi │ - │ am │ ·adus │ ·ceva │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Ț │ i │ -am │ ·ad │ us │ ·ce │ va │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `· │ Ț │ i │ - │ am │ ·adus │ ·ceva │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Ț │ i │ - │ am │ ·ad │ us │ ·ceva │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `· │ Ț │ i │ - │ am │ ·adus │ ·ceva │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·ad │ us │ ·ce │ va │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·ad │ us │ ·ce │ va │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·ad │ us │ ·c │ eva │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `‹C8› │ ‹9A› │ i- │ am │ ·ad │ us │ ·c │ eva │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 9 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ am │ ·adus │ ·ceva │ .` |

## Mi-ai promis.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦mi-ai⟧ │ ·promis │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦mi-ai⟧ │ ·promis │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·Mi │ - │ ai │ ·promis │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·Mi │ - │ ai │ ·promis │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·Mi │ - │ ai │ ·promis │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `Mi │ - │ ai │ ·promis │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·Mi │ - │ ai │ ·promis │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·Mi │ - │ ai │ ·promis │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `Mi │ - │ ai │ ·promis │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·Mi │ - │ ai │ ·promis │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `Mi │ - │ ai │ ·prom │ is │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `Mi │ - │ ai │ ·prom │ is │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `Mi │ - │ ai │ ·prom │ is │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `Mi │ - │ ai │ ·prom │ is │ .` |

## S-au întâlnit la gară.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `S-au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `S-au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧⟦s-au⟧ │ ·întâlnit │ ·la │ ·gară │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gar │ ă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·g │ ară │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `⟦^⟧ │ ⟦s-au⟧ │ ·întâlnit │ ·la │ ·g │ ară │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·S │ - │ au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gar │ ă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·S │ - │ au │ ·întâlnit │ ·la │ ·gară │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gar │ ă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·S │ - │ au │ ·întâlnit │ ·la │ ·gar │ ă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·S │ - │ au │ ·întâlnit │ ·la │ ·gar │ ă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·S │ - │ au │ ·întâlnit │ ·la │ · │ gar │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·S │ - │ au │ ·întâlni │ t │ ·la │ ·gar │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `S │ -au │ ·înt │ â │ ln │ it │ ·la │ ·gar │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 10 | ✓ | `S │ -au │ ·înt │ â │ ln │ it │ ·la │ ·gar │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 10 | ✓ | `S │ -au │ ·înt │ â │ ln │ it │ ·la │ ·gar │ ă │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 10 | ✓ | `S │ - │ au │ ·întâ │ ln │ it │ ·la │ ·gar │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 11 | ✓ | `S │ -au │ ·î │ nt │ â │ ln │ it │ ·la │ ·gar │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `S │ - │ au │ ·î │ nt │ â │ ln │ it │ ·la │ ·gar │ ă │ .` |

## Și-a cumpărat o mașină.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `Şi │ -a │ ·cumpărat │ ·o·maşină │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `Și │ -a │ ·cumpărat │ ·o │ ·mașină │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `⟦^⟧ │ ⟦și-a⟧ │ ·cumpărat │ ·o │ ·mașină │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Și │ -a │ ·cumpărat │ ·o │ ·mașină │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Și │ -a │ ·cumpărat │ ·o │ ·mașină │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Și │ -a │ ·cumpărat │ ·o │ ·mașină │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Și │ -a │ ·cumpărat │ ·o │ ·mașină │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `⟦^⟧ │ ⟦și-a⟧ │ ·cumpărat │ ·o │ ·mașină │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Şi │ - │ a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Şi │ -a │ ·cumpărat │ · │ o │ ·maşină │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Şi │ - │ a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Şi │ -a │ ·cumpărat │ · │ o │ ·maşină │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Şi │ - │ a │ ·cumpărat │ ·o │ ·maşină │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Şi │ -a │ ·cumpărat │ · │ o │ ·maşină │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·Și │ - │ a │ ·cumpărat │ ·o │ ·mașină │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Și │ - │ a │ ·cumpăra │ t │ ·o │ ·mașină │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Și │ - │ a │ ·cump │ ărat │ ·o │ ·maș │ ină │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 11 | ✓ | `· │ ‹C8› │ ‹98› │ i │ - │ a │ ·cumpărat │ ·o │ ·maș │ ină │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 12 | ✓ | `‹C8› │ ‹98› │ i │ -a │ ·c │ ump │ ărat │ ·o │ ·ma │ ș │ ină │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 13 | ✓ | `Ș │ i │ -a │ ·c │ ump │ ă │ rat │ ·o │ ·ma │ ș │ in │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 14 | ✓ | `‹C8› │ ‹98› │ i │ -a │ ·c │ ump │ ă │ rat │ ·o │ ·ma │ ș │ in │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 14 | ✓ | `‹C8› │ ‹98› │ i │ -a │ ·c │ ump │ ă │ rat │ ·o │ ·ma │ ș │ in │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 14 | ✓ | `‹C8› │ ‹98› │ i │ -a │ ·c │ ump │ ă │ rat │ ·o │ ·ma │ ș │ in │ ă │ .` |

## Și-au luat rămas-bun.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `Și │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Și │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Și │ -au │ ·luat │ ·rămas │ -bun │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `⟦^⟧ │ ⟦și-au⟧ │ ·luat │ ·rămas │ -bun │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `Și │ -au │ ·luat │ ·rămas │ -b │ un │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -b │ un │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ - │ bun │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ - │ bun │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `⟦^⟧ │ ⟦și-au⟧ │ ·luat │ ·rămas │ - │ bun │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `Și │ -au │ ·luat │ ·rămas │ -b │ un │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -b │ un │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Şi │ - │ au │ ·luat │ ·rămas │ - │ bun │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Şi │ - │ au │ ·luat │ ·rămas │ - │ bun │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Şi │ - │ au │ ·luat │ ·rămas │ - │ bun │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·Și │ - │ au │ ·luat │ ·rămas │ - │ bun │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Și │ - │ au │ ·luat │ ·rămas │ - │ bun │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 9 | ✓ | `Și │ - │ au │ ·luat │ ·ră │ mas │ - │ bun │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `‹C8› │ ‹98› │ i │ -au │ ·lu │ at │ ·ră │ mas │ -b │ un │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `Ș │ i │ -au │ ·lu │ at │ ·r │ ă │ mas │ -b │ un │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 11 | ✓ | `· │ ‹C8› │ ‹98› │ i │ - │ au │ ·luat │ ·rămas │ - │ bun │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 12 | ✓ | `‹C8› │ ‹98› │ i │ -au │ ·lu │ at │ ·r │ ă │ mas │ -b │ un │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 12 | ✓ | `‹C8› │ ‹98› │ i │ -au │ ·lu │ at │ ·r │ ă │ mas │ -b │ un │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `‹C8› │ ‹98› │ i- │ au │ ·lu │ at │ ·r │ ă │ mas │ - │ bun │ .` |

## V-ați gândit bine?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `V │ -ați │ ·gândit │ ·bine │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦v-ați⟧ │ ·gândit │ ·bine │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `V │ -ați │ ·gândit │ ·bine │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `V │ -ați │ ·gândit │ ·bine │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `V │ -ați │ ·gândit │ ·bine │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `V │ -ați │ ·gândit │ ·bine │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `⟦^⟧ │ ⟦v-ați⟧ │ ·gândit │ ·bine │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·V │ - │ aţi │ ·gândit │ ·bine │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·V │ - │ aţi │ ·gândit │ ·bine │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·V │ - │ aţi │ ·gândit │ ·bine │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·V │ - │ ați │ ·gândit │ ·bine │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·V │ - │ ați │ ·gândit │ ·bine │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·V │ - │ ați │ ·gând │ it │ ·bine │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `V │ - │ a │ ți │ ·gând │ it │ ·bine │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 9 | ✓ | `V │ -a │ ți │ ·g │ ând │ it │ ·b │ ine │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 9 | ✓ | `V │ -a │ ți │ ·g │ ând │ it │ ·b │ ine │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 9 | ✓ | `V │ -a │ ți │ ·g │ ând │ it │ ·b │ ine │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `V │ -a │ ți │ ·g │ â │ nd │ it │ ·b │ ine │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 10 | ✓ | `V │ -a │ ți │ ·g │ â │ nd │ it │ ·b │ ine │ ?` |

## Ne-ați ajutat mult.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `Ne │ -ați │ ·ajutat │ ·mult.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦ne-ați⟧ │ ·ajutat │ ·mult.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `Ne │ -ați │ ·ajutat │ ·mult │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `⟦^⟧ │ ⟦ne-ați⟧ │ ·ajutat │ ·mult │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `Ne │ -ați │ ·ajutat │ ·mult │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `Ne │ -ați │ ·ajutat │ ·mult │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `Ne │ -ați │ ·ajutat │ ·mult │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·Ne │ - │ aţi │ ·ajutat │ ·mult │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·Ne │ - │ aţi │ ·ajutat │ ·mult │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·Ne │ - │ aţi │ ·ajutat │ ·mult │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·Ne │ - │ ați │ ·ajutat │ ·mult │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·Ne │ - │ ați │ ·ajutat │ ·mult │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·Ne │ - │ ați │ ·ajutat │ ·mult │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `Ne │ -a │ ți │ ·aj │ utat │ ·mult │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Ne │ -a │ ți │ ·aj │ ut │ at │ ·mult │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Ne │ -a │ ți │ ·aj │ ut │ at │ ·mult │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Ne │ -a │ ți │ ·aj │ ut │ at │ ·mult │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Ne │ -a │ ți │ ·aj │ ut │ at │ ·mult │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `Ne │ - │ a │ ți │ ·aj │ utat │ ·mult │ .` |

## L-ați văzut?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `L │ -ați │ ·văzut │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦l-ați⟧ │ ·văzut │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `L │ -ați │ ·văzut │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `L │ -ați │ ·văzut │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `L │ -ați │ ·văzut │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `L │ -ați │ ·văzut │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦l-ați⟧ │ ·văzut │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·L │ - │ aţi │ ·văzut │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·L │ - │ aţi │ ·văzut │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·L │ - │ aţi │ ·văzut │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·L │ - │ ați │ ·văzut │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·L │ - │ ați │ ·văzut │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·L │ - │ ați │ ·văzut │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `L │ -a │ ți │ ·v │ ă │ zut │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `L │ - │ a │ ți │ ·vă │ zut │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `L │ -a │ ți │ ·v │ ă │ z │ ut │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `L │ -a │ ți │ ·v │ ă │ z │ ut │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `L │ -a │ ți │ ·v │ ă │ z │ ut │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `L │ -a │ ți │ ·v │ ă │ z │ ut │ ?` |

## M-ați înțeles?

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `M │ -ați │ ·înțeles │ ?` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `⟦^⟧ │ ⟦m-ați⟧ │ ·înțeles │ ?` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `M │ -ați │ ·înțeles │ ?` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `M │ -ați │ ·înțeles │ ?` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `M │ -ați │ ·înțeles │ ?` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `M │ -ați │ ·înțeles │ ?` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `⟦^⟧ │ ⟦m-ați⟧ │ ·înțeles │ ?` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·M │ - │ aţi │ ·înţeles │ ?` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·M │ - │ aţi │ ·înţeles │ ?` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·M │ - │ aţi │ ·înţeles │ ?` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·M │ - │ ați │ ·înțeles │ ?` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·M │ - │ ați │ ·înțeles │ ?` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·M │ - │ ați │ ·înțeles │ ?` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `M │ -a │ ți │ ·în │ ț │ eles │ ?` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `M │ -a │ ți │ ·în │ ț │ eles │ ?` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `M │ -a │ ți │ ·în │ ț │ eles │ ?` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `M │ -a │ ți │ ·în │ ț │ e │ les │ ?` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `M │ -a │ ți │ ·în │ ț │ e │ les │ ?` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `M │ - │ a │ ți │ ·în │ ț │ eles │ ?` |
