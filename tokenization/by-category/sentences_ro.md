# Romanian sentences

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Banca Națională a României a menținut rata dobânzii.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 8 | ✓ | `Banca │ ·Naţională │ ·a·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `Banca │ ·Națională │ ·a·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `Banca │ ·Națională │ ·a·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 9 | ✓ | `·Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 11 | ✓ | `·Banca │ ·Națională │ ·a │ ·României │ ·a │ ·men │ ținut │ ·rata │ ·dobân │ zii │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 12 | ✓ | `·Banca │ ·Națională │ ·a │ ·României │ ·a │ ·men │ ținut │ ·rata │ ·dob │ ânz │ ii │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 14 | ✓ | `Banca │ ·Naţional │ ă │ · │ a │ ·Românie │ i │ · │ a │ ·menţinut │ ·rata │ ·dobânzi │ i │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 14 | ✓ | `Banca │ ·Naţional │ ă │ · │ a │ ·Românie │ i │ · │ a │ ·menţinut │ ·rata │ ·dobânzi │ i │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 14 | ✓ | `Banca │ ·Naţional │ ă │ · │ a │ ·Românie │ i │ · │ a │ ·menţinut │ ·rata │ ·dobânzi │ i │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 14 | ✓ | `·Banca │ ·Național │ ă │ ·a │ ·României │ ·a │ ·men │ ți │ nut │ ·rata │ ·dob │ ân │ zii │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 14 | ✓ | `Ban │ ca │ ·Na │ țională │ ·a │ ·României │ ·a │ ·men │ ținut │ ·rata │ ·dob │ ân │ zii │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 15 | ✓ | `B │ anca │ ·Na │ țională │ ·a │ ·Român │ iei │ ·a │ ·men │ ținut │ ·rata │ ·dob │ ân │ zii │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 20 | ✓ | `B │ anca │ ·Na │ ț │ ional │ ă │ ·a │ ·României │ ·a │ ·men │ ț │ in │ ut │ ·r │ ata │ ·dob │ ân │ z │ ii │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 22 | ✓ | `B │ anca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i │ ·a │ ·men │ ț │ in │ ut │ ·rata │ ·dob │ ân │ z │ ii │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 23 | ✓ | `Ban │ ca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i │ ·a │ ·men │ ț │ in │ ut │ ·r │ ata │ ·dob │ ân │ z │ ii │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 23 | ✓ | `Ban │ ca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i │ ·a │ ·men │ ț │ in │ ut │ ·r │ ata │ ·dob │ ân │ z │ ii │ .` |

## Copiii învață la școală despre istoria țării.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 6 | ✓ | `Copiii │ ·învaţă │ ·la·şcoală │ ·despre │ ·istoria │ ·ţării.` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 6 | ✓ | `Copiii │ ·învață │ ·la·școală │ ·despre │ ·istoria │ ·țării.` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 6 | ✓ | `Copiii │ ·învață │ ·la·școală │ ·despre │ ·istoria │ ·țării.` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 8 | ✓ | `·Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 8 | ✓ | `·Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 8 | ✓ | `·Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 9 | ✓ | `·Copiii │ ·înv │ ață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 10 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoal │ ă │ ·despre │ · │ istoria │ ·ţării │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 10 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoal │ ă │ ·despre │ · │ istoria │ ·ţării │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 10 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoal │ ă │ ·despre │ · │ istoria │ ·ţării │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 10 | ✓ | `·Cop │ iii │ ·înva │ ță │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 12 | ✓ | `·Copii │ i │ ·în │ va │ ță │ ·la │ ·școală │ ·despre │ ·istoria │ ·țări │ i │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 15 | ✓ | `Cop │ iii │ ·în │ va │ ță │ ·la │ ·ș │ coal │ ă │ ·despre │ ·ist │ oria │ ·ță │ rii │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 15 | ✓ | `Cop │ iii │ ·în │ va │ ță │ ·la │ ·ș │ coal │ ă │ ·despre │ ·ist │ oria │ ·ț │ ării │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 20 | ✓ | `Cop │ iii │ ·în │ va │ ț │ ă │ ·la │ · │ ș │ coal │ ă │ ·des │ pre │ ·ist │ oria │ · │ ț │ ă │ rii │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 20 | ✓ | `Cop │ iii │ ·în │ va │ ț │ ă │ ·la │ · │ ș │ coal │ ă │ ·des │ pre │ ·ist │ oria │ · │ ț │ ă │ rii │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 21 | ✓ | `Cop │ iii │ ·în │ va │ ț │ ă │ ·la │ · │ ș │ coal │ ă │ ·despre │ · │ istor │ ia │ · │ ț │ ă │ ri │ i │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 21 | ✓ | `Cop │ iii │ ·în │ va │ ț │ ă │ ·la │ · │ ș │ coal │ ă │ ·despre │ · │ istor │ ia │ · │ ț │ ă │ ri │ i │ .` |

## Mâine dimineață plecăm spre munte cu trenul de la ora opt.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 10 | ✓ | `Mâine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de·la·ora │ ·opt │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 11 | ✓ | `M │ âine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de·la·ora │ ·opt │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 11 | ✓ | `M │ âine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de·la·ora │ ·opt │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 12 | ✓ | `Mâine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 12 | ✓ | `Mâine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 12 | ✓ | `Mâine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 12 | ✓ | `Mâine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 12 | ✓ | `Mâine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 12 | ✓ | `Mâine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 12 | ✓ | `Mâine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 13 | ✓ | `M │ âine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 13 | ✓ | `M │ âine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 13 | ✓ | `· │ Mâine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 13 | ✓ | `· │ Mâine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 13 | ✓ | `M │ âine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 14 | ✓ | `· │ Mâine │ ·dimineaţă │ ·plec │ ăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 14 | ✓ | `M │ âine │ ·dimineaţă │ ·ple │ căm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 14 | ✓ | `M │ âine │ ·dimineață │ ·ple │ căm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 14 | ✓ | `Mâin │ e │ ·dimineaţă │ ·plecă │ m │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 14 | ✓ | `M │ âine │ ·dimineaţă │ ·ple │ căm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 14 | ✓ | `Mâin │ e │ ·dimineaţă │ ·plecă │ m │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 15 | ✓ | `Mâin │ e │ ·dimineaţă │ ·plec │ ă │ m │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 15 | ✓ | `·Mâ │ ine │ ·diminea │ ță │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 15 | ✓ | `·M │ âine │ ·dimineață │ ·plec │ ăm │ ·spre │ ·munte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 20 | ✓ | `M │ â │ ine │ ·dim │ inea │ ță │ ·ple │ c │ ăm │ ·spre │ ·m │ unte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 20 | ✓ | `·M │ â │ ine │ ·di │ mine │ a │ ță │ ·plec │ ăm │ ·spre │ ·mun │ te │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 20 | ✓ | `M │ â │ ine │ ·dimin │ ea │ ță │ ·ple │ c │ ăm │ ·spre │ ·m │ unte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 21 | ✓ | `M │ â │ ine │ ·dim │ inea │ ț │ ă │ ·ple │ c │ ăm │ ·spre │ ·m │ unte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 21 | ✓ | `M │ â │ ine │ ·dim │ inea │ ț │ ă │ ·ple │ c │ ăm │ ·spre │ ·m │ unte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 22 | ✓ | `M │ â │ ine │ ·dim │ inea │ ț │ ă │ ·ple │ c │ ă │ m │ ·sp │ re │ ·m │ unte │ ·cu │ ·tren │ ul │ ·de·la │ ·ora │ ·opt │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 23 | ✓ | `M │ â │ ine │ ·dim │ inea │ ț │ ă │ ·ple │ c │ ă │ m │ ·sp │ re │ ·m │ unt │ e │ ·cu │ ·tren │ ul │ ·de·la │ ·ora │ ·opt │ .` |

## Legea intră în vigoare la trei zile de la publicare.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 8 | ✓ | `Legea │ ·intră │ ·în·vigoare │ ·la │ ·trei·zile │ ·de·la │ ·publicare │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `Legea │ ·intră │ ·în·vigoare │ ·la │ ·trei │ ·zile·de·la │ ·publicare │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `Legea │ ·intră │ ·în·vigoare │ ·la │ ·trei │ ·zile·de·la │ ·publicare │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 11 | ✓ | `·Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 11 | ✓ | `·Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 11 | ✓ | `·Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 12 | ✓ | `·Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·public │ are │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 12 | ✓ | `·Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicar │ e │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 13 | ✓ | `·Legea │ ·in │ tră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicar │ e │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 15 | ✓ | `Leg │ ea │ ·intr │ ă │ ·în │ ·vig │ oare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publica │ re │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 16 | ✓ | `Le │ gea │ ·intr │ ă │ ·în │ ·v │ igo │ are │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·public │ are │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 17 | ✓ | `Le │ gea │ ·intr │ ă │ ·în │ ·vig │ o │ are │ ·la │ ·tre │ i │ ·z │ ile │ ·de·la │ ·public │ are │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 18 | ✓ | `Le │ ge │ a │ ·intr │ ă │ ·în │ ·vig │ o │ are │ ·la │ ·tre │ i │ ·z │ ile │ ·de·la │ ·public │ are │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 19 | ✓ | `Le │ ge │ a │ ·intr │ ă │ ·în │ ·v │ igo │ are │ ·la │ ·tre │ i │ ·z │ ile │ ·de │ ·la │ ·public │ are │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 19 | ✓ | `Le │ ge │ a │ ·intr │ ă │ ·în │ ·v │ igo │ are │ ·la │ ·tre │ i │ ·z │ ile │ ·de │ ·la │ ·public │ are │ .` |

## Nu știu dacă o să reușim să terminăm proiectul până vineri.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 10 | ✓ | `Nu·ştiu │ ·dacă │ ·o·să │ ·reuşim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 12 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reușim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 12 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reușim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-96k](../tokenizers/roen-96k.md) | 12 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 12 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 12 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reușim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 12 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 12 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 13 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reușim │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 13 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşim │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 13 | ✓ | `·Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşim │ ·să │ · │ terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 13 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşim │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 13 | ✓ | `Nu │ ·știu │ ·dacă │ ·o·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 13 | ✓ | `Nu │ ·știu │ ·dacă │ ·o·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 14 | ✓ | `·Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşi │ m │ ·să │ ·termină │ m │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuş │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 14 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 14 | ✓ | `·Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşi │ m │ ·să │ · │ terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuş │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 14 | ✓ | `·Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 14 | ✓ | `·Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reuși │ m │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 15 | ✓ | `·Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·re │ uș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 16 | ✓ | `Nu │ ·ştiu │ ·dacă │ · │ o │ ·să │ ·reuşi │ m │ ·să │ ·termină │ m │ ·proiectul │ ·până │ ·viner │ i │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 16 | ✓ | `Nu │ ·ştiu │ ·dacă │ · │ o │ ·să │ ·reuşi │ m │ ·să │ ·termină │ m │ ·proiectul │ ·până │ ·viner │ i │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 16 | ✓ | `Nu │ ·ştiu │ ·dacă │ · │ o │ ·să │ ·reuşi │ m │ ·să │ ·termină │ m │ ·proiectul │ ·până │ ·viner │ i │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 18 | ✓ | `Nu │ ·ști │ u │ ·dacă │ ·o │ ·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiect │ ul │ ·până │ ·v │ iner │ i │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 18 | ✓ | `Nu │ ·ști │ u │ ·dacă │ ·o │ ·să │ ·reu │ ș │ im │ ·să │ ·termin │ ăm │ ·proiect │ ul │ ·până │ ·v │ ineri │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 26 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·o │ ·să │ ·re │ u │ ș │ im │ ·să │ ·termin │ ăm │ ·pro │ iect │ ul │ ·p │ ân │ ă │ ·v │ iner │ i │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 26 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·o │ ·să │ ·re │ u │ ș │ im │ ·să │ ·termin │ ăm │ ·pro │ iect │ ul │ ·p │ ân │ ă │ ·v │ iner │ i │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 26 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·o │ ·să │ ·re │ u │ ș │ im │ ·să │ ·termin │ ă │ m │ ·pro │ iect │ ul │ ·p │ ân │ ă │ ·v │ iner │ i.` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 29 | ✓ | `Nu │ · │ ști │ u │ ·d │ ac │ ă │ ·o │ ·s │ ă │ ·re │ u │ ș │ im │ ·s │ ă │ ·termin │ ă │ m │ ·pro │ i │ ect │ ul │ ·p │ ân │ ă │ ·v │ iner │ i.` |

## Pe malurile Dunării, diminețile aduc mireasma stufului ud.

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-96k](../tokenizers/roen-96k.md) | 11 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimineţile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 11 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·diminețile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |
| [roen-128k](../tokenizers/roen-128k.md) | 11 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimineţile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 11 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimineţile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 11 | ✓ | `·Pe │ ·malurile │ ·Dunării │ , │ ·dimineţile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 11 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimineţile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ ţile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ ţile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ ţile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 13 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mire │ asma │ ·stuf │ ului │ ·ud │ .` |
| [roen-64k](../tokenizers/roen-64k.md) | 13 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ ţile │ ·aduc │ ·mire │ asma │ ·stuf │ ului │ ·ud │ .` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 13 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ ţile │ ·aduc │ ·mire │ asma │ ·stu │ fului │ ·ud │ .` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 13 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mire │ asma │ ·stu │ fului │ ·ud │ .` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 14 | ✓ | `·Pe │ ·malurile │ ·Dunării │ , │ ·di │ mine │ ţi │ le │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 15 | ✓ | `·Pe │ ·malurile │ ·Dunării │ , │ ·di │ mine │ ţi │ le │ ·aduc │ ·mireasma │ ·stuf │ ului │ · │ ud │ .` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 18 | ✓ | `Pe │ ·maluri │ le │ ·Dunăr │ i │ i │ , │ ·dimineţi │ le │ ·aduc │ ·mireasm │ a │ ·stuf │ ului │ · │ u │ d │ .` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 18 | ✓ | `Pe │ ·maluril │ e │ ·Dunăr │ i │ i │ , │ ·dimineţi │ le │ ·aduc │ ·mireasm │ a │ ·stuf │ ului │ · │ u │ d │ .` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 18 | ✓ | `Pe │ ·maluril │ e │ ·Dunăr │ i │ i │ , │ ·dimineţi │ le │ ·aduc │ ·mireasm │ a │ ·stuf │ ului │ · │ u │ d │ .` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 18 | ✓ | `·Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·dim │ ine │ țile │ ·aduc │ ·mire │ as │ ma │ ·st │ uf │ ului │ ·ud │ .` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 19 | ✓ | `Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·dim │ ine │ țile │ ·a │ duc │ ·m │ ire │ asma │ ·stu │ ful │ ui │ ·ud │ .` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 19 | ✓ | `·Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·di │ mine │ ți │ le │ ·aduc │ ·mire │ as │ ma │ ·stu │ f │ ului │ ·ud │ .` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 19 | ✓ | `Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·dim │ ine │ ț │ ile │ ·a │ duc │ ·mire │ asma │ ·stu │ ful │ ui │ ·ud │ .` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 19 | ✓ | `·Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·di │ mine │ ți │ le │ ·aduc │ ·mire │ as │ ma │ · │ stuf │ ului │ ·ud │ .` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 21 | ✓ | `Pe │ ·mal │ ur │ ile │ ·Dun │ ă │ rii │ , │ ·dim │ ine │ ț │ ile │ ·ad │ uc │ ·mire │ asma │ ·stu │ ful │ ui │ ·ud │ .` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 22 | ✓ | `Pe │ ·mal │ urile │ ·Dun │ ă │ ri │ i │ , │ ·dim │ ine │ ț │ ile │ ·ad │ uc │ ·m │ ire │ asma │ ·stu │ ful │ ui │ ·ud │ .` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 22 | ✓ | `Pe │ ·mal │ urile │ ·Dun │ ă │ ri │ i │ , │ ·dim │ ine │ ț │ ile │ ·ad │ uc │ ·m │ ire │ asma │ ·stu │ ful │ ui │ ·ud │ .` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 22 | ✓ | `Pe │ ·mal │ ur │ ile │ ·Dun │ ă │ rii │ , │ ·dim │ ine │ ț │ ile │ ·ad │ uc │ ·mire │ asma │ ·st │ u │ ful │ ui │ ·ud │ .` |
