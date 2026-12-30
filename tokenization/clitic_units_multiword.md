# Clitic units and multi-word tokens

Tokenizers trained on the same 80M-character slice of the roen mix, so the differences come from the method, not the data: plain BPE, BPE with Romanian clitic units (`⟦s-a⟧`, `⟦^⟧` marks a capital, `⟦~⟧` missing diacritics), multi-word BPE (SuperBPE), and both together, where a unit can merge with its neighbours (`⟦s-a⟧·dus`). [All tokenizers](README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Totals

| Category | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---:|---:|---:|---:|---:|
| [Clitics: basics](by-category/clitics.md) | 63 | 62 | 63 | 53 | 50 |
| [Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)](by-category/clitics_perfect.md) | 87 | 87 | 83 | 79 | 80 |
| [Clitics: two pronouns (mi-l, ți-o, mi l-a)](by-category/clitics_double.md) | 73 | 68 | 73 | 67 | 67 |
| [Clitics: negation (n-am, nu-i, nu-mi)](by-category/clitics_negation.md) | 62 | 63 | 62 | 57 | 55 |
| [Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)](by-category/clitics_mood.md) | 76 | 72 | 74 | 67 | 66 |
| [Clitics: prepositions and articles (într-un, de-a, pe-un)](by-category/clitics_prepositions.md) | 61 | 61 | 57 | 50 | 53 |
| [Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)](by-category/clitics_enclitic.md) | 104 | 102 | 100 | 88 | 87 |
| [Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)](by-category/clitics_literary.md) | 46 | 46 | 43 | 42 | 42 |
| [Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)](by-category/clitics_colloquial.md) | 85 | 82 | 84 | 78 | 76 |
| [Clitics: capitals, missing diacritics, dash and apostrophe variants](by-category/clitics_variants.md) | 71 | 75 | 70 | 64 | 62 |
| [Clitic or not: same letters, different words (ia / i-a, sa / s-a)](by-category/clitics_ambiguous.md) | 66 | 66 | 65 | 52 | 51 |
| [Hyphenated words that are not clitics (nord-est, prim-ministru)](by-category/clitics_not_clitics.md) | 50 | 50 | 38 | 38 | 38 |
| [Clitic-dense sentences](by-category/clitics_sentences.md) | 147 | 128 | 147 | 106 | 105 |
| [Multi-word expressions (de asemenea, în ceea ce privește)](by-category/multiword_ro.md) | 101 | 96 | 99 | 64 | 63 |
| [Romanian sentences](by-category/sentences_ro.md) | 69 | 69 | 66 | 58 | 58 |
| **All of these** | **1161** | **1127** | **1124** | **963** | **953** |

## Clitics: basics

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| S-a dus acasă. | 5: `S │ -a │ ·dus │ ·acasă │ .` | 5: `⟦^⟧ │ ⟦s-a⟧ │ ·dus │ ·acasă │ .` | 5: `S │ -a │ ·dus │ ·acasă │ .` | 4: `S-a │ ·dus │ ·acasă │ .` | 4: `⟦^⟧⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 5: `L │ -am │ ·văzut │ ·ieri │ .` | 5: `⟦^⟧ │ ⟦l-am⟧ │ ·văzut │ ·ieri │ .` | 5: `L │ -am │ ·văzut │ ·ieri │ .` | 5: `L │ -am │ ·văzut │ ·ieri │ .` | 4: `⟦^⟧⟦l-am⟧ │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 6: `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` | 5: `Nu │ ⟦mi-a⟧ │ ·spus │ ·nimic │ .` | 6: `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` | 3: `Nu │ ·mi-a·spus │ ·nimic.` | 3: `Nu │ ⟦mi-a⟧·spus │ ·nimic.` |
| Într-o zi de vară. | 6: `Într │ -o │ ·zi │ ·de │ ·vară │ .` | 6: `⟦^⟧ │ ⟦într-o⟧ │ ·zi │ ·de │ ·vară │ .` | 6: `Într │ -o │ ·zi │ ·de │ ·vară │ .` | 4: `Într-o │ ·zi·de │ ·vară │ .` | 4: `⟦^⟧⟦într-o⟧ │ ·zi·de │ ·vară │ .` |
| N-am timp acum. | 5: `N │ -am │ ·timp │ ·acum │ .` | 5: `⟦^⟧ │ ⟦n-am⟧ │ ·timp │ ·acum │ .` | 5: `N │ -am │ ·timp │ ·acum │ .` | 4: `N │ -am │ ·timp │ ·acum.` | 3: `⟦^⟧⟦n-am⟧ │ ·timp │ ·acum.` |
| Să-și ia haina. | 5: `Să │ -şi │ ·ia │ ·haina │ .` | 5: `⟦^⟧ │ ⟦să-și⟧ │ ·ia │ ·haina │ .` | 5: `Să │ -şi │ ·ia │ ·haina │ .` | 5: `Să │ -și │ ·ia │ ·haina │ .` | 5: `⟦^⟧ │ ⟦să-și⟧ │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 4: `Spune │ -mi │ -o │ !` | 4: `Spune │ -mi │ -o │ !` | 4: `Spune │ -mi │ -o │ !` | 4: `Spune │ -mi │ -o │ !` | 4: `Spune │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 8: `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` | 8: `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` | 8: `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` | 6: `D │ ându-i │ -le │ ,·a │ ·plecat │ .` | 6: `D │ ându-i │ -le │ ,·a │ ·plecat │ .` |
| Ce-ai făcut? | 4: `Ce │ -ai │ ·făcut │ ?` | 4: `⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` | 4: `Ce │ -ai │ ·făcut │ ?` | 4: `Ce │ -ai │ ·făcut │ ?` | 4: `⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| Dintr-un oraș mic. | 5: `Dintr │ -un │ ·oraş │ ·mic │ .` | 5: `⟦^⟧ │ ⟦dintr-un⟧ │ ·oraș │ ·mic │ .` | 5: `Dintr │ -un │ ·oraş │ ·mic │ .` | 4: `Dintr │ -un │ ·oraș │ ·mic.` | 4: `⟦^⟧ │ ⟦dintr-un⟧ │ ·oraș │ ·mic.` |
| M-aș duce mâine. | 5: `M │ -aş │ ·duce │ ·mâine │ .` | 5: `⟦^⟧ │ ⟦m-aș⟧ │ ·duce │ ·mâine │ .` | 5: `M │ -aş │ ·duce │ ·mâine │ .` | 5: `M │ -aș │ ·duce │ ·mâine │ .` | 5: `⟦^⟧ │ ⟦m-aș⟧ │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 5: `I │ -am │ ·dat │ ·cartea │ .` | 5: `⟦^⟧ │ ⟦i-am⟧ │ ·dat │ ·cartea │ .` | 5: `I │ -am │ ·dat │ ·cartea │ .` | 5: `I │ -am │ ·dat │ ·cartea │ .` | 4: `⟦^⟧ │ ⟦i-am⟧·dat │ ·cartea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| M-a sunat aseară. | 6: `M │ -a │ ·sunat │ ·ase │ ară │ .` | 6: `⟦^⟧ │ ⟦m-a⟧ │ ·sunat │ ·ase │ ară │ .` | 5: `M │ -a │ ·sunat │ ·aseară │ .` | 5: `M │ -a │ ·sunat │ ·aseară │ .` | 5: `⟦^⟧ │ ⟦m-a⟧ │ ·sunat │ ·aseară │ .` |
| Te-a căutat cineva. | 5: `Te │ -a │ ·căutat │ ·cineva │ .` | 5: `⟦^⟧ │ ⟦te-a⟧ │ ·căutat │ ·cineva │ .` | 5: `Te │ -a │ ·căutat │ ·cineva │ .` | 5: `Te │ -a │ ·căutat │ ·cineva │ .` | 5: `⟦^⟧ │ ⟦te-a⟧ │ ·căutat │ ·cineva │ .` |
| L-au prins pe hoț. | 7: `L │ -au │ ·prins │ ·pe │ ·ho │ ţ │ .` | 7: `⟦^⟧ │ ⟦l-au⟧ │ ·prins │ ·pe │ ·ho │ ț │ .` | 6: `L │ -au │ ·prins │ ·pe │ ·hoţ │ .` | 7: `L │ -au │ ·prins │ ·pe │ ·ho │ ț │ .` | 7: `⟦^⟧ │ ⟦l-au⟧ │ ·prins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 6: `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` | 6: `⟦^⟧ │ ⟦i-au⟧ │ ·scris │ ·o │ ·scrisoare │ .` | 6: `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` | 5: `I │ -au │ ·scris │ ·o·scrisoare │ .` | 5: `⟦^⟧ │ ⟦i-au⟧ │ ·scris │ ·o·scrisoare │ .` |
| Ne-a invitat la masă. | 6: `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` | 6: `⟦^⟧ │ ⟦ne-a⟧ │ ·invitat │ ·la │ ·masă │ .` | 6: `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` | 6: `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` | 6: `⟦^⟧ │ ⟦ne-a⟧ │ ·invitat │ ·la │ ·masă │ .` |
| V-a plăcut filmul? | 5: `V │ -a │ ·plăcut │ ·filmul │ ?` | 5: `⟦^⟧ │ ⟦v-a⟧ │ ·plăcut │ ·filmul │ ?` | 5: `V │ -a │ ·plăcut │ ·filmul │ ?` | 5: `V │ -a │ ·plăcut │ ·filmul │ ?` | 5: `⟦^⟧ │ ⟦v-a⟧ │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 5: `Le │ -am │ ·spus │ ·adevărul │ .` | 5: `⟦^⟧ │ ⟦le-am⟧ │ ·spus │ ·adevărul │ .` | 5: `Le │ -am │ ·spus │ ·adevărul │ .` | 4: `Le │ -am·spus │ ·adevărul │ .` | 5: `⟦^⟧ │ ⟦le-am⟧ │ ·spus │ ·adevărul │ .` |
| Ți-am adus ceva. | 5: `Ţi │ -am │ ·adus │ ·ceva │ .` | 5: `⟦^⟧ │ ⟦ți-am⟧ │ ·adus │ ·ceva │ .` | 5: `Ţi │ -am │ ·adus │ ·ceva │ .` | 4: `Ți │ -am │ ·adus │ ·ceva.` | 4: `⟦^⟧ │ ⟦ți-am⟧ │ ·adus │ ·ceva.` |
| Mi-ai promis. | 4: `Mi │ -ai │ ·promis │ .` | 4: `⟦^⟧ │ ⟦mi-ai⟧ │ ·promis │ .` | 4: `Mi │ -ai │ ·promis │ .` | 4: `Mi │ -ai │ ·promis │ .` | 4: `⟦^⟧ │ ⟦mi-ai⟧ │ ·promis │ .` |
| S-au întâlnit la gară. | 7: `S │ -au │ ·întâlnit │ ·la │ ·g │ ară │ .` | 7: `⟦^⟧ │ ⟦s-au⟧ │ ·întâlnit │ ·la │ ·g │ ară │ .` | 6: `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` | 5: `S-au │ ·întâlnit │ ·la │ ·gară │ .` | 5: `⟦^⟧⟦s-au⟧ │ ·întâlnit │ ·la │ ·gară │ .` |
| Și-a cumpărat o mașină. | 6: `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` | 6: `⟦^⟧ │ ⟦și-a⟧ │ ·cumpărat │ ·o │ ·mașină │ .` | 6: `Şi │ -a │ ·cumpărat │ ·o │ ·maşină │ .` | 6: `Și │ -a │ ·cumpărat │ ·o │ ·mașină │ .` | 6: `⟦^⟧ │ ⟦și-a⟧ │ ·cumpărat │ ·o │ ·mașină │ .` |
| Și-au luat rămas-bun. | 7: `Şi │ -au │ ·luat │ ·rămas │ - │ bun │ .` | 7: `⟦^⟧ │ ⟦și-au⟧ │ ·luat │ ·rămas │ - │ bun │ .` | 6: `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` | 6: `Și │ -au │ ·luat │ ·rămas │ -bun │ .` | 6: `⟦^⟧ │ ⟦și-au⟧ │ ·luat │ ·rămas │ -bun │ .` |
| V-ați gândit bine? | 5: `V │ -aţi │ ·gândit │ ·bine │ ?` | 5: `⟦^⟧ │ ⟦v-ați⟧ │ ·gândit │ ·bine │ ?` | 5: `V │ -aţi │ ·gândit │ ·bine │ ?` | 5: `V │ -ați │ ·gândit │ ·bine │ ?` | 5: `⟦^⟧ │ ⟦v-ați⟧ │ ·gândit │ ·bine │ ?` |
| Ne-ați ajutat mult. | 5: `Ne │ -aţi │ ·ajutat │ ·mult │ .` | 5: `⟦^⟧ │ ⟦ne-ați⟧ │ ·ajutat │ ·mult │ .` | 5: `Ne │ -aţi │ ·ajutat │ ·mult │ .` | 4: `Ne │ -ați │ ·ajutat │ ·mult.` | 4: `⟦^⟧ │ ⟦ne-ați⟧ │ ·ajutat │ ·mult.` |
| L-ați văzut? | 4: `L │ -aţi │ ·văzut │ ?` | 4: `⟦^⟧ │ ⟦l-ați⟧ │ ·văzut │ ?` | 4: `L │ -aţi │ ·văzut │ ?` | 4: `L │ -ați │ ·văzut │ ?` | 4: `⟦^⟧ │ ⟦l-ați⟧ │ ·văzut │ ?` |
| M-ați înțeles? | 4: `M │ -aţi │ ·înţeles │ ?` | 4: `⟦^⟧ │ ⟦m-ați⟧ │ ·înțeles │ ?` | 4: `M │ -aţi │ ·înţeles │ ?` | 4: `M │ -ați │ ·înțeles │ ?` | 4: `⟦^⟧ │ ⟦m-ați⟧ │ ·înțeles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| Mi-l dai și mie? | 6: `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` | 6: `⟦^⟧ │ ⟦mi-l⟧ │ ·dai │ ·și │ ·mie │ ?` | 6: `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` | 6: `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` | 6: `⟦^⟧ │ ⟦mi-l⟧ │ ·dai │ ·și │ ·mie │ ?` |
| Ți-o dau mâine. | 5: `Ţi │ -o │ ·dau │ ·mâine │ .` | 5: `⟦^⟧ │ ⟦ți-o⟧ │ ·dau │ ·mâine │ .` | 5: `Ţi │ -o │ ·dau │ ·mâine │ .` | 5: `Ți │ -o │ ·dau │ ·mâine │ .` | 5: `⟦^⟧ │ ⟦ți-o⟧ │ ·dau │ ·mâine │ .` |
| I-l trimit azi. | 5: `I │ -l │ ·trimit │ ·azi │ .` | 5: `⟦^⟧ │ ⟦i-l⟧ │ ·trimit │ ·azi │ .` | 5: `I │ -l │ ·trimit │ ·azi │ .` | 5: `I │ -l │ ·trimit │ ·azi │ .` | 5: `⟦^⟧ │ ⟦i-l⟧ │ ·trimit │ ·azi │ .` |
| Ni-l prezintă directorul. | 5: `Ni │ -l │ ·prezintă │ ·directorul │ .` | 5: `⟦^⟧ │ ⟦ni-l⟧ │ ·prezintă │ ·directorul │ .` | 5: `Ni │ -l │ ·prezintă │ ·directorul │ .` | 5: `Ni │ -l │ ·prezintă │ ·directorul │ .` | 5: `⟦^⟧ │ ⟦ni-l⟧ │ ·prezintă │ ·directorul │ .` |
| Vi-l recomand. | 4: `Vi │ -l │ ·recomand │ .` | 4: `⟦^⟧ │ ⟦vi-l⟧ │ ·recomand │ .` | 4: `Vi │ -l │ ·recomand │ .` | 4: `Vi │ -l │ ·recomand │ .` | 4: `⟦^⟧ │ ⟦vi-l⟧ │ ·recomand │ .` |
| Li-l arăt eu. | 5: `Li │ -l │ ·arăt │ ·eu │ .` | 5: `⟦^⟧ │ ⟦li-l⟧ │ ·arăt │ ·eu │ .` | 5: `Li │ -l │ ·arăt │ ·eu │ .` | 4: `Li │ -l │ ·arăt │ ·eu.` | 4: `⟦^⟧ │ ⟦li-l⟧ │ ·arăt │ ·eu.` |
| Mi-i aduce fratele. | 5: `Mi │ -i │ ·aduce │ ·fratele │ .` | 5: `⟦^⟧ │ ⟦mi-i⟧ │ ·aduce │ ·fratele │ .` | 5: `Mi │ -i │ ·aduce │ ·fratele │ .` | 5: `Mi │ -i │ ·aduce │ ·fratele │ .` | 5: `⟦^⟧ │ ⟦mi-i⟧ │ ·aduce │ ·fratele │ .` |
| Ți-le dau înapoi. | 5: `Ţi │ -le │ ·dau │ ·înapoi │ .` | 5: `⟦^⟧ │ ⟦ți-le⟧ │ ·dau │ ·înapoi │ .` | 5: `Ţi │ -le │ ·dau │ ·înapoi │ .` | 5: `Ți │ -le │ ·dau │ ·înapoi │ .` | 5: `⟦^⟧ │ ⟦ți-le⟧ │ ·dau │ ·înapoi │ .` |
| Mi l-a dat ieri. | 6: `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` | 5: `Mi │ ⟦l-a⟧ │ ·dat │ ·ieri │ .` | 6: `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` | 5: `Mi │ ·l-a │ ·dat │ ·ieri │ .` | 5: `Mi │ ⟦l-a⟧ │ ·dat │ ·ieri │ .` |
| Ți l-am trimis. | 5: `Ţi │ ·l │ -am │ ·trimis │ .` | 5: `Ț │ i │ ⟦l-am⟧ │ ·trimis │ .` | 5: `Ţi │ ·l │ -am │ ·trimis │ .` | 4: `Ți │ ·l-am │ ·trimis │ .` | 5: `Ț │ i │ ⟦l-am⟧ │ ·trimis │ .` |
| Nu ți le-am dat. | 6: `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` | 5: `Nu │ ·ți │ ⟦le-am⟧ │ ·dat │ .` | 6: `Nu │ ·ţi │ ·le │ -am │ ·dat │ .` | 5: `Nu │ ·ți │ ·le-am │ ·dat │ .` | 5: `Nu │ ·ți │ ⟦le-am⟧ │ ·dat │ .` |
| Și l-a asumat. | 5: `Şi │ ·l │ -a │ ·asumat │ .` | 4: `Și │ ⟦l-a⟧ │ ·asumat │ .` | 5: `Şi │ ·l │ -a │ ·asumat │ .` | 4: `Și │ ·l-a │ ·asumat │ .` | 4: `Și │ ⟦l-a⟧ │ ·asumat │ .` |
| Să mi-l dai. | 5: `Să │ ·mi │ -l │ ·dai │ .` | 4: `Să │ ⟦mi-l⟧ │ ·dai │ .` | 5: `Să │ ·mi │ -l │ ·dai │ .` | 5: `Să │ ·mi │ -l │ ·dai │ .` | 4: `Să │ ⟦mi-l⟧ │ ·dai │ .` |
| Nu mi-o mai cere. | 6: `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` | 5: `Nu │ ⟦mi-o⟧ │ ·mai │ ·cere │ .` | 6: `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` | 5: `Nu │ ·mi-o │ ·mai │ ·cere │ .` | 5: `Nu │ ⟦mi-o⟧ │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| N-am înțeles. | 4: `N │ -am │ ·înţeles │ .` | 4: `⟦^⟧ │ ⟦n-am⟧ │ ·înțeles │ .` | 4: `N │ -am │ ·înţeles │ .` | 4: `N │ -am │ ·înțeles │ .` | 3: `⟦^⟧⟦n-am⟧ │ ·înțeles │ .` |
| N-a venit nimeni. | 5: `N │ -a │ ·venit │ ·nimeni │ .` | 5: `⟦^⟧ │ ⟦n-a⟧ │ ·venit │ ·nimeni │ .` | 5: `N │ -a │ ·venit │ ·nimeni │ .` | 5: `N │ -a │ ·venit │ ·nimeni │ .` | 5: `⟦^⟧ │ ⟦n-a⟧ │ ·venit │ ·nimeni │ .` |
| N-au plecat încă. | 5: `N │ -au │ ·plecat │ ·încă │ .` | 5: `⟦^⟧ │ ⟦n-au⟧ │ ·plecat │ ·încă │ .` | 5: `N │ -au │ ·plecat │ ·încă │ .` | 5: `N │ -au │ ·plecat │ ·încă │ .` | 5: `⟦^⟧ │ ⟦n-au⟧ │ ·plecat │ ·încă │ .` |
| N-ai dreptate. | 4: `N │ -ai │ ·dreptate │ .` | 4: `⟦^⟧ │ ⟦n-ai⟧ │ ·dreptate │ .` | 4: `N │ -ai │ ·dreptate │ .` | 3: `N │ -ai │ ·dreptate.` | 3: `⟦^⟧ │ ⟦n-ai⟧ │ ·dreptate.` |
| N-ați auzit? | 4: `N │ -aţi │ ·auzit │ ?` | 4: `⟦^⟧ │ ⟦n-ați⟧ │ ·auzit │ ?` | 4: `N │ -aţi │ ·auzit │ ?` | 4: `N │ -ați │ ·auzit │ ?` | 4: `⟦^⟧ │ ⟦n-ați⟧ │ ·auzit │ ?` |
| N-aș zice asta. | 5: `N │ -aş │ ·zice │ ·asta │ .` | 5: `⟦^⟧ │ ⟦n-aș⟧ │ ·zice │ ·asta │ .` | 5: `N │ -aş │ ·zice │ ·asta │ .` | 4: `N │ -aș │ ·zice │ ·asta.` | 4: `⟦^⟧ │ ⟦n-aș⟧ │ ·zice │ ·asta.` |
| N-o cunosc. | 4: `N │ -o │ ·cunosc │ .` | 4: `⟦^⟧ │ ⟦n-o⟧ │ ·cunosc │ .` | 4: `N │ -o │ ·cunosc │ .` | 4: `N │ -o │ ·cunosc │ .` | 4: `⟦^⟧ │ ⟦n-o⟧ │ ·cunosc │ .` |
| N-are rost. | 4: `N │ -are │ ·rost │ .` | 5: `⟦^⟧ │ ⟦n-⟧ │ are │ ·rost │ .` | 4: `N │ -are │ ·rost │ .` | 4: `N │ -are │ ·rost │ .` | 4: `⟦^⟧ │ ⟦n-⟧are │ ·rost │ .` |
| Nu-i nimic. | 4: `Nu │ -i │ ·nimic │ .` | 4: `⟦^⟧ │ ⟦nu-i⟧ │ ·nimic │ .` | 4: `Nu │ -i │ ·nimic │ .` | 3: `Nu │ -i │ ·nimic.` | 2: `⟦^⟧⟦nu-i⟧ │ ·nimic.` |
| Nu-l mai văd. | 5: `Nu │ -l │ ·mai │ ·văd │ .` | 5: `⟦^⟧ │ ⟦nu-l⟧ │ ·mai │ ·văd │ .` | 5: `Nu │ -l │ ·mai │ ·văd │ .` | 5: `Nu │ -l │ ·mai │ ·văd │ .` | 5: `⟦^⟧ │ ⟦nu-l⟧ │ ·mai │ ·văd │ .` |
| Nu-mi place. | 4: `Nu │ -mi │ ·place │ .` | 4: `⟦^⟧ │ ⟦nu-mi⟧ │ ·place │ .` | 4: `Nu │ -mi │ ·place │ .` | 3: `Nu │ -mi │ ·place.` | 3: `⟦^⟧ │ ⟦nu-mi⟧ │ ·place.` |
| Nu-ți face griji. | 5: `Nu │ -ţi │ ·face │ ·griji │ .` | 5: `⟦^⟧ │ ⟦nu-ți⟧ │ ·face │ ·griji │ .` | 5: `Nu │ -ţi │ ·face │ ·griji │ .` | 5: `Nu │ -ți │ ·face │ ·griji │ .` | 5: `⟦^⟧ │ ⟦nu-ți⟧ │ ·face │ ·griji │ .` |
| Nu-s acasă. | 4: `Nu │ -s │ ·acasă │ .` | 4: `⟦^⟧ │ ⟦nu-s⟧ │ ·acasă │ .` | 4: `Nu │ -s │ ·acasă │ .` | 4: `Nu │ -s │ ·acasă │ .` | 4: `⟦^⟧ │ ⟦nu-s⟧ │ ·acasă │ .` |
| N-o să meargă. | 5: `N │ -o │ ·să │ ·meargă │ .` | 5: `⟦^⟧ │ ⟦n-o⟧ │ ·să │ ·meargă │ .` | 5: `N │ -o │ ·să │ ·meargă │ .` | 4: `N │ -o │ ·să·meargă │ .` | 4: `⟦^⟧ │ ⟦n-o⟧ │ ·să·meargă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| M-aș bucura. | 4: `M │ -aş │ ·bucura │ .` | 4: `⟦^⟧ │ ⟦m-aș⟧ │ ·bucura │ .` | 4: `M │ -aş │ ·bucura │ .` | 4: `M │ -aș │ ·bucura │ .` | 4: `⟦^⟧ │ ⟦m-aș⟧ │ ·bucura │ .` |
| L-aș întreba. | 4: `L │ -aş │ ·întreba │ .` | 4: `⟦^⟧ │ ⟦l-aș⟧ │ ·întreba │ .` | 4: `L │ -aş │ ·întreba │ .` | 4: `L │ -aș │ ·întreba │ .` | 4: `⟦^⟧ │ ⟦l-aș⟧ │ ·întreba │ .` |
| S-ar putea. | 4: `S │ -ar │ ·putea │ .` | 4: `⟦^⟧ │ ⟦s-ar⟧ │ ·putea │ .` | 4: `S │ -ar │ ·putea │ .` | 3: `S │ -ar·putea │ .` | 3: `⟦^⟧ │ ⟦s-ar⟧·putea │ .` |
| I-ar plăcea. | 4: `I │ -ar │ ·plăcea │ .` | 4: `⟦^⟧ │ ⟦i-ar⟧ │ ·plăcea │ .` | 4: `I │ -ar │ ·plăcea │ .` | 4: `I │ -ar │ ·plăcea │ .` | 4: `⟦^⟧ │ ⟦i-ar⟧ │ ·plăcea │ .` |
| Ne-am duce dacă am putea. | 7: `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` | 7: `⟦^⟧ │ ⟦ne-am⟧ │ ·duce │ ·dacă │ ·am │ ·putea │ .` | 7: `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` | 5: `Ne-am │ ·duce │ ·dacă │ ·am·putea │ .` | 5: `⟦^⟧⟦ne-am⟧ │ ·duce │ ·dacă │ ·am·putea │ .` |
| V-ați supăra? | 5: `V │ -aţi │ ·supă │ ra │ ?` | 5: `⟦^⟧ │ ⟦v-ați⟧ │ ·supă │ ra │ ?` | 4: `V │ -aţi │ ·supăra │ ?` | 5: `V │ -ați │ ·supă │ ra │ ?` | 5: `⟦^⟧ │ ⟦v-ați⟧ │ ·supă │ ra │ ?` |
| Să-mi spui tot. | 5: `Să │ -mi │ ·spui │ ·tot │ .` | 5: `⟦^⟧ │ ⟦să-mi⟧ │ ·spui │ ·tot │ .` | 5: `Să │ -mi │ ·spui │ ·tot │ .` | 5: `Să │ -mi │ ·spui │ ·tot │ .` | 5: `⟦^⟧ │ ⟦să-mi⟧ │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 6: `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` | 6: `⟦^⟧ │ ⟦să-ți⟧ │ ·fie │ ·de │ ·bine │ .` | 6: `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` | 5: `Să │ -ți │ ·fie │ ·de │ ·bine.` | 5: `⟦^⟧ │ ⟦să-ți⟧ │ ·fie │ ·de │ ·bine.` |
| Să-i spunem. | 4: `Să │ -i │ ·spunem │ .` | 4: `⟦^⟧ │ ⟦să-i⟧ │ ·spunem │ .` | 4: `Să │ -i │ ·spunem │ .` | 4: `Să │ -i │ ·spunem │ .` | 4: `⟦^⟧ │ ⟦să-i⟧ │ ·spunem │ .` |
| Să-l chemăm. | 6: `Să │ -l │ ·che │ mă │ m │ .` | 6: `⟦^⟧ │ ⟦să-l⟧ │ ·che │ mă │ m │ .` | 5: `Să │ -l │ ·che │ măm │ .` | 5: `Să │ -l │ ·che │ măm │ .` | 5: `⟦^⟧ │ ⟦să-l⟧ │ ·che │ măm │ .` |
| Să-și facă temele. | 5: `Să │ -şi │ ·facă │ ·temele │ .` | 5: `⟦^⟧ │ ⟦să-și⟧ │ ·facă │ ·temele │ .` | 5: `Să │ -şi │ ·facă │ ·temele │ .` | 5: `Să │ -și │ ·facă │ ·temele │ .` | 4: `⟦^⟧ │ ⟦să-și⟧·facă │ ·temele │ .` |
| O să-l sun. | 5: `O │ ·să │ -l │ ·sun │ .` | 4: `O │ ⟦să-l⟧ │ ·sun │ .` | 5: `O │ ·să │ -l │ ·sun │ .` | 4: `O │ ·să-l │ ·sun │ .` | 4: `O │ ⟦să-l⟧ │ ·sun │ .` |
| Am să-ți scriu. | 5: `Am │ ·să │ -ţi │ ·scriu │ .` | 4: `Am │ ⟦să-ți⟧ │ ·scriu │ .` | 5: `Am │ ·să │ -ţi │ ·scriu │ .` | 4: `Am │ ·să-ți │ ·scriu │ .` | 4: `Am │ ⟦să-ți⟧ │ ·scriu │ .` |
| Hai s-o facem! | 5: `Hai │ ·s │ -o │ ·facem │ !` | 4: `Hai │ ⟦s-o⟧ │ ·facem │ !` | 5: `Hai │ ·s │ -o │ ·facem │ !` | 4: `Hai │ ·s-o │ ·facem │ !` | 4: `Hai │ ⟦s-o⟧ │ ·facem │ !` |
| Ar fi bine s-o știi. | 7: `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` | 6: `Ar │ ·fi │ ·bine │ ⟦s-o⟧ │ ·știi │ .` | 7: `Ar │ ·fi │ ·bine │ ·s │ -o │ ·ştii │ .` | 6: `Ar │ ·fi │ ·bine │ ·s-o │ ·știi │ .` | 6: `Ar │ ·fi │ ·bine │ ⟦s-o⟧ │ ·știi │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| Într-un an. | 4: `Într │ -un │ ·an │ .` | 4: `⟦^⟧ │ ⟦într-un⟧ │ ·an │ .` | 4: `Într │ -un │ ·an │ .` | 2: `Într-un │ ·an.` | 2: `⟦^⟧⟦într-un⟧ │ ·an.` |
| Dintr-o dată. | 4: `Dintr │ -o │ ·dată │ .` | 4: `⟦^⟧ │ ⟦dintr-o⟧ │ ·dată │ .` | 4: `Dintr │ -o │ ·dată │ .` | 4: `Dintr │ -o │ ·dată │ .` | 4: `⟦^⟧ │ ⟦dintr-o⟧ │ ·dată │ .` |
| Printr-un miracol. | 5: `Prin │ tr │ -un │ ·miracol │ .` | 4: `⟦^⟧ │ ⟦printr-un⟧ │ ·miracol │ .` | 4: `Printr │ -un │ ·miracol │ .` | 4: `Printr │ -un │ ·miracol │ .` | 4: `⟦^⟧ │ ⟦printr-un⟧ │ ·miracol │ .` |
| Printr-o fereastră. | 5: `Prin │ tr │ -o │ ·fereastră │ .` | 4: `⟦^⟧ │ ⟦printr-o⟧ │ ·fereastră │ .` | 4: `Printr │ -o │ ·fereastră │ .` | 4: `Printr │ -o │ ·fereastră │ .` | 4: `⟦^⟧ │ ⟦printr-o⟧ │ ·fereastră │ .` |
| Dintr-un motiv. | 4: `Dintr │ -un │ ·motiv │ .` | 4: `⟦^⟧ │ ⟦dintr-un⟧ │ ·motiv │ .` | 4: `Dintr │ -un │ ·motiv │ .` | 4: `Dintr │ -un │ ·motiv │ .` | 4: `⟦^⟧ │ ⟦dintr-un⟧ │ ·motiv │ .` |
| De-a lungul râului. | 5: `De │ -a │ ·lungul │ ·râului │ .` | 5: `⟦^⟧ │ ⟦de-a⟧ │ ·lungul │ ·râului │ .` | 5: `De │ -a │ ·lungul │ ·râului │ .` | 3: `De-a·lungul │ ·râului │ .` | 4: `⟦^⟧ │ ⟦de-a⟧·lungul │ ·râului │ .` |
| Pe-a doua zi. | 5: `Pe │ -a │ ·doua │ ·zi │ .` | 5: `⟦^⟧ │ ⟦pe-a⟧ │ ·doua │ ·zi │ .` | 5: `Pe │ -a │ ·doua │ ·zi │ .` | 4: `Pe │ -a │ ·doua │ ·zi.` | 4: `⟦^⟧ │ ⟦pe-a⟧ │ ·doua │ ·zi.` |
| De-a dreptul. | 4: `De │ -a │ ·dreptul │ .` | 4: `⟦^⟧ │ ⟦de-a⟧ │ ·dreptul │ .` | 4: `De │ -a │ ·dreptul │ .` | 4: `De │ -a │ ·dreptul │ .` | 3: `⟦^⟧ │ ⟦de-a⟧·dreptul │ .` |
| De-un an. | 4: `De │ -un │ ·an │ .` | 4: `⟦^⟧ │ ⟦de-un⟧ │ ·an │ .` | 4: `De │ -un │ ·an │ .` | 3: `De │ -un │ ·an.` | 3: `⟦^⟧ │ ⟦de-un⟧ │ ·an.` |
| Pe-un drum lung. | 5: `Pe │ -un │ ·drum │ ·lung │ .` | 5: `⟦^⟧ │ ⟦pe-un⟧ │ ·drum │ ·lung │ .` | 5: `Pe │ -un │ ·drum │ ·lung │ .` | 5: `Pe │ -un │ ·drum │ ·lung │ .` | 5: `⟦^⟧ │ ⟦pe-un⟧ │ ·drum │ ·lung │ .` |
| Câte-o dată. | 5: `Câ │ te │ -o │ ·dată │ .` | 5: `Câ │ te │ -o │ ·dată │ .` | 4: `Câte │ -o │ ·dată │ .` | 4: `Câte │ -o │ ·dată │ .` | 4: `Câte │ -o │ ·dată │ .` |
| Într-însul. | 4: `Într │ -în │ sul │ .` | 5: `⟦^⟧ │ ⟦într-⟧ │ în │ sul │ .` | 4: `Într │ -în │ sul │ .` | 4: `Într │ -în │ sul │ .` | 5: `⟦^⟧ │ ⟦într-⟧ │ în │ sul │ .` |
| La-nceput a fost cuvântul. | 7: `La │ -n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` | 8: `⟦^⟧ │ ⟦la-⟧ │ n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` | 6: `La │ -nceput │ ·a │ ·fost │ ·cuvântul │ .` | 5: `La │ -nceput │ ·a·fost │ ·cuvântul │ .` | 7: `⟦^⟧ │ ⟦la-⟧ │ n │ ceput │ ·a·fost │ ·cuvântul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| Spune-mi adevărul! | 4: `Spune │ -mi │ ·adevărul │ !` | 4: `Spune │ -mi │ ·adevărul │ !` | 4: `Spune │ -mi │ ·adevărul │ !` | 4: `Spune │ -mi │ ·adevărul │ !` | 4: `Spune │ -mi │ ·adevărul │ !` |
| Dă-mi-l! | 4: `Dă │ -mi │ -l │ !` | 4: `Dă │ -mi │ -l │ !` | 4: `Dă │ -mi │ -l │ !` | 4: `Dă │ -mi │ -l │ !` | 4: `Dă │ -mi │ -l │ !` |
| Adu-mi-o aici. | 6: `A │ du │ -mi │ -o │ ·aici │ .` | 6: `A │ du │ -mi │ -o │ ·aici │ .` | 5: `Adu │ -mi │ -o │ ·aici │ .` | 4: `Adu │ -mi │ -o │ ·aici.` | 4: `Adu │ -mi │ -o │ ·aici.` |
| Du-te acasă! | 4: `Du │ -te │ ·acasă │ !` | 4: `Du │ -te │ ·acasă │ !` | 4: `Du │ -te │ ·acasă │ !` | 4: `Du │ -te │ ·acasă │ !` | 4: `Du │ -te │ ·acasă │ !` |
| Uită-te la mine. | 6: `U │ ită │ -te │ ·la │ ·mine │ .` | 6: `U │ ită │ -te │ ·la │ ·mine │ .` | 6: `U │ ită │ -te │ ·la │ ·mine │ .` | 5: `U │ ită │ -te │ ·la·mine │ .` | 5: `U │ ită │ -te │ ·la·mine │ .` |
| Ia-l cu tine. | 5: `Ia │ -l │ ·cu │ ·tine │ .` | 5: `Ia │ -l │ ·cu │ ·tine │ .` | 5: `Ia │ -l │ ·cu │ ·tine │ .` | 4: `Ia │ -l │ ·cu·tine │ .` | 4: `Ia │ -l │ ·cu·tine │ .` |
| Lasă-mă în pace. | 6: `L │ asă │ -mă │ ·în │ ·pace │ .` | 6: `L │ asă │ -mă │ ·în │ ·pace │ .` | 5: `Lasă │ -mă │ ·în │ ·pace │ .` | 5: `Lasă │ -mă │ ·în │ ·pace │ .` | 5: `Lasă │ -mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 4: `Fă │ -o │ ·acum │ .` | 4: `Fă │ -o │ ·acum │ .` | 4: `Fă │ -o │ ·acum │ .` | 3: `Fă │ -o │ ·acum.` | 3: `Fă │ -o │ ·acum.` |
| Spuneți-mi! | 4: `Spune │ ţi │ -mi │ !` | 4: `Spune │ ți │ -mi │ !` | 4: `Spune │ ţi │ -mi │ !` | 4: `Spune │ ți │ -mi │ !` | 4: `Spune │ ți │ -mi │ !` |
| Dați-mi-le! | 5: `Da │ ţi │ -mi │ -le │ !` | 5: `Da │ ți │ -mi │ -le │ !` | 5: `Da │ ţi │ -mi │ -le │ !` | 5: `Da │ ți │ -mi │ -le │ !` | 5: `Da │ ți │ -mi │ -le │ !` |
| Zi-i ce vrei. | 5: `Zi │ -i │ ·ce │ ·vrei │ .` | 5: `Zi │ -i │ ·ce │ ·vrei │ .` | 5: `Zi │ -i │ ·ce │ ·vrei │ .` | 4: `Zi │ -i │ ·ce·vrei │ .` | 4: `Zi │ -i │ ·ce·vrei │ .` |
| Las-o baltă. | 5: `Las │ -o │ ·bal │ tă │ .` | 5: `Las │ -o │ ·bal │ tă │ .` | 4: `Las │ -o │ ·baltă │ .` | 4: `Las │ -o │ ·bal │ tă.` | 4: `Las │ -o │ ·bal │ tă.` |
| Ajută-ne! | 4: `A │ jută │ -ne │ !` | 4: `Aj │ ută │ -ne │ !` | 4: `A │ jută │ -ne │ !` | 4: `A │ jută │ -ne │ !` | 4: `Aj │ ută │ -ne │ !` |
| Întoarce-te! | 4: `În │ toarce │ -te │ !` | 4: `În │ toarce │ -te │ !` | 4: `În │ toarce │ -te │ !` | 4: `În │ toarce │ -te │ !` | 4: `În │ toarce │ -te │ !` |
| Gândește-te bine. | 5: `G │ ândeşte │ -te │ ·bine │ .` | 5: `G │ ândește │ -te │ ·bine │ .` | 5: `G │ ândeşte │ -te │ ·bine │ .` | 4: `G │ ândește │ -te │ ·bine.` | 4: `G │ ândește │ -te │ ·bine.` |
| Spunându-mi asta, a plecat. | 9: `S │ pun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` | 9: `S │ pun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` | 8: `Spun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` | 7: `Spun │ ându │ -mi │ ·asta │ ,·a │ ·plecat │ .` | 7: `Spun │ ându │ -mi │ ·asta │ ,·a │ ·plecat │ .` |
| Făcându-se seară. | 5: `Fă │ cându │ -se │ ·seară │ .` | 5: `Fă │ cându │ -se │ ·seară │ .` | 5: `Fă │ cându │ -se │ ·seară │ .` | 5: `Fă │ cându │ -se │ ·seară │ .` | 5: `Fă │ cându │ -se │ ·seară │ .` |
| Dându-și seama de greșeală. | 7: `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` | 7: `D │ ându │ -și │ ·seama │ ·de │ ·greșeală │ .` | 7: `D │ ându │ -şi │ ·seama │ ·de │ ·greşeală │ .` | 5: `D │ ându-și │ ·seama·de │ ·greșeală │ .` | 5: `D │ ându-și │ ·seama·de │ ·greșeală │ .` |
| Fără a-l întreba. | 5: `Fără │ ·a │ -l │ ·întreba │ .` | 4: `Fără │ ⟦a-l⟧ │ ·întreba │ .` | 5: `Fără │ ·a │ -l │ ·întreba │ .` | 5: `Fără │ ·a │ -l │ ·întreba │ .` | 4: `Fără │ ⟦a-l⟧ │ ·întreba │ .` |
| Înainte de a-și da seama. | 7: `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` | 6: `Înainte │ ·de │ ⟦a-și⟧ │ ·da │ ·seama │ .` | 7: `Înainte │ ·de │ ·a │ -şi │ ·da │ ·seama │ .` | 4: `Înainte │ ·de·a-și │ ·da·seama │ .` | 4: `Înainte │ ·de⟦a-și⟧ │ ·da·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| Dusu-s-a. | 6: `D │ us │ u │ -s │ -a │ .` | 6: `D │ us │ u │ -s │ -a │ .` | 5: `Dus │ u │ -s │ -a │ .` | 5: `Dus │ u │ -s │ -a │ .` | 5: `Dus │ u │ -s │ -a │ .` |
| Văzutu-l-am. | 6: `Vă │ zut │ u │ -l │ -am │ .` | 6: `Vă │ zut │ u │ -l │ -am │ .` | 6: `Vă │ zut │ u │ -l │ -am │ .` | 6: `Vă │ zut │ u │ -l │ -am │ .` | 6: `Vă │ zut │ u │ -l │ -am │ .` |
| Fost-a odată ca niciodată. | 7: `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` | 7: `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` | 6: `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` | 6: `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` | 6: `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| Inima-mi bate. | 4: `Inima │ -mi │ ·bate │ .` | 4: `Inima │ -mi │ ·bate │ .` | 4: `Inima │ -mi │ ·bate │ .` | 4: `Inima │ -mi │ ·bate │ .` | 4: `Inima │ -mi │ ·bate │ .` |
| Mama-ți spune. | 4: `Mama │ -ţi │ ·spune │ .` | 4: `Mama │ -ți │ ·spune │ .` | 4: `Mama │ -ţi │ ·spune │ .` | 4: `Mama │ -ți │ ·spune │ .` | 4: `Mama │ -ți │ ·spune │ .` |
| Casa-i mare. | 4: `Casa │ -i │ ·mare │ .` | 4: `Casa │ -i │ ·mare │ .` | 4: `Casa │ -i │ ·mare │ .` | 3: `Casa │ -i │ ·mare.` | 3: `Casa │ -i │ ·mare.` |
| Uite-l! | 3: `Uite │ -l │ !` | 3: `Uite │ -l │ !` | 3: `Uite │ -l │ !` | 3: `Uite │ -l │ !` | 3: `Uite │ -l │ !` |
| Iată-l! | 3: `Iată │ -l │ !` | 3: `Iată │ -l │ !` | 3: `Iată │ -l │ !` | 3: `Iată │ -l │ !` | 3: `Iată │ -l │ !` |
| Iat-o! | 4: `I │ at │ -o │ !` | 4: `I │ at │ -o │ !` | 4: `I │ at │ -o │ !` | 4: `I │ at │ -o │ !` | 4: `I │ at │ -o │ !` |
| Adu-ți aminte. | 5: `A │ du │ -ţi │ ·aminte │ .` | 5: `A │ du │ -ți │ ·aminte │ .` | 4: `Adu │ -ţi │ ·aminte │ .` | 4: `Adu │ -ți │ ·aminte │ .` | 4: `Adu │ -ți │ ·aminte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| C-am zis eu. | 5: `C │ -am │ ·zis │ ·eu │ .` | 5: `⟦^⟧ │ ⟦c-am⟧ │ ·zis │ ·eu │ .` | 5: `C │ -am │ ·zis │ ·eu │ .` | 4: `C │ -am │ ·zis │ ·eu.` | 4: `⟦^⟧ │ ⟦c-am⟧ │ ·zis │ ·eu.` |
| C-o să plouă. | 6: `C │ -o │ ·să │ ·pl │ ouă │ .` | 6: `⟦^⟧ │ ⟦c-o⟧ │ ·să │ ·pl │ ouă │ .` | 5: `C │ -o │ ·să │ ·plouă │ .` | 5: `C │ -o │ ·să │ ·plouă │ .` | 5: `⟦^⟧ │ ⟦c-o⟧ │ ·să │ ·plouă │ .` |
| Că-i frig. | 4: `Că │ -i │ ·frig │ .` | 4: `⟦^⟧ │ ⟦că-i⟧ │ ·frig │ .` | 4: `Că │ -i │ ·frig │ .` | 4: `Că │ -i │ ·frig │ .` | 4: `⟦^⟧ │ ⟦că-i⟧ │ ·frig │ .` |
| De-aia am venit. | 5: `De │ -aia │ ·am │ ·venit │ .` | 5: `⟦^⟧ │ ⟦de-aia⟧ │ ·am │ ·venit │ .` | 5: `De │ -aia │ ·am │ ·venit │ .` | 5: `De │ -aia │ ·am │ ·venit │ .` | 5: `⟦^⟧ │ ⟦de-aia⟧ │ ·am │ ·venit │ .` |
| D-aia. | 3: `D │ -aia │ .` | 3: `⟦^⟧ │ ⟦d-aia⟧ │ .` | 3: `D │ -aia │ .` | 3: `D │ -aia │ .` | 3: `⟦^⟧ │ ⟦d-aia⟧ │ .` |
| De-acum înainte. | 4: `De │ -acum │ ·înainte │ .` | 4: `⟦^⟧ │ ⟦de-acum⟧ │ ·înainte │ .` | 4: `De │ -acum │ ·înainte │ .` | 4: `De │ -acum │ ·înainte │ .` | 4: `⟦^⟧ │ ⟦de-acum⟧ │ ·înainte │ .` |
| Pe-acolo. | 3: `Pe │ -acolo │ .` | 3: `⟦^⟧ │ ⟦pe-acolo⟧ │ .` | 3: `Pe │ -acolo │ .` | 3: `Pe │ -acolo │ .` | 3: `⟦^⟧ │ ⟦pe-acolo⟧ │ .` |
| P-aici. | 3: `P │ -aici │ .` | 3: `⟦^⟧ │ ⟦p-aici⟧ │ .` | 3: `P │ -aici │ .` | 3: `P │ -aici │ .` | 3: `⟦^⟧ │ ⟦p-aici⟧ │ .` |
| Ca-n povești. | 4: `Ca │ -n │ ·poveşti │ .` | 4: `⟦^⟧ │ ⟦ca-n⟧ │ ·povești │ .` | 4: `Ca │ -n │ ·poveşti │ .` | 4: `Ca │ -n │ ·povești │ .` | 4: `⟦^⟧ │ ⟦ca-n⟧ │ ·povești │ .` |
| Pân-acum. | 4: `P │ ân │ -acum │ .` | 3: `⟦^⟧ │ ⟦pân-acum⟧ │ .` | 4: `P │ ân │ -acum │ .` | 4: `P │ ân │ -acum │ .` | 3: `⟦^⟧ │ ⟦pân-acum⟧ │ .` |
| Mi-e foame. | 4: `Mi │ -e │ ·foame │ .` | 4: `⟦^⟧ │ ⟦mi-e⟧ │ ·foame │ .` | 4: `Mi │ -e │ ·foame │ .` | 4: `Mi │ -e │ ·foame │ .` | 3: `⟦^⟧⟦mi-e⟧ │ ·foame │ .` |
| Ți-e dor de casă? | 6: `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` | 6: `⟦^⟧ │ ⟦ți-e⟧ │ ·dor │ ·de │ ·casă │ ?` | 6: `Ţi │ -e │ ·dor │ ·de │ ·casă │ ?` | 5: `Ți │ -e │ ·dor │ ·de·casă │ ?` | 5: `⟦^⟧ │ ⟦ți-e⟧ │ ·dor │ ·de·casă │ ?` |
| Care-i problema? | 4: `Care │ -i │ ·problema │ ?` | 4: `⟦^⟧ │ ⟦care-i⟧ │ ·problema │ ?` | 4: `Care │ -i │ ·problema │ ?` | 4: `Care │ -i │ ·problema │ ?` | 4: `⟦^⟧ │ ⟦care-i⟧ │ ·problema │ ?` |
| Ce-i asta? | 4: `Ce │ -i │ ·asta │ ?` | 4: `⟦^⟧ │ ⟦ce-i⟧ │ ·asta │ ?` | 4: `Ce │ -i │ ·asta │ ?` | 3: `Ce │ -i │ ·asta?` | 3: `⟦^⟧ │ ⟦ce-i⟧ │ ·asta?` |
| Cine-a fost? | 4: `Cine │ -a │ ·fost │ ?` | 4: `⟦^⟧ │ ⟦cine-a⟧ │ ·fost │ ?` | 4: `Cine │ -a │ ·fost │ ?` | 3: `Cine │ -a·fost │ ?` | 4: `⟦^⟧ │ ⟦cine-a⟧ │ ·fost │ ?` |
| Unde-ai fost? | 4: `Unde │ -ai │ ·fost │ ?` | 4: `⟦^⟧ │ ⟦unde-ai⟧ │ ·fost │ ?` | 4: `Unde │ -ai │ ·fost │ ?` | 4: `Unde │ -ai │ ·fost │ ?` | 4: `⟦^⟧ │ ⟦unde-ai⟧ │ ·fost │ ?` |
| Cum ți-a mers? | 5: `Cum │ ·ţi │ -a │ ·mers │ ?` | 4: `Cum │ ⟦ți-a⟧ │ ·mers │ ?` | 5: `Cum │ ·ţi │ -a │ ·mers │ ?` | 4: `Cum │ ·ți-a │ ·mers │ ?` | 4: `Cum │ ⟦ți-a⟧ │ ·mers │ ?` |
| Când l-ai văzut? | 5: `Când │ ·l │ -ai │ ·văzut │ ?` | 4: `Când │ ⟦l-ai⟧ │ ·văzut │ ?` | 5: `Când │ ·l │ -ai │ ·văzut │ ?` | 4: `Când │ ·l-ai │ ·văzut │ ?` | 4: `Când │ ⟦l-ai⟧ │ ·văzut │ ?` |
| Mi-s dragi. | 4: `Mi │ -s │ ·dragi │ .` | 4: `⟦^⟧ │ ⟦mi-s⟧ │ ·dragi │ .` | 4: `Mi │ -s │ ·dragi │ .` | 4: `Mi │ -s │ ·dragi │ .` | 4: `⟦^⟧ │ ⟦mi-s⟧ │ ·dragi │ .` |
| Nu-i așa? | 4: `Nu │ -i │ ·aşa │ ?` | 4: `⟦^⟧ │ ⟦nu-i⟧ │ ·așa │ ?` | 4: `Nu │ -i │ ·aşa │ ?` | 4: `Nu │ -i │ ·așa │ ?` | 3: `⟦^⟧⟦nu-i⟧ │ ·așa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| S-A DUS ACASĂ. | 8: `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` | 8: `⟦^^⟧ │ ⟦s-a⟧ │ ·D │ US │ ·AC │ AS │ Ă │ .` | 8: `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` | 8: `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` | 8: `⟦^^⟧ │ ⟦s-a⟧ │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| ÎNTR-O ZI. | 6: `Î │ NT │ R │ -O │ ·ZI │ .` | 4: `⟦^^⟧ │ ⟦într-o⟧ │ ·ZI │ .` | 6: `Î │ NT │ R │ -O │ ·ZI │ .` | 6: `Î │ NT │ R │ -O │ ·ZI │ .` | 4: `⟦^^⟧ │ ⟦într-o⟧ │ ·ZI │ .` |
| s-a dus. | 4: `s │ -a │ ·dus │ .` | 3: `⟦s-a⟧ │ ·dus │ .` | 4: `s │ -a │ ·dus │ .` | 3: `s-a │ ·dus │ .` | 2: `⟦s-a⟧·dus │ .` |
| Sa-mi spui. | 4: `Sa │ -mi │ ·spui │ .` | 5: `⟦^⟧ │ ⟦~⟧ │ ⟦să-mi⟧ │ ·spui │ .` | 4: `Sa │ -mi │ ·spui │ .` | 4: `Sa │ -mi │ ·spui │ .` | 4: `⟦^⟧ │ ⟦~⟧⟦să-mi⟧ │ ·spui │ .` |
| Si-a luat haina. | 5: `Si │ -a │ ·luat │ ·haina │ .` | 6: `⟦^⟧ │ ⟦~⟧ │ ⟦și-a⟧ │ ·luat │ ·haina │ .` | 5: `Si │ -a │ ·luat │ ·haina │ .` | 5: `Si │ -a │ ·luat │ ·haina │ .` | 5: `⟦^⟧ │ ⟦~⟧⟦și-a⟧ │ ·luat │ ·haina │ .` |
| Intr-o zi. | 4: `Intr │ -o │ ·zi │ .` | 5: `⟦^⟧ │ ⟦~⟧ │ ⟦într-o⟧ │ ·zi │ .` | 4: `Intr │ -o │ ·zi │ .` | 2: `Intr-o │ ·zi.` | 2: `⟦^⟧⟦~⟧⟦într-o⟧ │ ·zi.` |
| Da-mi-l! | 4: `Da │ -mi │ -l │ !` | 4: `Da │ -mi │ -l │ !` | 4: `Da │ -mi │ -l │ !` | 4: `Da │ -mi │ -l │ !` | 4: `Da │ -mi │ -l │ !` |
| Dandu-i-le. | 5: `D │ andu │ -i │ -le │ .` | 5: `D │ andu │ -i │ -le │ .` | 5: `D │ andu │ -i │ -le │ .` | 4: `D │ andu-i │ -le │ .` | 4: `D │ andu-i │ -le │ .` |
| Sa-si ia haina. | 5: `Sa │ -si │ ·ia │ ·haina │ .` | 6: `⟦^⟧ │ ⟦~⟧ │ ⟦să-și⟧ │ ·ia │ ·haina │ .` | 5: `Sa │ -si │ ·ia │ ·haina │ .` | 5: `Sa │ -si │ ·ia │ ·haina │ .` | 5: `⟦^⟧ │ ⟦~⟧⟦să-și⟧ │ ·ia │ ·haina │ .` |
| S–a dus. | 4: `S │ –a │ ·dus │ .` | 5: `⟦^⟧ │ ⟦–⟧ │ ⟦s-a⟧ │ ·dus │ .` | 4: `S │ –a │ ·dus │ .` | 4: `S │ –a │ ·dus │ .` | 4: `⟦^⟧ │ ⟦–⟧ │ ⟦s-a⟧·dus │ .` |
| S‑a dus. | 5: `S │ ‑ │ a │ ·dus │ .` | 5: `⟦^⟧ │ ⟦‑⟧ │ ⟦s-a⟧ │ ·dus │ .` | 4: `S │ ‑a │ ·dus │ .` | 4: `S │ ‑a │ ·dus │ .` | 4: `⟦^⟧ │ ⟦‑⟧ │ ⟦s-a⟧·dus │ .` |
| S - a dus. | 5: `S │ ·- │ ·a │ ·dus │ .` | 5: `S │ ·- │ ·a │ ·dus │ .` | 5: `S │ ·- │ ·a │ ·dus │ .` | 4: `S │ ·-·a │ ·dus │ .` | 4: `S │ ·-·a │ ·dus │ .` |
| Sa dus acasă. | 4: `Sa │ ·dus │ ·acasă │ .` | 4: `Sa │ ·dus │ ·acasă │ .` | 4: `Sa │ ·dus │ ·acasă │ .` | 4: `Sa │ ·dus │ ·acasă │ .` | 4: `Sa │ ·dus │ ·acasă │ .` |
| S'a dus. | 4: `S │ 'a │ ·dus │ .` | 5: `⟦^⟧ │ ⟦'⟧ │ ⟦s-a⟧ │ ·dus │ .` | 4: `S │ 'a │ ·dus │ .` | 4: `S │ 'a │ ·dus │ .` | 4: `⟦^⟧ │ ⟦'⟧ │ ⟦s-a⟧·dus │ .` |
| Într'o zi. | 4: `Într │ 'o │ ·zi │ .` | 5: `⟦^⟧ │ ⟦'⟧ │ ⟦într-o⟧ │ ·zi │ .` | 4: `Într │ 'o │ ·zi │ .` | 3: `Într │ 'o │ ·zi.` | 4: `⟦^⟧ │ ⟦'⟧ │ ⟦într-o⟧ │ ·zi.` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| Ia cartea. I-a dat cartea. | 8: `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` | 8: `Ia │ ·cartea │ . │ ⟦^⟧ │ ⟦i-a⟧ │ ·dat │ ·cartea │ .` | 8: `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` | 7: `Ia │ ·cartea │ .·I │ -a │ ·dat │ ·cartea │ .` | 6: `Ia │ ·cartea │ .⟦^⟧ │ ⟦i-a⟧·dat │ ·cartea │ .` |
| Casa sa. S-a dus acasă. | 8: `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` | 8: `Casa │ ·sa │ . │ ⟦^⟧ │ ⟦s-a⟧ │ ·dus │ ·acasă │ .` | 8: `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` | 6: `Casa │ ·sa │ .·S-a │ ·dus │ ·acasă │ .` | 6: `Casa │ ·sa │ .⟦^⟧⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| Merg la mare. L-a văzut. | 8: `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` | 8: `Merg │ ·la │ ·mare │ . │ ⟦^⟧ │ ⟦l-a⟧ │ ·văzut │ .` | 8: `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` | 6: `Merg │ ·la·mare │ .·L │ -a │ ·văzut │ .` | 6: `Merg │ ·la·mare │ .⟦^⟧ │ ⟦l-a⟧ │ ·văzut │ .` |
| Mama. M-am dus. | 6: `Mama │ . │ ·M │ -am │ ·dus │ .` | 6: `Mama │ . │ ⟦^⟧ │ ⟦m-am⟧ │ ·dus │ .` | 6: `Mama │ . │ ·M │ -am │ ·dus │ .` | 4: `Mama │ .·M-am │ ·dus │ .` | 4: `Mama │ .⟦^⟧⟦m-am⟧ │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 7: `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` | 7: `Nea │ ·Ion │ . │ ⟦^⟧ │ ⟦ne-a⟧ │ ·sunat │ .` | 7: `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` | 6: `Nea │ ·Ion │ .·Ne │ -a │ ·sunat │ .` | 6: `Nea │ ·Ion │ .⟦^⟧ │ ⟦ne-a⟧ │ ·sunat │ .` |
| Vă rog. V-a sunat cineva. | 8: `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` | 8: `Vă │ ·rog │ . │ ⟦^⟧ │ ⟦v-a⟧ │ ·sunat │ ·cineva │ .` | 8: `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` | 7: `Vă │ ·rog │ .·V │ -a │ ·sunat │ ·cineva │ .` | 7: `Vă │ ·rog │ .⟦^⟧ │ ⟦v-a⟧ │ ·sunat │ ·cineva │ .` |
| Sau poate. S-au dus. | 7: `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` | 7: `Sau │ ·poate │ . │ ⟦^⟧ │ ⟦s-au⟧ │ ·dus │ .` | 7: `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` | 5: `Sau │ ·poate │ .·S-au │ ·dus │ .` | 5: `Sau │ ·poate │ .⟦^⟧⟦s-au⟧ │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 7: `Cea │ i │ . │ ·Ce │ -ai │ ·făcut │ ?` | 7: `Cea │ i │ . │ ⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` | 6: `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` | 5: `Ceai │ .·Ce │ -ai │ ·făcut │ ?` | 5: `Ceai │ .⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 7: `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` | 7: `Mai │ ·vino │ . │ ⟦^⟧ │ ⟦m-ai⟧ │ ·uitat │ ?` | 7: `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` | 6: `Mai │ ·vino │ .·M │ -ai │ ·uitat │ ?` | 6: `Mai │ ·vino │ .⟦^⟧ │ ⟦m-ai⟧ │ ·uitat │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| nord-est | 3: `n │ ord │ -est` | 3: `n │ ord │ -est` | 2: `nord │ -est` | 2: `nord │ -est` | 2: `nord │ -est` |
| Cluj-Napoca | 3: `C │ luj │ -Napoca` | 3: `C │ luj │ -Napoca` | 2: `Cluj │ -Napoca` | 2: `Cluj │ -Napoca` | 2: `Cluj │ -Napoca` |
| a II-a oară | 4: `a │ ·II │ -a │ ·oară` | 4: `a │ ·II │ -a │ ·oară` | 4: `a │ ·II │ -a │ ·oară` | 3: `a │ ·II-a │ ·oară` | 3: `a │ ·II-a │ ·oară` |
| prim-ministru | 2: `prim │ -ministru` | 2: `prim │ -ministru` | 2: `prim │ -ministru` | 2: `prim │ -ministru` | 2: `prim │ -ministru` |
| după-amiază | 3: `după │ -am │ iază` | 3: `după │ -am │ iază` | 2: `după │ -amiază` | 2: `după │ -amiază` | 2: `după │ -amiază` |
| bună-dimineața | 6: `b │ ună │ - │ dim │ inea │ ţa` | 6: `b │ ună │ - │ dim │ inea │ ța` | 3: `bună │ -dim │ ineaţa` | 3: `bună │ -dim │ ineața` | 3: `bună │ -dim │ ineața` |
| floarea-soarelui | 5: `flo │ area │ -s │ oare │ lui` | 5: `flo │ area │ -s │ oare │ lui` | 2: `floarea │ -soarelui` | 3: `flo │ area │ -soarelui` | 3: `flo │ area │ -soarelui` |
| e-mail | 2: `e │ -mail` | 2: `e │ -mail` | 2: `e │ -mail` | 2: `e │ -mail` | 2: `e │ -mail` |
| ex-ministru | 2: `ex │ -ministru` | 2: `ex │ -ministru` | 2: `ex │ -ministru` | 2: `ex │ -ministru` | 2: `ex │ -ministru` |
| Coca-Cola | 3: `C │ oca │ -Cola` | 3: `C │ oca │ -Cola` | 2: `Coca │ -Cola` | 2: `Coca │ -Cola` | 2: `Coca │ -Cola` |
| rămas-bun | 4: `ră │ mas │ - │ bun` | 4: `ră │ mas │ - │ bun` | 3: `ră │ mas │ -bun` | 3: `ră │ mas │ -bun` | 3: `ră │ mas │ -bun` |
| câine-lup | 4: `câ │ ine │ -l │ up` | 4: `câ │ ine │ -l │ up` | 4: `câ │ ine │ -l │ up` | 4: `câ │ ine │ -l │ up` | 4: `câ │ ine │ -l │ up` |
| sud-vest | 2: `sud │ -vest` | 2: `sud │ -vest` | 2: `sud │ -vest` | 2: `sud │ -vest` | 2: `sud │ -vest` |
| anti-COVID | 4: `anti │ - │ CO │ VID` | 4: `anti │ - │ CO │ VID` | 3: `anti │ -CO │ VID` | 3: `anti │ -CO │ VID` | 3: `anti │ -CO │ VID` |
| la-la-la | 3: `la │ -la │ -la` | 3: `la │ -la │ -la` | 3: `la │ -la │ -la` | 3: `la │ -la │ -la` | 3: `la │ -la │ -la` |

## Clitic-dense sentences

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 14: `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` | 11: `Nu │ ⟦mi-a⟧ │ ·spus │ ·nimeni │ ·că │ ⟦s-a⟧ │ ·mutat │ ⟦într-un⟧ │ ·alt │ ·oraș │ .` | 14: `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` | 9: `Nu │ ·mi-a·spus │ ·nimeni │ ·că │ ·s-a·mutat │ ·într-un │ ·alt │ ·oraș │ .` | 9: `Nu │ ⟦mi-a⟧·spus │ ·nimeni │ ·că │ ⟦s-a⟧·mutat │ ⟦într-un⟧ │ ·alt │ ·oraș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 15: `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` | 13: `Dacă │ ⟦l-aș⟧ │ ·fi │ ·știut │ , │ ⟦i-aș⟧ │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` | 15: `Dacă │ ·l │ -aş │ ·fi │ ·ştiut │ , │ ·i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` | 10: `Dacă │ ·l │ -aș·fi │ ·știut │ ,·i │ -aș·fi │ ·spus │ ·să·nu·se │ ·ducă │ .` | 11: `Dacă │ ⟦l-aș⟧ │ ·fi │ ·știut │ , │ ⟦i-aș⟧ │ ·fi │ ·spus │ ·să·nu·se │ ·ducă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 17: `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` | 14: `⟦^⟧ │ ⟦mi-a⟧ │ ·zis │ ⟦c-o⟧ │ ·să │ ⟦mi-l⟧ │ ·aducă │ ·mâine │ , │ ·dar │ ⟦n-a⟧ │ ·mai │ ·venit │ .` | 17: `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` | 12: `Mi-a │ ·zis │ ·c-o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ ,·dar │ ·n-a·mai │ ·venit │ .` | 11: `⟦^⟧ │ ⟦mi-a⟧·zis │ ⟦c-o⟧ │ ·să │ ⟦mi-l⟧ │ ·aducă │ ·mâine │ ,·dar │ ⟦n-a⟧·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 16: `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` | 14: `D │ ându │ -și │ ·seama │ ·că │ ⟦n-⟧ │ are │ ·timp │ , │ ⟦s-a⟧ │ ·grăbit │ ⟦să-i⟧ │ ·scrie │ .` | 16: `D │ ându │ -şi │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` | 11: `D │ ându-și │ ·seama │ ·că │ ·n-are │ ·timp │ ,·s-a │ ·grăbit │ ·să-i │ ·scrie │ .` | 11: `D │ ându-și │ ·seama │ ·că │ ⟦n-⟧are │ ·timp │ ,⟦s-a⟧ │ ·grăbit │ ⟦să-i⟧ │ ·scrie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 12: `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` | 10: `Spune │ -mi │ ⟦ce-ai⟧ │ ·făcut │ ·și │ ⟦nu-ți⟧ │ ·mai │ ·face │ ·griji │ .` | 12: `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` | 11: `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·și·nu │ -ți │ ·mai │ ·face │ ·griji │ .` | 10: `Spune │ -mi │ ⟦ce-ai⟧ │ ·făcut │ ·și │ ⟦nu-ți⟧ │ ·mai │ ·face │ ·griji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 11: `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` | 10: `⟦^⟧ │ ⟦de-a⟧ │ ·lungul │ ·anilor │ , │ ⟦și-au⟧ │ ·construit │ ·singuri │ ·casa │ .` | 11: `De │ -a │ ·lungul │ ·anilor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` | 8: `De-a·lungul │ ·anilor │ ,·și │ -au │ ·construit │ ·singuri │ ·casa │ .` | 8: `⟦^⟧ │ ⟦de-a⟧·lungul·anilor │ , │ ⟦și-au⟧ │ ·construit │ ·singuri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 14: `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` | 13: `⟦^⟧ │ ⟦te-am⟧ │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ⟦n-am⟧ │ ·reușit │ ·să │ ·te │ ·găsesc │ .` | 14: `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` | 10: `Te │ -am │ ·căutat │ ·peste·tot │ ,·dar │ ·n-am │ ·reușit │ ·să·te │ ·găsesc │ .` | 10: `⟦^⟧ │ ⟦te-am⟧ │ ·căutat │ ·peste·tot │ ,·dar │ ⟦n-am⟧ │ ·reușit │ ·să·te │ ·găsesc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 15: `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` | 14: `Ia │ -l │ ·de │ ·mână │ ·și │ ·du │ -l │ ·acasă │ , │ ·că │ ⟦s-a⟧ │ ·făcut │ ·târziu │ .` | 15: `Ia │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` | 11: `Ia │ -l │ ·de·mână │ ·și │ ·du │ -l │ ·acasă │ ,·că │ ·s-a·făcut │ ·târziu │ .` | 11: `Ia │ -l │ ·de·mână │ ·și │ ·du │ -l │ ·acasă │ ,·că │ ⟦s-a⟧·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 14: `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` | 12: `Nu │ ·știu │ ·dacă │ ⟦mi-ar⟧ │ ·plăcea │ ·să │ ·mă │ ·mut │ ⟦într-o⟧ │ ·țară │ ·străină │ .` | 14: `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` | 11: `Nu │ ·știu │ ·dacă │ ·mi-ar │ ·plăcea │ ·să·mă │ ·mut │ ·într-o │ ·țară │ ·străină │ .` | 11: `Nu │ ·știu │ ·dacă │ ⟦mi-ar⟧ │ ·plăcea │ ·să·mă │ ·mut │ ⟦într-o⟧ │ ·țară │ ·străină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 19: `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` | 17: `⟦^⟧ │ ⟦ți-am⟧ │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ⟦nu-l⟧ │ ·mai │ ·lăsa │ ⟦să-și⟧ │ ·facă │ ·de │ ·cap │ .` | 19: `Ţi │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·facă │ ·de │ ·cap │ .` | 13: `Ți │ -am·spus │ ·de·o │ ·mie │ ·de·ori │ : │ ·nu-l │ ·mai │ ·lăsa │ ·să-și │ ·facă │ ·de·cap │ .` | 13: `⟦^⟧ │ ⟦ți-am⟧ │ ·spus │ ·de·o │ ·mie │ ·de·ori │ : │ ⟦nu-l⟧ │ ·mai │ ·lăsa │ ⟦să-și⟧·facă │ ·de·cap │ .` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| de asemenea | 2: `de │ ·asemenea` | 2: `de │ ·asemenea` | 2: `de │ ·asemenea` | 2: `de │ ·asemenea` | 2: `de │ ·asemenea` |
| în ceea ce privește | 4: `în │ ·ceea │ ·ce │ ·priveşte` | 4: `în │ ·ceea │ ·ce │ ·privește` | 4: `în │ ·ceea │ ·ce │ ·priveşte` | 2: `în │ ·ceea·ce·privește` | 2: `în │ ·ceea·ce·privește` |
| în conformitate cu | 3: `în │ ·conformitate │ ·cu` | 3: `în │ ·conformitate │ ·cu` | 3: `în │ ·conformitate │ ·cu` | 2: `în │ ·conformitate·cu` | 2: `în │ ·conformitate·cu` |
| pe de altă parte | 4: `pe │ ·de │ ·altă │ ·parte` | 4: `pe │ ·de │ ·altă │ ·parte` | 4: `pe │ ·de │ ·altă │ ·parte` | 2: `pe │ ·de·altă·parte` | 2: `pe │ ·de·altă·parte` |
| în același timp | 3: `în │ ·acelaşi │ ·timp` | 3: `în │ ·același │ ·timp` | 3: `în │ ·acelaşi │ ·timp` | 2: `în │ ·același·timp` | 2: `în │ ·același·timp` |
| din ce în ce mai mult | 6: `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` | 6: `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` | 6: `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` | 4: `din │ ·ce │ ·în·ce │ ·mai·mult` | 4: `din │ ·ce │ ·în·ce │ ·mai·mult` |
| cu toate acestea | 3: `cu │ ·toate │ ·acestea` | 3: `cu │ ·toate │ ·acestea` | 3: `cu │ ·toate │ ·acestea` | 2: `cu │ ·toate·acestea` | 2: `cu │ ·toate·acestea` |
| în primul rând | 3: `în │ ·primul │ ·rând` | 3: `în │ ·primul │ ·rând` | 3: `în │ ·primul │ ·rând` | 2: `în │ ·primul·rând` | 2: `în │ ·primul·rând` |
| la nivel național | 3: `la │ ·nivel │ ·naţional` | 3: `la │ ·nivel │ ·național` | 3: `la │ ·nivel │ ·naţional` | 3: `la │ ·nivel │ ·național` | 3: `la │ ·nivel │ ·național` |
| în cazul în care | 4: `în │ ·cazul │ ·în │ ·care` | 4: `în │ ·cazul │ ·în │ ·care` | 4: `în │ ·cazul │ ·în │ ·care` | 2: `în │ ·cazul·în·care` | 2: `în │ ·cazul·în·care` |
| Monitorul Oficial al României | 5: `Mon │ itorul │ ·Oficial │ ·al │ ·României` | 5: `Mon │ itorul │ ·Oficial │ ·al │ ·României` | 4: `Monitorul │ ·Oficial │ ·al │ ·României` | 3: `Monitorul │ ·Oficial │ ·al·României` | 3: `Monitorul │ ·Oficial │ ·al·României` |
| Uniunea Europeană | 2: `Uniunea │ ·Europeană` | 2: `Uniunea │ ·Europeană` | 2: `Uniunea │ ·Europeană` | 2: `Uniunea │ ·Europeană` | 2: `Uniunea │ ·Europeană` |
| Banca Națională a României | 4: `Banca │ ·Naţională │ ·a │ ·României` | 4: `Banca │ ·Națională │ ·a │ ·României` | 4: `Banca │ ·Naţională │ ·a │ ·României` | 3: `Banca │ ·Națională │ ·a·României` | 3: `Banca │ ·Națională │ ·a·României` |
| Curtea Constituțională | 3: `Curtea │ ·Constitu │ ţională` | 3: `Curtea │ ·Constitu │ țională` | 2: `Curtea │ ·Constituţională` | 2: `Curtea │ ·Constituțională` | 2: `Curtea │ ·Constituțională` |
| în termen de 30 de zile | 8: `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` | 8: `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` | 8: `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` | 6: `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile` | 6: `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile` |
| potrivit legii | 2: `potrivit │ ·legii` | 2: `potrivit │ ·legii` | 2: `potrivit │ ·legii` | 2: `potrivit │ ·legii` | 2: `potrivit │ ·legii` |
| s-a dus într-o zi la București | 8: `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` | 6: `⟦s-a⟧ │ ·dus │ ⟦într-o⟧ │ ·zi │ ·la │ ·București` | 8: `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` | 4: `s-a │ ·dus │ ·într-o·zi │ ·la·București` | 3: `⟦s-a⟧·dus │ ⟦într-o⟧·zi │ ·la·București` |
| De asemenea, s-a stabilit că nu e cazul. | 11: `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` | 10: `De │ ·asemenea │ , │ ⟦s-a⟧ │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` | 11: `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` | 6: `De·asemenea, │ ·s-a·stabilit │ ·că │ ·nu·e │ ·cazul │ .` | 6: `De·asemenea, │ ⟦s-a⟧·stabilit │ ·că │ ·nu·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 12: `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` | 11: `În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ⟦n-am⟧ │ ·nimic │ ·de │ ·adăugat │ .` | 12: `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` | 8: `În │ ·ceea·ce │ ·mă │ ·privește │ ,·n-am │ ·nimic·de │ ·adăugat │ .` | 8: `În │ ·ceea·ce │ ·mă │ ·privește │ ,⟦n-am⟧ │ ·nimic·de │ ·adăugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 11: `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` | 10: `Cu │ ·toate │ ·acestea │ , │ ⟦l-am⟧ │ ·sunat │ ·a │ ·doua │ ·zi │ .` | 11: `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` | 5: `Cu·toate·acestea, │ ·l-am │ ·sunat │ ·a·doua │ ·zi.` | 5: `Cu·toate·acestea, │ ⟦l-am⟧ │ ·sunat │ ·a·doua │ ·zi.` |

## Romanian sentences

| Text | BPE 64k (control) | clitic units 64k | BPE 128k (control) | multi-word 128k | clitic units + multi-word 128k |
|---|---|---|---|---|---|
| Banca Națională a României a menținut rata dobânzii. | 9: `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` | 9: `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` | 9: `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` | 8: `Banca │ ·Națională │ ·a·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` | 8: `Banca │ ·Națională │ ·a·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8: `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` | 8: `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` | 8: `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` | 6: `Copiii │ ·învață │ ·la·școală │ ·despre │ ·istoria │ ·țării.` | 6: `Copiii │ ·învață │ ·la·școală │ ·despre │ ·istoria │ ·țării.` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 14: `M │ âine │ ·dimineaţă │ ·ple │ căm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` | 14: `M │ âine │ ·dimineață │ ·ple │ căm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` | 13: `M │ âine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` | 11: `M │ âine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de·la·ora │ ·opt │ .` | 11: `M │ âine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de·la·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11: `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` | 11: `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` | 11: `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` | 8: `Legea │ ·intră │ ·în·vigoare │ ·la │ ·trei │ ·zile·de·la │ ·publicare │ .` | 8: `Legea │ ·intră │ ·în·vigoare │ ·la │ ·trei │ ·zile·de·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 14: `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuş │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` | 14: `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` | 13: `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşim │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` | 13: `Nu │ ·știu │ ·dacă │ ·o·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` | 13: `Nu │ ·știu │ ·dacă │ ·o·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 13: `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ ţile │ ·aduc │ ·mire │ asma │ ·stu │ fului │ ·ud │ .` | 13: `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mire │ asma │ ·stu │ fului │ ·ud │ .` | 12: `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ ţile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` | 12: `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` | 12: `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` |
