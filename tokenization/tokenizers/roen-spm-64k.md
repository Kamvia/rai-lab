# roen-spm-64k

Family: Unigram-SPM · vocabulary `64,000` · **1840** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `·şi` |
| pentru | 1 | ✓ | `·pentru` |
| România | 1 | ✓ | `·România` |
| București | 1 | ✓ | `·Bucureşti` |
| guvernul | 1 | ✓ | `·guvernul` |
| oamenii | 1 | ✓ | `·oamenii` |
| frumoasă | 1 | ✓ | `·frumoasă` |
| întotdeauna | 1 | ✓ | `·întotdeauna` |
| calculator | 1 | ✓ | `·calculator` |
| dezvoltare | 1 | ✓ | `·dezvoltare` |
| învățământ | 1 | ✓ | `·învăţământ` |
| sănătate | 1 | ✓ | `·sănătate` |
| mulțumesc | 1 | ✓ | `·mulţumesc` |
| țară | 1 | ✓ | `·ţară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 2 | ✓ | `·constituţional │ itate` |
| neconstituționalitatea | 6 | ✓ | `·ne │ cons │ ti │ tu │ ţional │ itatea` |
| responsabilitatea | 3 | ✓ | `· │ responsabilitate │ a` |
| internaționalizare | 2 | ✓ | `·internaţional │ izare` |
| antiinflaționist | 5 | ✓ | `·anti │ in │ fla │ ţ │ ionist` |
| binecuvântare | 1 | ✓ | `·binecuvântare` |
| nemaipomenit | 1 | ✓ | `·nemaipomenit` |
| dezinformare | 1 | ✓ | `·dezinformare` |
| autodeterminare | 3 | ✓ | `·auto │ determina │ re` |
| electroalimentare | 2 | ✓ | `·electro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 4 | ✓ | `·casă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 5 | ✓ | `·frumos │ ·frumoasă │ ·frumoşi │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 6 | ✓ | `·lucrez │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| știu știm știuserăm știind | 6 | ✓ | `·ştiu │ ·ştim │ ·ştiu │ seră │ m │ ·ştiind` |
| hotărăsc hotărâm hotărâserăm hotărând | 15 | ✓ | `·hot │ ă │ ră │ sc │ ·hot │ ă │ râm │ ·hot │ ăr │ â │ seră │ m │ ·hot │ ă │ rând` |
| țară țara țării țărilor | 4 | ✓ | `·ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| pădure pădurea pădurii pădurilor | 4 | ✓ | `·pădure │ ·pădurea │ ·pădurii │ ·pădurilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 7 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·vară │ .` |
| N-am timp acum. | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 6 | ✓ | `·Să │ - │ şi │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 6 | ✓ | `·Spune │ - │ mi │ - │ o │ !` |
| Dându-i-le, a plecat. | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 6 | ✓ | `·Dintr │ - │ un │ ·oraş │ ·mic │ .` |
| M-aș duce mâine. | 6 | ✓ | `·M │ - │ aş │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 6 | ✓ | `·M │ - │ a │ ·sunat │ ·aseară │ .` |
| Te-a căutat cineva. | 6 | ✓ | `·Te │ - │ a │ ·căutat │ ·cineva │ .` |
| L-au prins pe hoț. | 8 | ✓ | `·L │ - │ au │ ·prins │ ·pe │ ·ho │ ţ │ .` |
| I-au scris o scrisoare. | 7 | ✓ | `·I │ - │ au │ ·scris │ ·o │ ·scrisoare │ .` |
| Ne-a invitat la masă. | 7 | ✓ | `·Ne │ - │ a │ ·invitat │ ·la │ ·masă │ .` |
| V-a plăcut filmul? | 6 | ✓ | `·V │ - │ a │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 6 | ✓ | `·Le │ - │ am │ ·spus │ ·adevărul │ .` |
| Ți-am adus ceva. | 6 | ✓ | `·Ţi │ - │ am │ ·adus │ ·ceva │ .` |
| Mi-ai promis. | 5 | ✓ | `·Mi │ - │ ai │ ·promis │ .` |
| S-au întâlnit la gară. | 9 | ✓ | `·S │ - │ au │ ·întâlnit │ ·la │ · │ gar │ ă │ .` |
| Și-a cumpărat o mașină. | 7 | ✓ | `·Şi │ - │ a │ ·cumpărat │ ·o │ ·maşină │ .` |
| Și-au luat rămas-bun. | 8 | ✓ | `·Şi │ - │ au │ ·luat │ ·rămas │ - │ bun │ .` |
| V-ați gândit bine? | 6 | ✓ | `·V │ - │ aţi │ ·gândit │ ·bine │ ?` |
| Ne-ați ajutat mult. | 6 | ✓ | `·Ne │ - │ aţi │ ·ajutat │ ·mult │ .` |
| L-ați văzut? | 5 | ✓ | `·L │ - │ aţi │ ·văzut │ ?` |
| M-ați înțeles? | 5 | ✓ | `·M │ - │ aţi │ ·înţeles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 7 | ✓ | `·Mi │ - │ l │ ·dai │ ·şi │ ·mie │ ?` |
| Ți-o dau mâine. | 6 | ✓ | `·Ţi │ - │ o │ ·dau │ ·mâine │ .` |
| I-l trimit azi. | 6 | ✓ | `·I │ - │ l │ ·trimit │ ·azi │ .` |
| Ni-l prezintă directorul. | 6 | ✓ | `·Ni │ - │ l │ ·prezintă │ ·directorul │ .` |
| Vi-l recomand. | 5 | ✓ | `·Vi │ - │ l │ ·recomand │ .` |
| Li-l arăt eu. | 6 | ✓ | `·Li │ - │ l │ ·arăt │ ·eu │ .` |
| Mi-i aduce fratele. | 6 | ✓ | `·Mi │ - │ i │ ·aduce │ ·fratele │ .` |
| Ți-le dau înapoi. | 6 | ✓ | `·Ţi │ - │ le │ ·dau │ ·înapoi │ .` |
| Mi l-a dat ieri. | 7 | ✓ | `·Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| Ți l-am trimis. | 6 | ✓ | `·Ţi │ ·l │ - │ am │ ·trimis │ .` |
| Nu ți le-am dat. | 8 | ✓ | `·Nu │ · │ ţi │ ·le │ - │ am │ ·dat │ .` |
| Și l-a asumat. | 6 | ✓ | `·Şi │ ·l │ - │ a │ ·asumat │ .` |
| Să mi-l dai. | 6 | ✓ | `·Să │ ·mi │ - │ l │ ·dai │ .` |
| Nu mi-o mai cere. | 7 | ✓ | `·Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 5 | ✓ | `·N │ - │ am │ ·înţeles │ .` |
| N-a venit nimeni. | 6 | ✓ | `·N │ - │ a │ ·venit │ ·nimeni │ .` |
| N-au plecat încă. | 6 | ✓ | `·N │ - │ au │ ·plecat │ ·încă │ .` |
| N-ai dreptate. | 5 | ✓ | `·N │ - │ ai │ ·dreptate │ .` |
| N-ați auzit? | 5 | ✓ | `·N │ - │ aţi │ ·auzit │ ?` |
| N-aș zice asta. | 6 | ✓ | `·N │ - │ aş │ ·zice │ ·asta │ .` |
| N-o cunosc. | 5 | ✓ | `·N │ - │ o │ ·cunosc │ .` |
| N-are rost. | 5 | ✓ | `·N │ - │ are │ ·rost │ .` |
| Nu-i nimic. | 5 | ✓ | `·Nu │ - │ i │ ·nimic │ .` |
| Nu-l mai văd. | 6 | ✓ | `·Nu │ - │ l │ ·mai │ ·văd │ .` |
| Nu-mi place. | 5 | ✓ | `·Nu │ - │ mi │ ·place │ .` |
| Nu-ți face griji. | 6 | ✓ | `·Nu │ - │ ţi │ ·face │ ·griji │ .` |
| Nu-s acasă. | 5 | ✓ | `·Nu │ - │ s │ ·acasă │ .` |
| N-o să meargă. | 6 | ✓ | `·N │ - │ o │ ·să │ ·meargă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 5 | ✓ | `·M │ - │ aş │ ·bucura │ .` |
| L-aș întreba. | 5 | ✓ | `·L │ - │ aş │ ·întreba │ .` |
| S-ar putea. | 5 | ✓ | `·S │ - │ ar │ ·putea │ .` |
| I-ar plăcea. | 5 | ✓ | `·I │ - │ ar │ ·plăcea │ .` |
| Ne-am duce dacă am putea. | 8 | ✓ | `·Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| V-ați supăra? | 6 | ✓ | `·V │ - │ aţi │ ·supă │ ra │ ?` |
| Să-mi spui tot. | 6 | ✓ | `·Să │ - │ mi │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 7 | ✓ | `·Să │ - │ ţi │ ·fie │ ·de │ ·bine │ .` |
| Să-i spunem. | 5 | ✓ | `·Să │ - │ i │ ·spunem │ .` |
| Să-l chemăm. | 7 | ✓ | `·Să │ - │ l │ · │ chem │ ăm │ .` |
| Să-și facă temele. | 6 | ✓ | `·Să │ - │ şi │ ·facă │ ·temele │ .` |
| O să-l sun. | 6 | ✓ | `·O │ ·să │ - │ l │ ·sun │ .` |
| Am să-ți scriu. | 6 | ✓ | `·Am │ ·să │ - │ ţi │ ·scriu │ .` |
| Hai s-o facem! | 6 | ✓ | `·Hai │ ·s │ - │ o │ ·facem │ !` |
| Ar fi bine s-o știi. | 8 | ✓ | `·Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·ştii │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 5 | ✓ | `·Într │ - │ un │ ·an │ .` |
| Dintr-o dată. | 5 | ✓ | `·Dintr │ - │ o │ ·dată │ .` |
| Printr-un miracol. | 6 | ✓ | `· │ Printr │ - │ un │ ·miracol │ .` |
| Printr-o fereastră. | 6 | ✓ | `· │ Printr │ - │ o │ ·fereastră │ .` |
| Dintr-un motiv. | 5 | ✓ | `·Dintr │ - │ un │ ·motiv │ .` |
| De-a lungul râului. | 6 | ✓ | `·De │ - │ a │ ·lungul │ ·râului │ .` |
| Pe-a doua zi. | 6 | ✓ | `·Pe │ - │ a │ ·doua │ ·zi │ .` |
| De-a dreptul. | 5 | ✓ | `·De │ - │ a │ ·dreptul │ .` |
| De-un an. | 5 | ✓ | `·De │ - │ un │ ·an │ .` |
| Pe-un drum lung. | 6 | ✓ | `·Pe │ - │ un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 6 | ✓ | `·Cât │ e │ - │ o │ ·dată │ .` |
| Într-însul. | 6 | ✓ | `·Într │ - │ în │ s │ ul │ .` |
| La-nceput a fost cuvântul. | 7 | ✓ | `·La │ - │ nceput │ ·a │ ·fost │ ·cuvântul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 5 | ✓ | `·Spune │ - │ mi │ ·adevărul │ !` |
| Dă-mi-l! | 7 | ✓ | `·D │ ă │ - │ mi │ - │ l │ !` |
| Adu-mi-o aici. | 8 | ✓ | `·A │ du │ - │ mi │ - │ o │ ·aici │ .` |
| Du-te acasă! | 5 | ✓ | `·Du │ - │ te │ ·acasă │ !` |
| Uită-te la mine. | 7 | ✓ | `·U │ ită │ - │ te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 6 | ✓ | `·Ia │ - │ l │ ·cu │ ·tine │ .` |
| Lasă-mă în pace. | 7 | ✓ | `· │ Lasă │ - │ mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 5 | ✓ | `·Fă │ - │ o │ ·acum │ .` |
| Spuneți-mi! | 5 | ✓ | `·Spune │ ţi │ - │ mi │ !` |
| Dați-mi-le! | 7 | ✓ | `·Da │ ţi │ - │ mi │ - │ le │ !` |
| Zi-i ce vrei. | 6 | ✓ | `·Zi │ - │ i │ ·ce │ ·vrei │ .` |
| Las-o baltă. | 6 | ✓ | `·Las │ - │ o │ ·bal │ tă │ .` |
| Ajută-ne! | 6 | ✓ | `· │ Ajut │ ă │ - │ ne │ !` |
| Întoarce-te! | 5 | ✓ | `·Î │ ntoarce │ - │ te │ !` |
| Gândește-te bine. | 6 | ✓ | `·G │ ândeşte │ - │ te │ ·bine │ .` |
| Spunându-mi asta, a plecat. | 10 | ✓ | `·Sp │ un │ ându │ - │ mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| Făcându-se seară. | 6 | ✓ | `·Făc │ ându │ - │ se │ ·seară │ .` |
| Dându-și seama de greșeală. | 8 | ✓ | `·D │ ându │ - │ şi │ ·seama │ ·de │ ·greşeală │ .` |
| Fără a-l întreba. | 7 | ✓ | `· │ Fără │ ·a │ - │ l │ ·întreba │ .` |
| Înainte de a-și da seama. | 8 | ✓ | `·Înainte │ ·de │ ·a │ - │ şi │ ·da │ ·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 7 | ✓ | `·Du │ su │ - │ s │ - │ a │ .` |
| Văzutu-l-am. | 8 | ✓ | `·Vă │ zut │ u │ - │ l │ - │ am │ .` |
| Fost-a odată ca niciodată. | 8 | ✓ | `· │ Fost │ - │ a │ ·odată │ ·ca │ ·niciodată │ .` |
| Inima-mi bate. | 6 | ✓ | `· │ Inima │ - │ mi │ ·bate │ .` |
| Mama-ți spune. | 5 | ✓ | `·Mama │ - │ ţi │ ·spune │ .` |
| Casa-i mare. | 5 | ✓ | `·Casa │ - │ i │ ·mare │ .` |
| Uite-l! | 4 | ✓ | `·Uite │ - │ l │ !` |
| Iată-l! | 4 | ✓ | `·Iată │ - │ l │ !` |
| Iat-o! | 5 | ✓ | `·I │ at │ - │ o │ !` |
| Adu-ți aminte. | 6 | ✓ | `·A │ du │ - │ ţi │ ·aminte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 6 | ✓ | `·C │ - │ am │ ·zis │ ·eu │ .` |
| C-o să plouă. | 6 | ✓ | `·C │ - │ o │ ·să │ ·plouă │ .` |
| Că-i frig. | 5 | ✓ | `·Că │ - │ i │ ·frig │ .` |
| De-aia am venit. | 7 | ✓ | `·De │ - │ a │ ia │ ·am │ ·venit │ .` |
| D-aia. | 5 | ✓ | `·D │ - │ a │ ia │ .` |
| De-acum înainte. | 5 | ✓ | `·De │ - │ acum │ ·înainte │ .` |
| Pe-acolo. | 4 | ✓ | `·Pe │ - │ acolo │ .` |
| P-aici. | 4 | ✓ | `·P │ - │ aici │ .` |
| Ca-n povești. | 5 | ✓ | `·Ca │ - │ n │ ·poveşti │ .` |
| Pân-acum. | 5 | ✓ | `·P │ ân │ - │ acum │ .` |
| Mi-e foame. | 5 | ✓ | `·Mi │ - │ e │ ·foame │ .` |
| Ți-e dor de casă? | 7 | ✓ | `·Ţi │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| Care-i problema? | 5 | ✓ | `·Care │ - │ i │ ·problema │ ?` |
| Ce-i asta? | 5 | ✓ | `·Ce │ - │ i │ ·asta │ ?` |
| Cine-a fost? | 5 | ✓ | `·Cine │ - │ a │ ·fost │ ?` |
| Unde-ai fost? | 5 | ✓ | `·Unde │ - │ ai │ ·fost │ ?` |
| Cum ți-a mers? | 7 | ✓ | `·Cum │ · │ ţi │ - │ a │ ·mers │ ?` |
| Când l-ai văzut? | 6 | ✓ | `·Când │ ·l │ - │ ai │ ·văzut │ ?` |
| Mi-s dragi. | 5 | ✓ | `·Mi │ - │ s │ ·dragi │ .` |
| Nu-i așa? | 5 | ✓ | `·Nu │ - │ i │ ·aşa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 9 | ✓ | `·S │ - │ A │ ·D │ US │ ·A │ CAS │ Ă │ .` |
| ÎNTR-O ZI. | 7 | ✓ | `·ÎN │ TR │ - │ O │ · │ ZI │ .` |
| s-a dus. | 5 | ✓ | `·s │ - │ a │ ·dus │ .` |
| Sa-mi spui. | 5 | ✓ | `·Sa │ - │ mi │ ·spui │ .` |
| Si-a luat haina. | 6 | ✓ | `·Si │ - │ a │ ·luat │ ·haina │ .` |
| Intr-o zi. | 5 | ✓ | `·Intr │ - │ o │ ·zi │ .` |
| Da-mi-l! | 6 | ✓ | `·Da │ - │ mi │ - │ l │ !` |
| Dandu-i-le. | 7 | ✓ | `·Da │ ndu │ - │ i │ - │ le │ .` |
| Sa-si ia haina. | 6 | ✓ | `·Sa │ - │ si │ ·ia │ ·haina │ .` |
| S–a dus. | 5 | ✓ | `·S │ – │ a │ ·dus │ .` |
| S‑a dus. | 5 | ✓ | `·S │ ‑ │ a │ ·dus │ .` |
| S - a dus. | 6 | ✓ | `·S │ · │ - │ ·a │ ·dus │ .` |
| Sa dus acasă. | 4 | ✓ | `·Sa │ ·dus │ ·acasă │ .` |
| S'a dus. | 5 | ✓ | `·S │ ' │ a │ ·dus │ .` |
| Într'o zi. | 5 | ✓ | `·Într │ ' │ o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 9 | ✓ | `·Ia │ ·cartea │ . │ ·I │ - │ a │ ·dat │ ·cartea │ .` |
| Casa sa. S-a dus acasă. | 9 | ✓ | `·Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·acasă │ .` |
| Merg la mare. L-a văzut. | 10 | ✓ | `· │ Merg │ ·la │ ·mare │ . │ ·L │ - │ a │ ·văzut │ .` |
| Mama. M-am dus. | 7 | ✓ | `·Mama │ . │ ·M │ - │ am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 9 | ✓ | `·Ne │ a │ ·Ion │ . │ ·Ne │ - │ a │ ·sunat │ .` |
| Vă rog. V-a sunat cineva. | 9 | ✓ | `·Vă │ ·rog │ . │ ·V │ - │ a │ ·sunat │ ·cineva │ .` |
| Sau poate. S-au dus. | 8 | ✓ | `·Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 8 | ✓ | `·Cea │ i │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 8 | ✓ | `·Mai │ ·vino │ . │ ·M │ - │ ai │ ·uitat │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 3 | ✓ | `·nord │ - │ est` |
| Cluj-Napoca | 3 | ✓ | `·Cluj │ - │ Napoca` |
| a II-a oară | 5 | ✓ | `·a │ ·II │ - │ a │ ·oară` |
| prim-ministru | 3 | ✓ | `·prim │ - │ ministru` |
| după-amiază | 3 | ✓ | `·după │ - │ amiază` |
| bună-dimineața | 4 | ✓ | `·bună │ - │ diminea │ ţa` |
| floarea-soarelui | 3 | ✓ | `·floarea │ - │ soarelui` |
| e-mail | 3 | ✓ | `·e │ - │ mail` |
| ex-ministru | 3 | ✓ | `·ex │ - │ ministru` |
| Coca-Cola | 3 | ✓ | `·Coca │ - │ Cola` |
| rămas-bun | 3 | ✓ | `·rămas │ - │ bun` |
| câine-lup | 3 | ✓ | `·câine │ - │ lup` |
| sud-vest | 3 | ✓ | `·sud │ - │ vest` |
| anti-COVID | 5 | ✓ | `·anti │ - │ CO │ VI │ D` |
| la-la-la | 5 | ✓ | `·la │ - │ la │ - │ la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 17 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraş │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 18 | ✓ | `·Dacă │ ·l │ - │ aş │ ·fi │ ·ştiut │ , │ · │ i │ - │ aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 21 | ✓ | `·Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 20 | ✓ | `·D │ ându │ - │ şi │ ·seama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·grăbit │ ·să │ - │ i │ ·scrie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 15 | ✓ | `·Spune │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·şi │ ·nu │ - │ ţi │ ·mai │ ·face │ ·griji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 13 | ✓ | `·De │ - │ a │ ·lungul │ ·anilor │ , │ ·şi │ - │ au │ ·construit │ ·singuri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 16 | ✓ | `·Te │ - │ am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 18 | ✓ | `·Ia │ - │ l │ ·de │ ·mână │ ·şi │ ·du │ - │ l │ ·acasă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 16 | ✓ | `·Nu │ ·ştiu │ ·dacă │ ·mi │ - │ ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·ţară │ ·străină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 22 | ✓ | `·Ţi │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lăsa │ ·să │ - │ şi │ ·facă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 4 | ✓ | `·Ştii │ nţa │ ·şi │ ·ţara` |
| Ştiinţa şi ţara | 4 | ✓ | `·Ştii │ nţa │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `· │ Stiinta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 6 | ✓ | `· │ ŞTIINŢ │ A │ ·ŞI │ ·Ţ │ ARA` |
| fată față | 2 | ✓ | `·fată │ ·faţă` |
| pește peste | 2 | ✓ | `·peşte │ ·peste` |
| mână mana | 2 | ✓ | `·mână │ ·mana` |
| rău rau | 2 | ✓ | `·rău │ ·rau` |
| Țepeș | 3 | ✓ | `·Ţ │ ep │ eş` |
| Ţepeş | 3 | ✓ | `·Ţ │ ep │ eş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 3 | ✓ | `·Ştefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `·Mihai │ ·Eminescu` |
| Cluj-Napoca | 3 | ✓ | `·Cluj │ - │ Napoca` |
| Bistrița-Năsăud | 3 | ✓ | `·Bistriţa │ - │ Năsăud` |
| Târgu Mureș | 2 | ✓ | `·Târgu │ ·Mureş` |
| Dunărea | 2 | ✓ | `· │ Dunărea` |
| Munții Făgăraș | 4 | ✓ | `· │ Munţii │ · │ Făgăraş` |
| Iași | 1 | ✓ | `·Iaşi` |
| Timișoara | 1 | ✓ | `·Timişoara` |
| Constanța | 1 | ✓ | `·Constanţa` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 11 | ✓ | `· │ 1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| 1 decembrie 1918 | 8 | ✓ | `· │ 1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| ora 07:42 | 7 | ✓ | `·ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| 3,5% | 5 | ✓ | `· │ 3 │ , │ 5 │ %` |
| 2026-12-30 | 11 | ✓ | `· │ 2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| 1.000.000 | 10 | ✓ | `· │ 1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| a XX-a | 4 | ✓ | `·a │ ·XX │ - │ a` |
| Anul 2026 | 6 | ✓ | `·Anul │ · │ 2 │ 0 │ 2 │ 6` |
| tel. 0721 000 000 | 15 | ✓ | `·tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 13 | ✓ | `·Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 12 | ✓ | `·OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 7 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 9 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| Codul de procedură civilă | 4 | ✓ | `·Codul │ ·de │ ·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 5 | ✓ | `·hotărârea │ ·definitivă │ ·şi │ ·irevocabil │ ă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `·Am │ ·făcut │ ·deploy │ ·pe │ ·stag │ ing │ .` |
| fine-tuning-ul modelului | 8 | ✓ | `·fine │ - │ t │ un │ ing │ - │ ul │ ·modelului` |
| un meeting cu stakeholderii | 6 | ✓ | `·un │ ·meeting │ ·cu │ · │ stakeholder │ ii` |
| click pe butonul de login | 6 | ✓ | `·click │ ·pe │ ·butonul │ ·de │ ·log │ in` |
| upload-ul fișierului | 4 | ✓ | `·upload │ - │ ul │ ·fişierului` |
| am dat push pe branch | 5 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 2 | ✓ | `·de │ ·asemenea` |
| în ceea ce privește | 4 | ✓ | `·în │ ·ceea │ ·ce │ ·priveşte` |
| în conformitate cu | 3 | ✓ | `·în │ ·conformitate │ ·cu` |
| pe de altă parte | 4 | ✓ | `·pe │ ·de │ ·altă │ ·parte` |
| în același timp | 3 | ✓ | `·în │ ·acelaşi │ ·timp` |
| din ce în ce mai mult | 6 | ✓ | `·din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| cu toate acestea | 3 | ✓ | `·cu │ ·toate │ ·acestea` |
| în primul rând | 3 | ✓ | `·în │ ·primul │ ·rând` |
| la nivel național | 3 | ✓ | `·la │ ·nivel │ ·naţional` |
| în cazul în care | 4 | ✓ | `·în │ ·cazul │ ·în │ ·care` |
| Monitorul Oficial al României | 4 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României` |
| Uniunea Europeană | 2 | ✓ | `·Uniunea │ ·Europeană` |
| Banca Națională a României | 4 | ✓ | `·Banca │ ·Naţională │ ·a │ ·României` |
| Curtea Constituțională | 2 | ✓ | `·Curtea │ ·Constituţională` |
| în termen de 30 de zile | 8 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| potrivit legii | 2 | ✓ | `·potrivit │ ·legii` |
| s-a dus într-o zi la București | 10 | ✓ | `·s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·Bucureşti` |
| De asemenea, s-a stabilit că nu e cazul. | 12 | ✓ | `·De │ ·asemenea │ , │ ·s │ - │ a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 13 | ✓ | `·În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·adăugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 12 | ✓ | `·Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 9 | ✓ | `·Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8 | ✓ | `·Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 14 | ✓ | `· │ Mâine │ ·dimineaţă │ ·plec │ ăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `·Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 14 | ✓ | `·Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşi │ m │ ·să │ ·termină │ m │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 15 | ✓ | `·Pe │ ·malurile │ ·Dunării │ , │ ·di │ mine │ ţi │ le │ ·aduc │ ·mireasma │ ·stuf │ ului │ · │ ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `·the` |
| internationalization | 2 | ✓ | `·international │ ization` |
| doesn't | 3 | ✓ | `·doesn │ ' │ t` |
| Tokenization splits text into pieces. | 9 | ✓ | `·To │ ken │ ization │ ·split │ s │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 12 | ✓ | `·The │ ·quick │ ·brown │ ·fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 9 | ✓ | `·Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·dia │ critic │ s │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 18 | ✓ | `·de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 20 | ✓ | `·for │ ·( │ let │ · │ i │ ·= │ · │ 0 │ ; │ · │ i │ ·< │ ·n │ ; │ · │ i │ ++ │ ) │ · │ {` |
| SELECT * FROM users WHERE id = 42; | 15 | ✓ | `· │ SEL │ ECT │ ·* │ ·F │ ROM │ ·users │ · │ WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 15 | ✓ | `·if │ ·e │ rr │ · │ ! │ = │ ·ni │ l │ · │ { │ ·return │ ·e │ rr │ · │ }` |
| <div class="container"> | 9 | ✓ | `·< │ div │ ·class │ =" │ cont │ a │ iner │ " │ >` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 10 | ✓ | `·Anexa │ ·nr │ . │ · │ 2 │ ············ │ Tabel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 10 | ✓ | `· │ → │ In │ dent │ at │ ␤ │ → │ pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 5 | ✓ | `· │ Mulţumesc │ ! │ · │ 😊` |
| CO₂ și H₂O | 6 | ✓ | `·CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| x² + y² = z² | 9 | ✓ | `·x │ ² │ ·+ │ · │ y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 7 | ✓ | `·„ │ citat │ ” │ ·– │ ·« │ ghilimele │ »` |
