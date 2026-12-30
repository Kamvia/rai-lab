# Romanian-English mix (tech)

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Am făcut deploy pe staging.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 7 | ✓ | `·Am │ ·făcut │ ·deploy │ ·pe │ ·stag │ ing │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 7 | ✓ | `·Am │ ·făcut │ ·deploy │ ·pe │ ·stag │ ing │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·stag │ ing │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·Am │ ·făcut │ ·deploy │ ·pe │ ·stag │ ing │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·stag │ ing │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `Am │ ·făcut │ ·dep │ loy │ ·pe │ ·sta │ ging │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `Am │ ·f │ ă │ cut │ ·deploy │ ·pe │ ·staging │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `Am │ ·f │ ă │ cut │ ·deploy │ ·pe │ ·staging │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `Am │ ·f │ ă │ cut │ ·deploy │ ·pe │ ·staging │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `Am │ ·f │ ă │ cut │ ·deploy │ ·pe │ ·staging │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 8 | ✓ | `·Am │ ·făcut │ ·de │ ploy │ ·pe │ ·sta │ ging │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 9 | ✓ | `·Am │ ·făcut │ ·de │ plo │ y │ ·pe │ ·sta │ ging │ .` |

## fine-tuning-ul modelului

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `fine │ -tun │ ing │ -ul │ ·modelului` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `fine │ -tuning │ -ul │ ·model │ ului` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `fine │ -t │ uning │ -ul │ ·model │ ului` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `fine │ -t │ uning │ -ul │ ·model │ ului` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `fine │ -t │ uning │ -ul │ ·model │ ului` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 7 | ✓ | `f │ ine │ -t │ un │ ing │ -ul │ ·modelului` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 7 | ✓ | `f │ ine │ -t │ un │ ing │ -ul │ ·modelului` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 7 | ✓ | `f │ ine │ -t │ un │ ing │ -ul │ ·modelului` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `fine │ - │ tuning │ - │ ul │ ·model │ ului` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `fine │ - │ tuning │ - │ ul │ ·model │ ului` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 7 | ✓ | `·fine │ - │ tuning │ - │ ul │ ·model │ ului` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·fine │ - │ t │ un │ ing │ - │ ul │ ·modelului` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 8 | ✓ | `fine │ - │ t │ un │ ing │ -ul │ ·model │ ului` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·fine │ - │ t │ un │ ing │ - │ ul │ ·modelului` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 8 | ✓ | `fine │ - │ t │ un │ ing │ -ul │ ·model │ ului` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·fine │ - │ t │ un │ ing │ - │ ul │ ·modelului` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 8 | ✓ | `fine │ - │ t │ un │ ing │ -ul │ ·model │ ului` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 8 | ✓ | `·fine │ - │ tu │ ning │ - │ ul │ ·model │ ului` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·fine │ - │ tun │ ing │ - │ ul │ ·model │ ului` |

## un meeting cu stakeholderii

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ ii` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ ii` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ ii` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-64k](../tokenizers/roen-64k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·un │ ·meeting │ ·cu │ · │ stakeholder │ ii` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ i │ i` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-96k](../tokenizers/roen-96k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 6 | ✓ | `·un │ ·meeting │ ·cu │ · │ stakeholder │ ii` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ i │ i` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-128k](../tokenizers/roen-128k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 6 | ✓ | `·un │ ·meeting │ ·cu │ · │ stakeholder │ ii` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ i │ i` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·un │ ·meeting │ ·cu │ ·s │ takeholder │ ii` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `un │ ·meeting │ ·cu │ ·sta │ ke │ hol │ derii` |

## click pe butonul de login

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `click │ ·pe·butonul │ ·de │ ·login` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `click │ ·pe·butonul │ ·de │ ·login` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `click │ ·pe·butonul │ ·de │ ·login` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·click │ ·pe │ ·butonul │ ·de │ ·login` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 6 | ✓ | `·click │ ·pe │ ·butonul │ ·de │ ·log │ in` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 6 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·log │ in` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·click │ ·pe │ ·buton │ ul │ ·de │ ·login` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·click │ ·pe │ ·but │ onul │ ·de │ ·login` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |

## upload-ul fișierului

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 3 | ✓ | `upload │ -ul │ ·fișierului` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 3 | ✓ | `upload │ -ul │ ·fișierului` |
| [roen-128k](../tokenizers/roen-128k.md) | 3 | ✓ | `upload │ -ul │ ·fişierului` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 3 | ✓ | `upload │ -ul │ ·fişierului` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 3 | ✓ | `upload │ -ul │ ·fişierului` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `upload │ -ul │ ·fiși │ erului` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 4 | ✓ | `·upload │ - │ ul │ ·fişierului` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 4 | ✓ | `up │ load │ -ul │ ·fişierului` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 4 | ✓ | `up │ load │ -ul │ ·fișierului` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 4 | ✓ | `uploa │ d │ -ul │ ·fișierului` |
| [roen-96k](../tokenizers/roen-96k.md) | 4 | ✓ | `up │ load │ -ul │ ·fişierului` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `upload │ -ul │ ·fişi │ erului` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 4 | ✓ | `·upload │ - │ ul │ ·fişierului` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 4 | ✓ | `upload │ -ul │ ·fişier │ ului` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 4 | ✓ | `up │ load │ -ul │ ·fişierului` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `up │ load │ -ul │ ·fișierului` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `up │ load │ -ul │ ·fișierului` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 4 | ✓ | `·upload │ - │ ul │ ·fişierului` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 4 | ✓ | `upload │ -ul │ ·fişier │ ului` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `up │ load │ -ul │ ·fişierului` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `up │ load │ -ul │ ·fişi │ erului` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `up │ load │ -ul │ ·fişier │ ului` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `upload │ -ul │ ·fi │ ș │ ier │ ului` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `upload │ -ul │ ·fi │ ș │ ier │ ului` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `upload │ -ul │ ·fi │ ș │ ier │ ului` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `upload │ -ul │ ·fi │ ș │ ier │ ului` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·upload │ - │ ul │ ·fi │ și │ erului` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `upload │ - │ ul │ ·fi │ ș │ ier │ ului` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·upload │ - │ ul │ ·fi │ și │ er │ ului` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 7 | ✓ | `·upload │ - │ ul │ ·fi │ ș │ ier │ ului` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 7 | ✓ | `upload │ - │ ul │ ·fi │ ș │ ier │ ului` |

## am dat push pe branch

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·branch` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·branch` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 6 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·bran │ ch` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 6 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·bran │ ch` |

## release-ul de vineri

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 4 | ✓ | `release │ -ul │ ·de │ ·vineri` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 4 | ✓ | `release │ -ul │ ·de │ ·vineri` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 4 | ✓ | `release │ -ul │ ·de │ ·vineri` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 4 | ✓ | `rele │ ase │ -ul │ ·de·vineri` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 4 | ✓ | `rele │ ase │ -ul·de │ ·vineri` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 4 | ✓ | `release │ -ul │ ·de │ ·vineri` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 4 | ✓ | `release │ -ul │ ·de │ ·vineri` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 4 | ✓ | `rele │ ase │ -ul·de │ ·vineri` |
| [roen-64k](../tokenizers/roen-64k.md) | 5 | ✓ | `rele │ ase │ -ul │ ·de │ ·vineri` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 5 | ✓ | `release │ -ul │ ·de │ ·viner │ i` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 5 | ✓ | `rele │ ase │ -ul │ ·de │ ·vineri` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 5 | ✓ | `rele │ ase │ -ul │ ·de │ ·vineri` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 5 | ✓ | `re │ lease │ -ul │ ·de │ ·vineri` |
| [roen-96k](../tokenizers/roen-96k.md) | 5 | ✓ | `rele │ ase │ -ul │ ·de │ ·vineri` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 5 | ✓ | `release │ -ul │ ·de │ ·viner │ i` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 5 | ✓ | `rele │ ase │ -ul │ ·de │ ·vineri` |
| [roen-128k](../tokenizers/roen-128k.md) | 5 | ✓ | `rele │ ase │ -ul │ ·de │ ·vineri` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 5 | ✓ | `release │ -ul │ ·de │ ·viner │ i` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 5 | ✓ | `rele │ ase │ -ul │ ·de │ ·vineri` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 6 | ✓ | `release │ -ul │ ·de │ ·v │ iner │ i` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 6 | ✓ | `release │ -ul │ ·de │ ·v │ iner │ i` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 6 | ✓ | `release │ -ul │ ·de │ ·v │ iner │ i` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 6 | ✓ | `release │ -ul │ ·de │ ·v │ iner │ i` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `release │ - │ ul │ ·de │ ·v │ ineri` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 7 | ✓ | `release │ - │ ul │ ·de │ ·v │ iner │ i` |
