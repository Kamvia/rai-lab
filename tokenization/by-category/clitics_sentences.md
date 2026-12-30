# Clitic-dense sentences

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Nu mi-a spus nimeni că s-a mutat într-un alt oraș.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 9 | ✓ | `Nu │ ·mi-a·spus │ ·nimeni │ ·că │ ·s-a·mutat │ ·într-un │ ·alt │ ·oraş │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 9 | ✓ | `Nu │ ·mi-a·spus │ ·nimeni │ ·că │ ·s-a·mutat │ ·într-un │ ·alt │ ·oraș │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 9 | ✓ | `Nu │ ⟦mi-a⟧·spus │ ·nimeni │ ·că │ ⟦s-a⟧·mutat │ ⟦într-un⟧ │ ·alt │ ·oraș │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 11 | ✓ | `Nu │ ⟦mi-a⟧ │ ·spus │ ·nimeni │ ·că │ ⟦s-a⟧ │ ·mutat │ ⟦într-un⟧ │ ·alt │ ·oraș │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraș │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraș │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraș │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraș │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 15 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ · │ s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 15 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ · │ s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 15 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ · │ s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 16 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·nim │ eni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraș │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 17 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraş │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 17 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraş │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 17 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraş │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 17 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraș │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 17 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraș │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 17 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraș │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 18 | ✓ | `Nu │ ·mi │ - │ a │ ·spus │ ·n │ imeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraș │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 20 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·n │ imen │ i │ ·că │ ·s │ -a │ ·mut │ at │ ·în │ tr │ -un │ ·alt │ ·ora │ ș │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 20 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·n │ imen │ i │ ·că │ ·s │ -a │ ·mut │ at │ ·în │ tr │ -un │ ·alt │ ·ora │ ș │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 22 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·n │ imen │ i │ ·c │ ă │ ·s │ -a │ ·mut │ at │ ·î │ nt │ r │ -un │ ·alt │ ·ora │ ș │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 23 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·n │ imen │ i │ ·c │ ă │ ·s │ -a │ ·mut │ at │ ·î │ nt │ r │ - │ un │ ·alt │ ·ora │ ș │ .` |

## Dacă l-aș fi știut, i-aș fi spus să nu se ducă.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 10 | ✓ | `Dacă │ ·l │ -aş·fi │ ·ştiut │ ,·i │ -aş·fi │ ·spus │ ·să·nu·se │ ·ducă │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 10 | ✓ | `Dacă │ ·l │ -aș·fi │ ·știut │ ,·i │ -aș·fi │ ·spus │ ·să·nu·se │ ·ducă │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 11 | ✓ | `Dacă │ ⟦l-aș⟧ │ ·fi │ ·știut │ , │ ⟦i-aș⟧ │ ·fi │ ·spus │ ·să·nu·se │ ·ducă │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 13 | ✓ | `Dacă │ ⟦l-aș⟧ │ ·fi │ ·știut │ , │ ⟦i-aș⟧ │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 15 | ✓ | `Dacă │ ·l │ -aș │ ·fi │ ·știut │ , │ ·i │ -aș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 15 | ✓ | `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 15 | ✓ | `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 15 | ✓ | `Dacă │ ·l │ -aș │ ·fi │ ·știut │ , │ ·i │ -aș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 15 | ✓ | `Dacă │ ·l │ -aș │ ·fi │ ·știut │ , │ ·i │ -aș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 15 | ✓ | `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 15 | ✓ | `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 15 | ✓ | `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 15 | ✓ | `Dacă │ ·l │ -aș │ ·fi │ ·știut │ , │ ·i │ -aș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 15 | ✓ | `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 15 | ✓ | `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 15 | ✓ | `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 17 | ✓ | `·Dacă │ ·l │ - │ aş │ ·fi │ ·ştiut │ , │ ·i │ - │ aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 18 | ✓ | `·Dacă │ ·l │ - │ aş │ ·fi │ ·ştiut │ , │ · │ i │ - │ aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 18 | ✓ | `·Dacă │ ·l │ - │ aş │ ·fi │ ·ştiut │ , │ · │ i │ - │ aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 18 | ✓ | `·Dacă │ ·l │ - │ aș │ ·fi │ ·ști │ ut │ , │ ·i │ - │ aș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 19 | ✓ | `Dac │ ă │ · │ l │ -aş │ ·fi │ ·ştiut │ , │ · │ i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·duc │ ă │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 19 | ✓ | `Dac │ ă │ · │ l │ -aş │ ·fi │ ·ştiut │ , │ · │ i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·duc │ ă │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 19 | ✓ | `Dac │ ă │ · │ l │ -aş │ ·fi │ ·ştiut │ , │ · │ i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·duc │ ă │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 19 | ✓ | `·Dacă │ ·l │ - │ aș │ ·fi │ ·știu │ t │ , │ ·i │ - │ aș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ · │ ducă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 21 | ✓ | `D │ acă │ ·l │ -a │ ș │ ·fi │ ·ști │ ut │ , │ ·i │ -a │ ș │ ·fi │ ·sp │ us │ ·să │ ·nu │ ·se │ ·duc │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 21 | ✓ | `·Dacă │ ·l │ - │ a │ ș │ ·fi │ ·știu │ t │ , │ ·i │ - │ a │ ș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·du │ că │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 21 | ✓ | `Dacă │ ·l │ - │ a │ ș │ ·fi │ ·ști │ ut │ , │ ·i │ - │ a │ ș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·du │ că │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 23 | ✓ | `D │ ac │ ă │ ·l │ -a │ ș │ ·fi │ · │ ști │ ut │ ,·i │ -a │ ș │ ·fi │ ·sp │ us │ ·s │ ă │ ·nu │ ·se │ ·duc │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 23 | ✓ | `D │ ac │ ă │ ·l │ -a │ ș │ ·fi │ · │ ș │ ti │ ut │ ,·i │ -a │ ș │ ·fi │ ·sp │ us │ ·să │ ·nu │ ·se │ ·duc │ ă │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 25 | ✓ | `D │ ac │ ă │ ·l │ -a │ ș │ ·fi │ · │ ș │ ti │ ut │ , │ ·i │ -a │ ș │ ·fi │ ·sp │ us │ ·să │ ·nu │ ·se │ ·d │ uc │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 25 | ✓ | `D │ ac │ ă │ ·l │ -a │ ș │ ·fi │ · │ ș │ ti │ ut │ , │ ·i │ -a │ ș │ ·fi │ ·sp │ us │ ·să │ ·nu │ ·se │ ·d │ uc │ ă │ .` |

## Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 11 | ✓ | `⟦^⟧ │ ⟦mi-a⟧·zis │ ⟦c-o⟧ │ ·să │ ⟦mi-l⟧ │ ·aducă │ ·mâine │ ,·dar │ ⟦n-a⟧·mai │ ·venit │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 12 | ✓ | `Mi-a │ ·zis │ ·c │ -o │ ·să │ ·mi-l │ ·aducă │ ·mâine │ ,·dar │ ·n-a·mai │ ·venit │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 12 | ✓ | `Mi-a │ ·zis │ ·c-o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ ,·dar │ ·n-a·mai │ ·venit │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 14 | ✓ | `⟦^⟧ │ ⟦mi-a⟧ │ ·zis │ ⟦c-o⟧ │ ·să │ ⟦mi-l⟧ │ ·aducă │ ·mâine │ , │ ·dar │ ⟦n-a⟧ │ ·mai │ ·venit │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 19 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâin │ e │ , │ ·dar │ · │ n │ -a │ ·mai │ ·venit │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 19 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâin │ e │ , │ ·dar │ · │ n │ -a │ ·mai │ ·venit │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 19 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâin │ e │ , │ ·dar │ · │ n │ -a │ ·mai │ ·venit │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 21 | ✓ | `·Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 21 | ✓ | `·Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 21 | ✓ | `·Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 21 | ✓ | `·Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 22 | ✓ | `Mi │ -a │ ·z │ is │ ·c │ -o │ ·să │ ·mi │ -l │ ·a │ duc │ ă │ ·mâ │ ine │ , │ ·dar │ ·n │ -a │ ·mai │ ·ven │ it │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 22 | ✓ | `Mi │ -a │ ·z │ is │ ·c │ -o │ ·să │ ·mi │ -l │ ·ad │ uc │ ă │ ·mâ │ ine │ , │ ·dar │ ·n │ -a │ ·mai │ ·ven │ it │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 22 | ✓ | `Mi │ -a │ ·z │ is │ ·c │ -o │ ·s │ ă │ ·mi │ -l │ ·ad │ uc │ ă │ ·m │ â │ ine, │ ·dar │ ·n │ -a │ ·mai │ ·ven │ it.` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 23 | ✓ | `Mi │ -a │ ·z │ is │ ·c │ -o │ ·să │ ·mi │ -l │ ·ad │ uc │ ă │ ·m │ â │ ine │ , │ ·dar │ ·n │ -a │ ·mai │ ·ven │ it │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 23 | ✓ | `Mi │ -a │ ·z │ is │ ·c │ - │ o │ ·să │ ·mi │ -l │ ·ad │ uc │ ă │ ·mâ │ ine │ , │ ·dar │ ·n │ -a │ ·mai │ ·ven │ it │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 23 | ✓ | `·Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·aduc │ ă │ ·mâ │ ine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 23 | ✓ | `·Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·a │ ducă │ ·mâin │ e │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 24 | ✓ | `Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·a │ duc │ ă │ ·mâ │ ine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |

## Dându-și seama că n-are timp, s-a grăbit să-i scrie.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 11 | ✓ | `D │ ându-şi │ ·seama │ ·că │ ·n-are │ ·timp │ ,·s-a │ ·grăbit │ ·să-i │ ·scrie │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 11 | ✓ | `D │ ându-și │ ·seama │ ·că │ ·n-are │ ·timp │ ,·s-a │ ·grăbit │ ·să-i │ ·scrie │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 11 | ✓ | `D │ ându-și │ ·seama │ ·că │ ⟦n-⟧are │ ·timp │ ,⟦s-a⟧ │ ·grăbit │ ⟦să-i⟧ │ ·scrie │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 14 | ✓ | `D │ ându │ -și │ ·seama │ ·că │ ⟦n-⟧ │ are │ ·timp │ , │ ⟦s-a⟧ │ ·grăbit │ ⟦să-i⟧ │ ·scrie │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 16 | ✓ | `D │ ându │ -și │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 16 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 16 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 16 | ✓ | `D │ ându │ -și │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 16 | ✓ | `D │ ându │ -și │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 16 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 16 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 16 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 16 | ✓ | `D │ ându │ -și │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 16 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 16 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 16 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 20 | ✓ | `·D │ ându │ - │ şi │ ·seama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·grăbit │ ·să │ - │ i │ ·scrie │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 20 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ · │ n │ - │ are │ ·timp │ , │ · │ s │ -a │ ·grăbit │ ·să │ - │ i │ ·scrie │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 20 | ✓ | `·D │ ându │ - │ şi │ ·seama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·grăbit │ ·să │ - │ i │ ·scrie │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 20 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ · │ n │ - │ are │ ·timp │ , │ · │ s │ -a │ ·grăbit │ ·să │ - │ i │ ·scrie │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 20 | ✓ | `·D │ ându │ - │ şi │ ·seama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·grăbit │ ·să │ - │ i │ ·scrie │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 20 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ · │ n │ - │ are │ ·timp │ , │ · │ s │ -a │ ·grăbit │ ·să │ - │ i │ ·scrie │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 21 | ✓ | `D │ ându │ -și │ ·se │ ama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ -a │ ·gr │ ă │ bit │ ·să │ -i │ ·sc │ rie │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 21 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·gră │ bit │ ·să │ - │ i │ ·scrie │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 21 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·gră │ bit │ ·să │ - │ i │ ·scrie │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 22 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·gr │ ă │ bit │ ·să │ - │ i │ ·scrie │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 23 | ✓ | `D │ ând │ u │ - │ și │ ·se │ ama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ -a │ ·gr │ ă │ bit │ ·să │ -i │ ·scri │ e │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 23 | ✓ | `D │ ând │ u │ - │ și │ ·se │ ama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ -a │ ·gr │ ă │ bit │ ·să │ -i │ ·scri │ e │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 23 | ✓ | `D │ ându │ - │ și │ ·sea │ ma │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·gră │ bit │ ·să │ - │ i │ ·scri │ e │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 25 | ✓ | `D │ â │ nd │ u │ - │ și │ ·se │ ama │ ·c │ ă │ ·n │ -are │ ·tim │ p │ ,·s │ -a │ ·gr │ ă │ bit │ ·s │ ă │ -i │ ·sc │ rie │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 26 | ✓ | `D │ â │ nd │ u │ - │ și │ ·se │ ama │ ·c │ ă │ ·n │ - │ are │ ·tim │ p │ ,·s │ -a │ ·gr │ ă │ bit │ ·să │ - │ i │ ·sc │ rie │ .` |

## Spune-mi ce-ai făcut și nu-ți mai face griji.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 10 | ✓ | `Spune │ -mi │ ⟦ce-ai⟧ │ ·făcut │ ·și │ ⟦nu-ți⟧ │ ·mai │ ·face │ ·griji │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 10 | ✓ | `Spune │ -mi │ ⟦ce-ai⟧ │ ·făcut │ ·și │ ⟦nu-ți⟧ │ ·mai │ ·face │ ·griji │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 11 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 11 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·și·nu │ -ți │ ·mai │ ·face │ ·griji │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·și │ ·nu │ -ți │ ·mai │ ·face │ ·griji │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·și │ ·nu │ -ți │ ·mai │ ·face │ ·griji │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·și │ ·nu │ -ți │ ·mai │ ·face │ ·griji │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·și │ ·nu │ -ți │ ·mai │ ·face │ ·griji │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 15 | ✓ | `·Spune │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·şi │ ·nu │ - │ ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 15 | ✓ | `·Spune │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·şi │ ·nu │ - │ ţi │ ·mai │ ·face │ ·griji │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 15 | ✓ | `·Spune │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·şi │ ·nu │ - │ ţi │ ·mai │ ·face │ ·griji │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 16 | ✓ | `Sp │ une │ -mi │ ·ce │ - │ ai │ ·făcut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 16 | ✓ | `·Spune │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 16 | ✓ | `·Sp │ une │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·griji │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 17 | ✓ | `Sp │ une │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 17 | ✓ | `·Spun │ e │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ · │ griji │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 18 | ✓ | `Sp │ une │ -mi │ ·ce │ - │ ai │ ·f │ ă │ cut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 19 | ✓ | `Sp │ une │ -m │ i │ ·ce │ - │ ai │ ·f │ ă │ cut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 19 | ✓ | `Sp │ une │ -m │ i │ ·ce │ - │ ai │ ·f │ ă │ cut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 19 | ✓ | `Sp │ une │ - │ mi │ ·ce │ - │ ai │ ·f │ ă │ cut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |

## De-a lungul anilor, și-au construit singuri casa.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `De-a·lungul │ ·anilor │ ,·şi │ -au │ ·construit │ ·singuri │ ·casa.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `De-a·lungul │ ·anilor │ ,·și │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `⟦^⟧ │ ⟦de-a⟧·lungul·anilor │ , │ ⟦și-au⟧ │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 10 | ✓ | `⟦^⟧ │ ⟦de-a⟧ │ ·lungul │ ·anilor │ , │ ⟦și-au⟧ │ ·construit │ ·singuri │ ·casa │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·și │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·și │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·și │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·și │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 12 | ✓ | `De │ -a │ ·lungul │ ·ani │ lor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 12 | ✓ | `De │ -a │ ·lungul │ ·ani │ lor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 12 | ✓ | `De │ -a │ ·lungul │ ·ani │ lor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 13 | ✓ | `·De │ - │ a │ ·lungul │ ·anilor │ , │ ·şi │ - │ au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 13 | ✓ | `·De │ - │ a │ ·lungul │ ·anilor │ , │ ·şi │ - │ au │ ·construit │ ·singuri │ ·casa │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 13 | ✓ | `·De │ - │ a │ ·lungul │ ·anilor │ , │ ·şi │ - │ au │ ·construit │ ·singuri │ ·casa │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 13 | ✓ | `·De │ - │ a │ ·lungul │ ·anilor │ , │ ·și │ - │ au │ ·construit │ ·singuri │ ·casa │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 13 | ✓ | `·De │ - │ a │ ·lungul │ ·anilor │ , │ ·și │ - │ au │ ·construit │ ·singuri │ ·casa │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 14 | ✓ | `De │ -a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ -au │ ·construit │ ·sing │ uri │ ·casa │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 15 | ✓ | `De │ -a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ -au │ ·constr │ uit │ ·sing │ uri │ ·casa │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 15 | ✓ | `De │ -a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ -au │ ·constr │ uit │ ·sing │ uri │ ·casa │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 15 | ✓ | `De │ -a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ -au │ ·const │ ruit │ ·sing │ uri │ ·casa │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 15 | ✓ | `·De │ - │ a │ ·lungul │ ·an │ ilor │ , │ ·și │ - │ au │ ·construit │ ·singur │ i │ ·casa │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 16 | ✓ | `De │ -a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ - │ au │ ·const │ ruit │ ·sing │ uri │ ·casa │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 16 | ✓ | `De │ - │ a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ - │ au │ ·construit │ ·sing │ uri │ ·casa │ .` |

## Te-am căutat peste tot, dar n-am reușit să te găsesc.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 10 | ✓ | `Te │ -am │ ·căutat │ ·peste·tot │ ,·dar │ ·n-am │ ·reuşit │ ·să·te │ ·găsesc │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 10 | ✓ | `Te │ -am │ ·căutat │ ·peste·tot │ ,·dar │ ·n-am │ ·reușit │ ·să·te │ ·găsesc │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 10 | ✓ | `⟦^⟧ │ ⟦te-am⟧ │ ·căutat │ ·peste·tot │ ,·dar │ ⟦n-am⟧ │ ·reușit │ ·să·te │ ·găsesc │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 13 | ✓ | `⟦^⟧ │ ⟦te-am⟧ │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ⟦n-am⟧ │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 15 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ · │ n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 15 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ · │ n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 15 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ · │ n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 16 | ✓ | `·Te │ - │ am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 16 | ✓ | `·Te │ - │ am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 16 | ✓ | `·Te │ - │ am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 16 | ✓ | `·Te │ - │ am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 17 | ✓ | `·Te │ - │ am │ ·căuta │ t │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 18 | ✓ | `Te │ -am │ ·că │ utat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuș │ it │ ·să │ ·te │ ·gă │ s │ esc │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 18 | ✓ | `·Te │ - │ am │ ·că │ uta │ t │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 20 | ✓ | `Te │ - │ am │ ·că │ utat │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reu │ șit │ ·să │ ·te │ ·gă │ ses │ c │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 23 | ✓ | `Te │ -am │ ·că │ ut │ at │ ·p │ este │ ·tot │ , │ ·dar │ ·n │ -am │ ·re │ u │ ș │ it │ ·să │ ·te │ ·g │ ă │ s │ esc │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 23 | ✓ | `Te │ -am │ ·că │ ut │ at │ ·p │ este │ ·tot │ , │ ·dar │ ·n │ -am │ ·re │ u │ ș │ it │ ·să │ ·te │ ·g │ ă │ s │ esc │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 25 | ✓ | `Te │ -am │ ·c │ ă │ ut │ at │ ·pest │ e │ ·tot │ , │ ·dar │ ·n │ -am │ ·re │ u │ ș │ it │ ·s │ ă │ ·te │ ·g │ ă │ s │ esc │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 25 | ✓ | `Te │ - │ am │ ·c │ ă │ ut │ at │ ·pest │ e │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·re │ u │ ș │ it │ ·să │ ·te │ ·g │ ă │ ses │ c.` |

## Ia-l de mână și du-l acasă, că s-a făcut târziu.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 11 | ✓ | `Ia │ -l │ ·de·mână │ ·şi │ ·du │ -l │ ·acasă │ ,·că │ ·s-a·făcut │ ·târziu │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 11 | ✓ | `Ia │ -l │ ·de·mână │ ·și │ ·du │ -l │ ·acasă │ ,·că │ ·s-a·făcut │ ·târziu │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 11 | ✓ | `Ia │ -l │ ·de·mână │ ·și │ ·du │ -l │ ·acasă │ ,·că │ ⟦s-a⟧·făcut │ ·târziu │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 14 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·și │ ·du │ -l │ ·acasă │ , │ ·că │ ⟦s-a⟧ │ ·făcut │ ·târziu │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·și │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·și │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·și │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·și │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 18 | ✓ | `·Ia │ - │ l │ ·de │ ·mână │ ·şi │ ·du │ - │ l │ ·acasă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·târziu │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 18 | ✓ | `I │ a │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acas │ ă │ , │ ·că │ · │ s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 18 | ✓ | `·Ia │ - │ l │ ·de │ ·mână │ ·şi │ ·du │ - │ l │ ·acasă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·târziu │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 18 | ✓ | `I │ a │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acas │ ă │ , │ ·că │ · │ s │ -a │ ·făcut │ ·târziu │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 18 | ✓ | `·Ia │ - │ l │ ·de │ ·mână │ ·şi │ ·du │ - │ l │ ·acasă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·târziu │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 18 | ✓ | `I │ a │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acas │ ă │ , │ ·că │ · │ s │ -a │ ·făcut │ ·târziu │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 18 | ✓ | `I │ a │ -l │ ·de │ ·m │ ână │ ·și │ ·du │ -l │ ·ac │ asă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 18 | ✓ | `·Ia │ - │ l │ ·de │ ·mână │ ·și │ ·du │ - │ l │ ·acasă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·târziu │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 18 | ✓ | `·Ia │ - │ l │ ·de │ ·mână │ ·și │ ·du │ - │ l │ ·acasă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·târziu │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 19 | ✓ | `·I │ a │ - │ l │ ·de │ ·mână │ ·și │ ·du │ - │ l │ ·acasă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·târziu │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 22 | ✓ | `Ia │ - │ l │ ·de │ ·m │ ână │ ·și │ ·du │ - │ l │ ·ac │ asă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·t │ âr │ ziu │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 24 | ✓ | `Ia │ -l │ ·de │ ·m │ ân │ ă │ ·și │ ·du │ -l │ ·ac │ as │ ă │ ,·c │ ă │ ·s │ -a │ ·f │ ă │ cut │ ·t │ âr │ zi │ u │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 24 | ✓ | `Ia │ -l │ ·de │ ·m │ ân │ ă │ ·și │ ·du │ -l │ ·ac │ as │ ă │ ,·c │ ă │ ·s │ -a │ ·f │ ă │ cut │ ·t │ âr │ zi │ u │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 25 | ✓ | `I │ a │ -l │ ·de │ ·m │ ân │ ă │ ·și │ ·du │ -l │ ·ac │ as │ ă │ , │ ·că │ ·s │ -a │ ·f │ ă │ cut │ ·t │ âr │ zi │ u │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 26 | ✓ | `I │ a │ -l │ ·de │ ·m │ ân │ ă │ ·și │ ·du │ -l │ ·ac │ as │ ă │ , │ ·că │ ·s │ -a │ ·f │ ă │ cut │ ·t │ â │ r │ zi │ u │ .` |

## Nu știu dacă mi-ar plăcea să mă mut într-o țară străină.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 10 | ✓ | `Nu·ştiu │ ·dacă │ ·mi-ar │ ·plăcea │ ·să·mă │ ·mut │ ·într-o │ ·ţară │ ·străină │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 11 | ✓ | `Nu │ ·știu │ ·dacă │ ·mi-ar │ ·plăcea │ ·să·mă │ ·mut │ ·într-o │ ·țară │ ·străină │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 11 | ✓ | `Nu │ ·știu │ ·dacă │ ⟦mi-ar⟧ │ ·plăcea │ ·să·mă │ ·mut │ ⟦într-o⟧ │ ·țară │ ·străină │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 12 | ✓ | `Nu │ ·știu │ ·dacă │ ⟦mi-ar⟧ │ ·plăcea │ ·să │ ·mă │ ·mut │ ⟦într-o⟧ │ ·țară │ ·străină │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 14 | ✓ | `Nu │ ·știu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·țară │ ·străină │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 14 | ✓ | `Nu │ ·știu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·țară │ ·străină │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 14 | ✓ | `Nu │ ·știu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·țară │ ·străină │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 14 | ✓ | `Nu │ ·știu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·țară │ ·străină │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 16 | ✓ | `·Nu │ ·ştiu │ ·dacă │ ·mi │ - │ ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·ţară │ ·străină │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 16 | ✓ | `·Nu │ ·ştiu │ ·dacă │ ·mi │ - │ ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·ţară │ ·străină │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 16 | ✓ | `·Nu │ ·ştiu │ ·dacă │ ·mi │ - │ ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·ţară │ ·străină │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 17 | ✓ | `·Nu │ ·știu │ ·dacă │ ·mi │ - │ ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·țară │ ·stră │ ină │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 18 | ✓ | `·Nu │ ·știu │ ·dacă │ ·mi │ - │ ar │ ·plăce │ a │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·țară │ ·străin │ ă │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 19 | ✓ | `·Nu │ ·știu │ ·dacă │ ·mi │ - │ ar │ ·plă │ cea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·țară │ ·stră │ in │ ă │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 20 | ✓ | `Nu │ ·ști │ u │ ·dacă │ ·mi │ -ar │ ·pl │ ă │ cea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ț │ ară │ ·str │ ă │ ină │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 20 | ✓ | `Nu │ ·ști │ u │ ·dacă │ ·mi │ - │ ar │ ·plă │ cea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·ț │ ară │ ·stră │ ină │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 28 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·mi │ -ar │ ·pl │ ă │ cea │ ·să │ ·m │ ă │ ·mut │ ·în │ tr │ -o │ · │ ț │ ar │ ă │ ·str │ ă │ in │ ă │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 28 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·mi │ -ar │ ·pl │ ă │ cea │ ·să │ ·m │ ă │ ·mut │ ·în │ tr │ -o │ · │ ț │ ar │ ă │ ·str │ ă │ in │ ă │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 30 | ✓ | `Nu │ · │ ști │ u │ ·d │ ac │ ă │ ·mi │ -ar │ ·pl │ ă │ cea │ ·s │ ă │ ·m │ ă │ ·mut │ ·î │ nt │ r │ -o │ · │ ț │ ar │ ă │ ·str │ ă │ in │ ă │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 31 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·mi │ - │ ar │ ·pl │ ă │ cea │ ·să │ ·m │ ă │ ·mut │ ·î │ nt │ r │ - │ o │ · │ ț │ ar │ ă │ ·str │ ă │ in │ ă │ .` |

## Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 12 | ✓ | `Ţi │ -am·spus │ ·de·o │ ·mie │ ·de·ori │ : │ ·nu-l │ ·mai │ ·lăsa │ ·să-şi·facă │ ·de·cap │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 13 | ✓ | `Ți │ -am·spus │ ·de·o │ ·mie │ ·de·ori │ : │ ·nu-l │ ·mai │ ·lăsa │ ·să-și │ ·facă │ ·de·cap │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 13 | ✓ | `⟦^⟧ │ ⟦ți-am⟧ │ ·spus │ ·de·o │ ·mie │ ·de·ori │ : │ ⟦nu-l⟧ │ ·mai │ ·lăsa │ ⟦să-și⟧·facă │ ·de·cap │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 17 | ✓ | `⟦^⟧ │ ⟦ți-am⟧ │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ⟦nu-l⟧ │ ·mai │ ·lăsa │ ⟦să-și⟧ │ ·facă │ ·de │ ·cap │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 19 | ✓ | `Ți │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -și │ ·facă │ ·de │ ·cap │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 19 | ✓ | `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 19 | ✓ | `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 19 | ✓ | `Ți │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -și │ ·facă │ ·de │ ·cap │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 19 | ✓ | `Ți │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -și │ ·facă │ ·de │ ·cap │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 19 | ✓ | `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 19 | ✓ | `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 19 | ✓ | `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 19 | ✓ | `Ți │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -și │ ·facă │ ·de │ ·cap │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 19 | ✓ | `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 19 | ✓ | `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 19 | ✓ | `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 21 | ✓ | `Ţi │ -am │ ·spus │ ·de │ · │ o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·fac │ ă │ ·de │ ·cap │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 21 | ✓ | `Ţi │ -am │ ·spus │ ·de │ · │ o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·fac │ ă │ ·de │ ·cap │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 21 | ✓ | `Ţi │ -am │ ·spus │ ·de │ · │ o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·fac │ ă │ ·de │ ·cap │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 22 | ✓ | `·Ţi │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lăsa │ ·să │ - │ şi │ ·facă │ ·de │ ·cap │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 22 | ✓ | `·Ţi │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lăsa │ ·să │ - │ şi │ ·facă │ ·de │ ·cap │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 22 | ✓ | `·Ţi │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lăsa │ ·să │ - │ şi │ ·facă │ ·de │ ·cap │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 24 | ✓ | `· │ Ț │ i │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lăsa │ ·să │ - │ și │ ·facă │ ·de │ ·cap │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 24 | ✓ | `· │ Ț │ i │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lăsa │ ·să │ - │ și │ ·facă │ ·de │ ·cap │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 25 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·sp │ us │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·l │ ă │ sa │ ·să │ -și │ ·fac │ ă │ ·de │ ·cap │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 25 | ✓ | `Ț │ i │ -am │ ·sp │ us │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·l │ ă │ sa │ ·să │ - │ și │ ·fac │ ă │ ·de │ ·cap │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 25 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lăsa │ ·să │ - │ și │ ·facă │ ·de │ ·cap │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 25 | ✓ | `Ț │ i │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lă │ sa │ ·să │ - │ și │ ·fac │ ă │ ·de │ ·cap │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 26 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·sp │ us │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·l │ ă │ sa │ ·să │ - │ și │ ·fac │ ă │ ·de │ ·cap │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 26 | ✓ | `‹C8› │ ‹9A› │ i- │ am │ ·sp │ us │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·l │ ă │ sa │ ·să │ - │ și │ ·fac │ ă │ ·de │ ·cap │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 28 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·sp │ us │ ·de │ ·o │ ·m │ ie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·l │ ă │ sa │ ·s │ ă │ - │ și │ ·fac │ ă │ ·de │ ·cap │ .` |
