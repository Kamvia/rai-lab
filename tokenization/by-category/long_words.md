# Long and derived words

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## constituționalitate

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 1 | ✓ | `constituţionalitate` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 1 | ✓ | `constituţionalitate` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 1 | ✓ | `constituţionalitate` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·constituţional │ itate` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `constitu │ ționalitate` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·constituţional │ itate` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `constitu │ ționalitate` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `constitu │ ţionalitate` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `constitu │ ţionalitate` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·constituţional │ itate` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `constitu │ ţionalitate` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `constitu │ ţionalitate` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `con │ stitu │ ționalitate` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `cons │ titu │ ţionalitate` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `con │ stitu │ ţionalitate` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `con │ stitu │ ționalitate` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `con │ stitu │ ționalitate` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `cons │ titu │ ţionalitate` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `cons │ titu │ ţionalitate` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `con │ stitu │ ţionalitate` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `con │ stitu │ ționalitate` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `con │ stitu │ ționalitate` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·constitu │ țional │ itate` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `constitu │ țional │ itate` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·constitu │ țional │ itate` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `const │ itu │ țional │ itate` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `constitu │ ț │ ional │ itate` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `constitu │ ț │ ional │ itate` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·constitu │ ți │ onal │ itate` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `const │ itu │ ț │ ional │ itate` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `const │ itu │ ț │ ional │ itate` |

## neconstituționalitatea

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `ne │ constituţionalitate │ a` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `ne │ constitu │ ționalitatea` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `· │ neconstituţional │ itatea` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `ne │ constituţionalitate │ a` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `ne │ constitu │ ționalitatea` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `ne │ constitu │ ţionalitatea` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `· │ neconstituţional │ itatea` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 3 | ✓ | `ne │ constituţionalitate │ a` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·neconstitu │ țional │ itatea` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `ne │ con │ stitu │ ționalitatea` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `ne │ constitu │ ţion │ alitatea` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `ne │ constitu │ ţional │ itatea` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `ne │ constitu │ țional │ itatea` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `ne │ con │ stitu │ țion │ alitatea` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `ne │ cons │ titu │ ţional │ itatea` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `ne │ con │ stitu │ ţion │ alitatea` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `ne │ con │ stitu │ țion │ alitatea` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `ne │ cons │ titu │ ţional │ itatea` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `nec │ ons │ titu │ ţional │ itatea` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `ne │ con │ stitu │ ţion │ alitatea` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `ne │ con │ stitu │ țion │ alitatea` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `ne │ con │ stitu │ țion │ alitatea` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `nec │ ons │ titu │ ţional │ itatea` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `ne │ const │ itu │ țional │ itatea` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `ne │ constitu │ ț │ ional │ itatea` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·ne │ cons │ ti │ tu │ ţional │ itatea` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `ne │ constitu │ ț │ ional │ itate │ a` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·ne │ con │ stitu │ ți │ onal │ itatea` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·ne │ con │ sti │ tu │ țional │ itatea` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `ne │ const │ itu │ ț │ ional │ itate │ a` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `ne │ const │ itu │ ț │ ional │ itate │ a` |

## responsabilitatea

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 1 | ✓ | `responsabilitatea` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 2 | ✓ | `responsabil │ itatea` |
| [roen-64k](../tokenizers/roen-64k.md) | 2 | ✓ | `respons │ abilitatea` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `responsabil │ itatea` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `responsa │ bilitatea` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `responsa │ bilitatea` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 2 | ✓ | `responsa │ bilitatea` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `responsabil │ itatea` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `respons │ abilitatea` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 2 | ✓ | `respons │ abilitatea` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `responsabilitate │ a` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `responsa │ bilitatea` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `responsa │ bilitatea` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `responsa │ bilitatea` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `responsabil │ itatea` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `respons │ abilitatea` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `respons │ abilitatea` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `responsabilitate │ a` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `respons │ abilitatea` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·responsabil │ itatea` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `· │ responsabilitate │ a` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `· │ responsabilitate │ a` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 3 | ✓ | `· │ responsabilitate │ a` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 3 | ✓ | `respons │ abilit │ atea` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `· │ responsabilitate │ a` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `respons │ abilit │ atea` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `· │ responsabilitate │ a` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `respons │ abilit │ ate │ a` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `res │ pons │ abil │ itatea` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `respons │ abilit │ ate │ a` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `respons │ ab │ ilitate │ a` |

## internaționalizare

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·internaţional │ izare` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·internaţional │ izare` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `inter │ naţionalizare` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·internaţional │ izare` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `inter │ naţionalizare` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·internațional │ izare` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·internațional │ izare` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `intern │ ațion │ alizare` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `intern │ aţion │ alizare` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `inter │ naţional │ izare` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `interna │ ționali │ zare` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `intern │ ațion │ alizare` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `intern │ aţion │ alizare` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `intern │ aţion │ alizare` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `interna │ ţion │ alizare` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `interna │ țion │ alizare` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `interna │ țion │ alizare` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `intern │ ațion │ alizare` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `intern │ aţion │ alizare` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `intern │ aţion │ alizare` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `interna │ ţion │ alizare` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `intern │ aţion │ alizare` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·interna │ țion │ alizare` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `interna │ țional │ izare` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `in │ terna │ ţion │ alizare` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `in │ terna │ țion │ alizare` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `inter │ na │ țional │ iz │ are` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `int │ erna │ ț │ ional │ iz │ are` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `int │ erna │ ț │ ional │ iz │ are` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `intern │ a │ ț │ ional │ iz │ are` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `intern │ a │ ț │ ional │ iz │ are` |

## antiinflaționist

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·anti │ inflaţionist` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·anti │ inflaţionist` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `anti │ infla │ ționist` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `anti │ inf │ la │ ţionist` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `anti │ inf │ la │ ționist` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `anti │ inf │ la │ ţionist` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `anti │ inf │ la │ ționist` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `anti │ inf │ la │ ţionist` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `anti │ infl │ aţion │ ist` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `anti │ in │ flaţi │ onist` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 4 | ✓ | `anti │ inf │ la │ ţionist` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `anti │ inf │ la │ ţionist` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·anti │ infla │ țion │ ist` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `anti │ infla │ țion │ ist` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 4 | ✓ | `·anti │ in │ flați │ onist` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `anti │ inf │ la │ țion │ ist` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·anti │ in │ fla │ ţ │ ionist` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `anti │ inf │ la │ ţion │ ist` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `anti │ inf │ la │ țion │ ist` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `anti │ in │ fl │ aţion │ ist` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `anti │ inf │ la │ ţion │ ist` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `anti │ inf │ la │ țion │ ist` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `anti │ inf │ la │ țion │ ist` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `anti │ infl │ a │ țion │ ist` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `anti │ in │ f │ l │ aţi │ onist` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `anti │ in │ f │ la │ ţi │ onist` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `anti │ infl │ a │ ț │ ion │ ist` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `anti │ infl │ a │ ț │ ion │ ist` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·anti │ in │ fla │ ți │ on │ ist` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `anti │ in │ fl │ a │ ț │ ion │ ist` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `anti │ in │ fl │ a │ ț │ ion │ ist` |

## binecuvântare

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 1 | ✓ | `·binecuvântare` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 1 | ✓ | `·binecuvântare` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 1 | ✓ | `·binecuvântare` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 1 | ✓ | `binecuvântare` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `binecuv │ ântare` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 2 | ✓ | `·binecuvânt │ are` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·binecuvânt │ are` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 2 | ✓ | `·binecuvânt │ are` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `bine │ cuvânt │ are` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `bine │ cuv │ ântare` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `bine │ cuvânt │ are` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `bine │ cuvân │ tare` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `bine │ cuvânt │ are` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `bine │ cuv │ ântare` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `bin │ ecuv │ ântare` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `bine │ cuvânt │ are` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `bine │ cuvân │ tare` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `bine │ cuvân │ tare` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `bine │ cuvân │ tare` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `bine │ cuvânt │ are` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `bin │ ecuv │ ântare` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `bine │ cuvân │ tare` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `bine │ cuv │ ântare` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `bine │ cu │ vân │ tare` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `bine │ cu │ vân │ tare` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `bin │ ecu │ vânt │ are` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `bine │ c │ uv │ ânt │ are` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `bine │ c │ uv │ ânt │ are` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `bine │ c │ uv │ â │ nt │ are` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `bine │ c │ uv │ â │ nt │ are` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 6 | ✓ | `bine │ c │ uv │ â │ nt │ are` |

## nemaipomenit

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 1 | ✓ | `·nemaipomenit` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 1 | ✓ | `·nemaipomenit` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 1 | ✓ | `·nemaipomenit` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `n │ emaipomenit` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 4 | ✓ | `ne │ mai │ po │ menit` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `ne │ mai │ pomeni │ t` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `ne │ mai │ po │ menit` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 4 | ✓ | `·nema │ i │ pomen │ it` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 4 | ✓ | `·nem │ aip │ omen │ it` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·nem │ ai │ pom │ en │ it` |

## dezinformare

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 1 | ✓ | `·dezinformare` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 1 | ✓ | `·dezinformare` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 1 | ✓ | `·dezinformare` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `dez │ informare` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `dez │ inform │ are` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 3 | ✓ | `dez │ in │ formare` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 3 | ✓ | `dez │ in │ formare` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 3 | ✓ | `dez │ in │ formare` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `dez │ in │ formare` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `dez │ inform │ are` |
| [roen-96k](../tokenizers/roen-96k.md) | 3 | ✓ | `de │ zin │ formare` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 3 | ✓ | `dez │ in │ formare` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 3 | ✓ | `dez │ in │ formare` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 3 | ✓ | `dez │ in │ formare` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 3 | ✓ | `dez │ in │ formare` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `dez │ inform │ are` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `de │ zin │ formare` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `de │ zin │ formare` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `dez │ in │ formare` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 3 | ✓ | `de │ zin │ formare` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 3 | ✓ | `dez │ inform │ are` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 3 | ✓ | `dez │ inform │ are` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·dez │ informa │ re` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·dez │ inform │ are` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·dez │ informa │ re` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `de │ zin │ form │ are` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `de │ zin │ form │ are` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 4 | ✓ | `de │ zin │ form │ are` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `de │ zin │ form │ are` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `de │ zin │ form │ are` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 4 | ✓ | `de │ zin │ forma │ re` |

## autodeterminare

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 1 | ✓ | `·autodeterminare` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `auto │ determinare` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `auto │ determinare` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `auto │ determinare` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 2 | ✓ | `·autodetermin │ are` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 3 | ✓ | `·auto │ determina │ re` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `auto │ deter │ minare` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 3 | ✓ | `·auto │ determina │ re` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `aut │ ode │ terminare` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `aut │ ode │ terminare` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·auto │ determina │ re` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `auto │ determin │ are` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·auto │ determin │ are` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-64k](../tokenizers/roen-64k.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-128k](../tokenizers/roen-128k.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `aut │ ode │ termin │ are` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 4 | ✓ | `aut │ od │ etermin │ are` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 4 | ✓ | `aut │ od │ etermin │ are` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `aut │ od │ eterm │ in │ are` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `aut │ od │ eterm │ in │ are` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `aut │ od │ eterm │ in │ are` |

## electroalimentare

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 2 | ✓ | `·electro │ alimentare` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 2 | ✓ | `electro │ alimentare` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-96k](../tokenizers/roen-96k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 2 | ✓ | `·electro │ alimentare` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 2 | ✓ | `electro │ alimentare` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-128k](../tokenizers/roen-128k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 2 | ✓ | `·electro │ alimentare` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 2 | ✓ | `electro │ alimentare` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 2 | ✓ | `electro │ alimentare` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 3 | ✓ | `elect │ ro │ alimentare` |
| [roen-64k](../tokenizers/roen-64k.md) | 3 | ✓ | `elect │ ro │ alimentare` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 3 | ✓ | `electro │ ali │ mentare` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 3 | ✓ | `elect │ ro │ alimentare` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 3 | ✓ | `·electro │ aliment │ are` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 3 | ✓ | `·electro │ aliment │ are` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 3 | ✓ | `electro │ alimenta │ re` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 3 | ✓ | `·electro │ aliment │ are` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `electro │ al │ iment │ are` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `electro │ al │ iment │ are` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `elect │ ro │ al │ iment │ are` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `elect │ ro │ al │ iment │ are` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `elect │ ro │ al │ iment │ are` |
