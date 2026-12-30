# xlm-r-250k

Family: Unigram-multilingual · vocabulary `250,002` · **1965** tokens over all examples, 5 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `·și` |
| pentru | 1 | ✓ | `·pentru` |
| România | 1 | ✓ | `·România` |
| București | 1 | ✓ | `·București` |
| guvernul | 2 | ✓ | `·guvern │ ul` |
| oamenii | 1 | ✓ | `·oamenii` |
| frumoasă | 1 | ✓ | `·frumoasă` |
| întotdeauna | 1 | ✓ | `·întotdeauna` |
| calculator | 1 | ✓ | `·calculator` |
| dezvoltare | 1 | ✓ | `·dezvoltare` |
| învățământ | 1 | ✓ | `·învățământ` |
| sănătate | 1 | ✓ | `·sănătate` |
| mulțumesc | 2 | ✓ | `·mulțum │ esc` |
| țară | 1 | ✓ | `·țară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 4 | ✓ | `·constitu │ ți │ onal │ itate` |
| neconstituționalitatea | 6 | ✓ | `·ne │ con │ stitu │ ți │ onal │ itatea` |
| responsabilitatea | 3 | ✓ | `· │ responsabilitate │ a` |
| internaționalizare | 2 | ✓ | `·internațional │ izare` |
| antiinflaționist | 6 | ✓ | `·anti │ in │ fla │ ți │ on │ ist` |
| binecuvântare | 2 | ✓ | `·binecuvânt │ are` |
| nemaipomenit | 4 | ✓ | `·nema │ i │ pomen │ it` |
| dezinformare | 3 | ✓ | `·dez │ informa │ re` |
| autodeterminare | 3 | ✓ | `·auto │ determina │ re` |
| electroalimentare | 3 | ✓ | `·electro │ aliment │ are` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 6 | ✓ | `·casă │ ·casa │ ·case │ i │ ·case │ lor` |
| copil copilul copilului copiilor | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 7 | ✓ | `·frumos │ ·frumoasă │ ·frum │ o │ și │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 10 | ✓ | `·lucrez │ ·lu │ cr │ ăm │ ·lucra │ ser │ ăm │ ·lu │ cr │ ând` |
| știu știm știuserăm știind | 9 | ✓ | `·știu │ · │ ști │ m │ ·știu │ ser │ ăm │ ·știi │ nd` |
| hotărăsc hotărâm hotărâserăm hotărând | 15 | ✓ | `·hot │ ără │ sc │ ·ho │ tă │ râm │ ·ho │ tă │ râ │ ser │ ăm │ ·ho │ tă │ r │ ând` |
| țară țara țării țărilor | 6 | ✓ | `·țară │ ·țara │ ·țări │ i │ ·țări │ lor` |
| pădure pădurea pădurii pădurilor | 12 | ✓ | `·pă │ dur │ e │ ·pă │ du │ rea │ ·pă │ du │ rii │ ·pă │ d │ urilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 8 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·var │ ă │ .` |
| N-am timp acum. | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 7 | ✓ | `·Să │ - │ și │ ·ia │ ·hai │ na │ .` |
| Spune-mi-o! | 6 | ✓ | `·Spune │ - │ mi │ - │ o │ !` |
| Dându-i-le, a plecat. | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 7 | ✓ | `·Din │ tr │ - │ un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 8 | ✓ | `·M │ - │ a │ ș │ ·duce │ ·mâ │ ine │ .` |
| I-am dat cartea. | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 8 | ✓ | `·M │ - │ a │ ·sunat │ ·a │ se │ ară │ .` |
| Te-a căutat cineva. | 8 | ✓ | `·Te │ - │ a │ ·că │ uta │ t │ ·cineva │ .` |
| L-au prins pe hoț. | 8 | ✓ | `·L │ - │ au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 7 | ✓ | `·I │ - │ au │ ·scris │ ·o │ ·scrisoare │ .` |
| Ne-a invitat la masă. | 9 | ✓ | `·Ne │ - │ a │ ·invita │ t │ ·la │ ·mas │ ă │ .` |
| V-a plăcut filmul? | 6 | ✓ | `·V │ - │ a │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 8 | ✓ | `·Le │ - │ am │ ·spus │ · │ adevăr │ ul │ .` |
| Ți-am adus ceva. | 8 | ✓ | `· │ Ț │ i │ - │ am │ ·adus │ ·ceva │ .` |
| Mi-ai promis. | 5 | ✓ | `·Mi │ - │ ai │ ·promis │ .` |
| S-au întâlnit la gară. | 9 | ✓ | `·S │ - │ au │ ·întâlni │ t │ ·la │ ·gar │ ă │ .` |
| Și-a cumpărat o mașină. | 8 | ✓ | `·Și │ - │ a │ ·cumpăra │ t │ ·o │ ·mașină │ .` |
| Și-au luat rămas-bun. | 8 | ✓ | `·Și │ - │ au │ ·luat │ ·rămas │ - │ bun │ .` |
| V-ați gândit bine? | 7 | ✓ | `·V │ - │ ați │ ·gând │ it │ ·bine │ ?` |
| Ne-ați ajutat mult. | 6 | ✓ | `·Ne │ - │ ați │ ·ajutat │ ·mult │ .` |
| L-ați văzut? | 5 | ✓ | `·L │ - │ ați │ ·văzut │ ?` |
| M-ați înțeles? | 5 | ✓ | `·M │ - │ ați │ ·înțeles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 7 | ✓ | `·Mi │ - │ l │ ·dai │ ·și │ ·mie │ ?` |
| Ți-o dau mâine. | 9 | ✓ | `· │ Ț │ i │ - │ o │ ·dau │ ·mâ │ ine │ .` |
| I-l trimit azi. | 6 | ✓ | `·I │ - │ l │ ·trimit │ ·azi │ .` |
| Ni-l prezintă directorul. | 7 | ✓ | `·Ni │ - │ l │ ·prezintă │ ·director │ ul │ .` |
| Vi-l recomand. | 5 | ✓ | `·Vi │ - │ l │ ·recomand │ .` |
| Li-l arăt eu. | 8 | ✓ | `·Li │ - │ l │ · │ ară │ t │ ·eu │ .` |
| Mi-i aduce fratele. | 7 | ✓ | `·Mi │ - │ i │ ·aduce │ ·fra │ tele │ .` |
| Ți-le dau înapoi. | 8 | ✓ | `· │ Ț │ i │ - │ le │ ·dau │ ·înapoi │ .` |
| Mi l-a dat ieri. | 7 | ✓ | `·Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| Ți l-am trimis. | 8 | ✓ | `· │ Ț │ i │ ·l │ - │ am │ ·trimis │ .` |
| Nu ți le-am dat. | 8 | ✓ | `·Nu │ · │ ți │ ·le │ - │ am │ ·dat │ .` |
| Și l-a asumat. | 7 | ✓ | `·Și │ ·l │ - │ a │ ·asuma │ t │ .` |
| Să mi-l dai. | 6 | ✓ | `·Să │ ·mi │ - │ l │ ·dai │ .` |
| Nu mi-o mai cere. | 7 | ✓ | `·Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 5 | ✓ | `·N │ - │ am │ ·înțeles │ .` |
| N-a venit nimeni. | 6 | ✓ | `·N │ - │ a │ ·venit │ ·nimeni │ .` |
| N-au plecat încă. | 6 | ✓ | `·N │ - │ au │ ·plecat │ ·încă │ .` |
| N-ai dreptate. | 5 | ✓ | `·N │ - │ ai │ ·dreptate │ .` |
| N-ați auzit? | 5 | ✓ | `·N │ - │ ați │ ·auzit │ ?` |
| N-aș zice asta. | 7 | ✓ | `·N │ - │ a │ ș │ ·zice │ ·asta │ .` |
| N-o cunosc. | 5 | ✓ | `·N │ - │ o │ ·cunosc │ .` |
| N-are rost. | 5 | ✓ | `·N │ - │ are │ ·rost │ .` |
| Nu-i nimic. | 5 | ✓ | `·Nu │ - │ i │ ·nimic │ .` |
| Nu-l mai văd. | 6 | ✓ | `·Nu │ - │ l │ ·mai │ ·văd │ .` |
| Nu-mi place. | 5 | ✓ | `·Nu │ - │ mi │ ·place │ .` |
| Nu-ți face griji. | 7 | ✓ | `·Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| Nu-s acasă. | 5 | ✓ | `·Nu │ - │ s │ ·acasă │ .` |
| N-o să meargă. | 7 | ✓ | `·N │ - │ o │ ·să │ ·mear │ gă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 6 | ✓ | `·M │ - │ a │ ș │ ·bucura │ .` |
| L-aș întreba. | 7 | ✓ | `·L │ - │ a │ ș │ ·întreb │ a │ .` |
| S-ar putea. | 5 | ✓ | `·S │ - │ ar │ ·putea │ .` |
| I-ar plăcea. | 6 | ✓ | `·I │ - │ ar │ ·plă │ cea │ .` |
| Ne-am duce dacă am putea. | 8 | ✓ | `·Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| V-ați supăra? | 7 | ✓ | `·V │ - │ ați │ ·su │ păr │ a │ ?` |
| Să-mi spui tot. | 6 | ✓ | `·Să │ - │ mi │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 7 | ✓ | `·Să │ - │ ți │ ·fie │ ·de │ ·bine │ .` |
| Să-i spunem. | 6 | ✓ | `·Să │ - │ i │ ·spune │ m │ .` |
| Să-l chemăm. | 7 | ✓ | `·Să │ - │ l │ ·che │ m │ ăm │ .` |
| Să-și facă temele. | 7 | ✓ | `·Să │ - │ și │ ·facă │ ·temel │ e │ .` |
| O să-l sun. | 6 | ✓ | `·O │ ·să │ - │ l │ ·sun │ .` |
| Am să-ți scriu. | 6 | ✓ | `·Am │ ·să │ - │ ți │ ·scriu │ .` |
| Hai s-o facem! | 6 | ✓ | `·Hai │ ·s │ - │ o │ ·facem │ !` |
| Ar fi bine s-o știi. | 8 | ✓ | `·Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·știi │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 5 | ✓ | `·Într │ - │ un │ ·an │ .` |
| Dintr-o dată. | 6 | ✓ | `·Din │ tr │ - │ o │ ·dată │ .` |
| Printr-un miracol. | 7 | ✓ | `·Print │ r │ - │ un │ ·mira │ col │ .` |
| Printr-o fereastră. | 6 | ✓ | `·Print │ r │ - │ o │ ·fereastră │ .` |
| Dintr-un motiv. | 6 | ✓ | `·Din │ tr │ - │ un │ ·motiv │ .` |
| De-a lungul râului. | 7 | ✓ | `·De │ - │ a │ ·lungul │ ·râ │ ului │ .` |
| Pe-a doua zi. | 6 | ✓ | `·Pe │ - │ a │ ·doua │ ·zi │ .` |
| De-a dreptul. | 5 | ✓ | `·De │ - │ a │ ·dreptul │ .` |
| De-un an. | 5 | ✓ | `·De │ - │ un │ ·an │ .` |
| Pe-un drum lung. | 6 | ✓ | `·Pe │ - │ un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 6 | ✓ | `·Cât │ e │ - │ o │ ·dată │ .` |
| Într-însul. | 5 | ✓ | `·Într │ - │ în │ sul │ .` |
| La-nceput a fost cuvântul. | 9 | ✓ | `·La │ - │ nce │ put │ ·a │ ·fost │ ·cuvânt │ ul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 7 | ✓ | `·Spune │ - │ mi │ · │ adevăr │ ul │ !` |
| Dă-mi-l! | 7 | ✓ | `·D │ ă │ - │ mi │ - │ l │ !` |
| Adu-mi-o aici. | 8 | ✓ | `·A │ du │ - │ mi │ - │ o │ ·aici │ .` |
| Du-te acasă! | 5 | ✓ | `·Du │ - │ te │ ·acasă │ !` |
| Uită-te la mine. | 7 | ✓ | `·U │ ită │ - │ te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 6 | ✓ | `·Ia │ - │ l │ ·cu │ ·tine │ .` |
| Lasă-mă în pace. | 7 | ✓ | `·Las │ ă │ - │ mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 6 | ✓ | `·F │ ă │ - │ o │ ·acum │ .` |
| Spuneți-mi! | 5 | ✓ | `·Spune │ ți │ - │ mi │ !` |
| Dați-mi-le! | 7 | ✓ | `·Da │ ți │ - │ mi │ - │ le │ !` |
| Zi-i ce vrei. | 6 | ✓ | `·Zi │ - │ i │ ·ce │ ·vrei │ .` |
| Las-o baltă. | 6 | ✓ | `·Las │ - │ o │ ·bal │ tă │ .` |
| Ajută-ne! | 6 | ✓ | `·A │ ju │ tă │ - │ ne │ !` |
| Întoarce-te! | 6 | ✓ | `·În │ toa │ rce │ - │ te │ !` |
| Gândește-te bine. | 7 | ✓ | `·G │ ând │ ește │ - │ te │ ·bine │ .` |
| Spunându-mi asta, a plecat. | 10 | ✓ | `·S │ pun │ ându │ - │ mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| Făcându-se seară. | 9 | ✓ | `·F │ ă │ când │ u │ - │ se │ ·se │ ară │ .` |
| Dându-și seama de greșeală. | 10 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·de │ ·gre │ șe │ ală │ .` |
| Fără a-l întreba. | 8 | ✓ | `·F │ ără │ ·a │ - │ l │ ·întreb │ a │ .` |
| Înainte de a-și da seama. | 8 | ✓ | `·Înainte │ ·de │ ·a │ - │ și │ ·da │ ·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 7 | ✓ | `·Du │ su │ - │ s │ - │ a │ .` |
| Văzutu-l-am. | 8 | ✓ | `·Vă │ zu │ tu │ - │ l │ - │ am │ .` |
| Fost-a odată ca niciodată. | 7 | ✓ | `·Fost │ - │ a │ ·odată │ ·ca │ ·niciodată │ .` |
| Inima-mi bate. | 6 | ✓ | `·In │ ima │ - │ mi │ ·bate │ .` |
| Mama-ți spune. | 5 | ✓ | `·Mama │ - │ ți │ ·spune │ .` |
| Casa-i mare. | 5 | ✓ | `·Casa │ - │ i │ ·mare │ .` |
| Uite-l! | 5 | ✓ | `·Uit │ e │ - │ l │ !` |
| Iată-l! | 4 | ✓ | `·Iată │ - │ l │ !` |
| Iat-o! | 5 | ✓ | `·I │ at │ - │ o │ !` |
| Adu-ți aminte. | 6 | ✓ | `·A │ du │ - │ ți │ ·aminte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 6 | ✓ | `·C │ - │ am │ ·zis │ ·eu │ .` |
| C-o să plouă. | 8 | ✓ | `·C │ - │ o │ ·să │ ·plo │ u │ ă │ .` |
| Că-i frig. | 5 | ✓ | `·Că │ - │ i │ ·frig │ .` |
| De-aia am venit. | 7 | ✓ | `·De │ - │ a │ ia │ ·am │ ·venit │ .` |
| D-aia. | 5 | ✓ | `·D │ - │ a │ ia │ .` |
| De-acum înainte. | 6 | ✓ | `·De │ - │ a │ cum │ ·înainte │ .` |
| Pe-acolo. | 5 | ✓ | `·Pe │ - │ a │ colo │ .` |
| P-aici. | 5 | ✓ | `·P │ - │ a │ ici │ .` |
| Ca-n povești. | 6 | ✓ | `·Ca │ - │ n │ ·pove │ ști │ .` |
| Pân-acum. | 6 | ✓ | `·P │ ân │ - │ a │ cum │ .` |
| Mi-e foame. | 5 | ✓ | `·Mi │ - │ e │ ·foame │ .` |
| Ți-e dor de casă? | 9 | ✓ | `· │ Ț │ i │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| Care-i problema? | 5 | ✓ | `·Care │ - │ i │ ·problema │ ?` |
| Ce-i asta? | 5 | ✓ | `·Ce │ - │ i │ ·asta │ ?` |
| Cine-a fost? | 5 | ✓ | `·Cine │ - │ a │ ·fost │ ?` |
| Unde-ai fost? | 5 | ✓ | `·Unde │ - │ ai │ ·fost │ ?` |
| Cum ți-a mers? | 8 | ✓ | `·Cum │ · │ ți │ - │ a │ ·mer │ s │ ?` |
| Când l-ai văzut? | 6 | ✓ | `·Când │ ·l │ - │ ai │ ·văzut │ ?` |
| Mi-s dragi. | 5 | ✓ | `·Mi │ - │ s │ ·dragi │ .` |
| Nu-i așa? | 5 | ✓ | `·Nu │ - │ i │ ·așa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 9 | ✓ | `·S │ - │ A │ · │ DUS │ ·A │ CAS │ Ă │ .` |
| ÎNTR-O ZI. | 8 | ✓ | `· │ ÎN │ TR │ - │ O │ · │ ZI │ .` |
| s-a dus. | 5 | ✓ | `·s │ - │ a │ ·dus │ .` |
| Sa-mi spui. | 5 | ✓ | `·Sa │ - │ mi │ ·spui │ .` |
| Si-a luat haina. | 7 | ✓ | `·Si │ - │ a │ ·luat │ ·hai │ na │ .` |
| Intr-o zi. | 5 | ✓ | `·Intr │ - │ o │ ·zi │ .` |
| Da-mi-l! | 6 | ✓ | `·Da │ - │ mi │ - │ l │ !` |
| Dandu-i-le. | 7 | ✓ | `·Dan │ du │ - │ i │ - │ le │ .` |
| Sa-si ia haina. | 7 | ✓ | `·Sa │ - │ si │ ·ia │ ·hai │ na │ .` |
| S–a dus. | 5 | ✓ | `·S │ – │ a │ ·dus │ .` |
| S‑a dus. | 5 | ✗ | `·S │ ‐ │ a │ ·dus │ .` |
| S - a dus. | 5 | ✓ | `·S │ ·- │ ·a │ ·dus │ .` |
| Sa dus acasă. | 4 | ✓ | `·Sa │ ·dus │ ·acasă │ .` |
| S'a dus. | 5 | ✓ | `·S │ ' │ a │ ·dus │ .` |
| Într'o zi. | 5 | ✓ | `·Într │ ' │ o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 9 | ✓ | `·Ia │ ·cartea │ . │ ·I │ - │ a │ ·dat │ ·cartea │ .` |
| Casa sa. S-a dus acasă. | 9 | ✓ | `·Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·acasă │ .` |
| Merg la mare. L-a văzut. | 10 | ✓ | `·Mer │ g │ ·la │ ·mare │ . │ ·L │ - │ a │ ·văzut │ .` |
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
| a II-a oară | 6 | ✓ | `·a │ ·II │ - │ a │ ·o │ ară` |
| prim-ministru | 4 | ✓ | `·prim │ - │ ministr │ u` |
| după-amiază | 4 | ✓ | `·după │ - │ ami │ ază` |
| bună-dimineața | 6 | ✓ | `·bună │ - │ di │ mine │ a │ ța` |
| floarea-soarelui | 6 | ✓ | `·flo │ area │ - │ s │ oare │ lui` |
| e-mail | 3 | ✓ | `·e │ - │ mail` |
| ex-ministru | 4 | ✓ | `·ex │ - │ ministr │ u` |
| Coca-Cola | 3 | ✓ | `·Coca │ - │ Cola` |
| rămas-bun | 3 | ✓ | `·rămas │ - │ bun` |
| câine-lup | 4 | ✓ | `·câ │ ine │ - │ lup` |
| sud-vest | 3 | ✓ | `·sud │ - │ vest` |
| anti-COVID | 4 | ✓ | `·anti │ - │ CO │ VID` |
| la-la-la | 5 | ✓ | `·la │ - │ la │ - │ la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 17 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 21 | ✓ | `·Dacă │ ·l │ - │ a │ ș │ ·fi │ ·știu │ t │ , │ ·i │ - │ a │ ș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·du │ că │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 23 | ✓ | `·Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·aduc │ ă │ ·mâ │ ine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 22 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·gr │ ă │ bit │ ·să │ - │ i │ ·scrie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 16 | ✓ | `·Spune │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 15 | ✓ | `·De │ - │ a │ ·lungul │ ·an │ ilor │ , │ ·și │ - │ au │ ·construit │ ·singur │ i │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 18 | ✓ | `·Te │ - │ am │ ·că │ uta │ t │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 18 | ✓ | `·Ia │ - │ l │ ·de │ ·mână │ ·și │ ·du │ - │ l │ ·acasă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 19 | ✓ | `·Nu │ ·știu │ ·dacă │ ·mi │ - │ ar │ ·plă │ cea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·țară │ ·stră │ in │ ă │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 24 | ✓ | `· │ Ț │ i │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lăsa │ ·să │ - │ și │ ·facă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 5 | ✓ | `·Ș │ ti │ ința │ ·și │ ·țara` |
| Ştiinţa şi ţara | 5 | ✓ | `·Şti │ i │ nţa │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `·Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 10 | ✓ | `·Ș │ TI │ IN │ Ț │ A │ ·Ș │ I │ · │ Ț │ ARA` |
| fată față | 3 | ✓ | `·fa │ tă │ ·față` |
| pește peste | 3 | ✓ | `·pe │ ște │ ·peste` |
| mână mana | 2 | ✓ | `·mână │ ·mana` |
| rău rau | 2 | ✓ | `·rău │ ·rau` |
| Țepeș | 4 | ✓ | `· │ Ț │ epe │ ș` |
| Ţepeş | 3 | ✓ | `·Ţ │ epe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 5 | ✓ | `·Ș │ te │ fan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `·Mihai │ ·Eminescu` |
| Cluj-Napoca | 3 | ✓ | `·Cluj │ - │ Napoca` |
| Bistrița-Năsăud | 8 | ✓ | `·Bistri │ ța │ - │ N │ ă │ s │ ă │ ud` |
| Târgu Mureș | 4 | ✓ | `·Târgu │ ·Mur │ e │ ș` |
| Dunărea | 3 | ✓ | `·Du │ nă │ rea` |
| Munții Făgăraș | 7 | ✓ | `·Mun │ ții │ ·F │ ă │ gă │ ra │ ș` |
| Iași | 2 | ✓ | `·Ia │ și` |
| Timișoara | 1 | ✓ | `·Timișoara` |
| Constanța | 1 | ✓ | `·Constanța` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 5 | ✓ | `·12. │ 345 │ , │ 67 │ ·lei` |
| 1 decembrie 1918 | 3 | ✓ | `·1 │ ·decembrie │ ·1918` |
| ora 07:42 | 3 | ✓ | `·ora │ ·07 │ :42` |
| 3,5% | 2 | ✓ | `· │ 3,5%` |
| 2026-12-30 | 4 | ✓ | `·20 │ 26 │ -12- │ 30` |
| 1.000.000 | 2 | ✓ | `·1. │ 000.000` |
| a XX-a | 4 | ✓ | `·a │ ·XX │ - │ a` |
| Anul 2026 | 3 | ✓ | `·Anul │ ·20 │ 26` |
| tel. 0721 000 000 | 6 | ✓ | `·tel │ . │ ·07 │ 21 │ ·000 │ ·000` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 10 | ✓ | `·Art │ . │ ·5 │ ·alin │ . │ ·(2) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 7 | ✓ | `·O │ UG │ ·nr │ . │ ·155 │ /20 │ 24` |
| Monitorul Oficial al României, Partea I | 9 | ✓ | `·Monitor │ ul │ ·Oficial │ ·al │ ·României │ , │ ·Parte │ a │ ·I` |
| în termen de 30 de zile lucrătoare | 9 | ✓ | `·în │ ·termen │ ·de │ ·30 │ ·de │ ·zile │ ·lu │ cr │ ătoare` |
| Codul de procedură civilă | 6 | ✓ | `·Codul │ ·de │ ·procedur │ ă │ ·civil │ ă` |
| hotărârea definitivă și irevocabilă | 9 | ✓ | `·hotărâre │ a │ ·definitiv │ ă │ ·și │ ·i │ re │ voc │ abilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 9 | ✓ | `·Am │ ·făcut │ ·de │ plo │ y │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 8 | ✓ | `·fine │ - │ tu │ ning │ - │ ul │ ·model │ ului` |
| un meeting cu stakeholderii | 6 | ✓ | `·un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| click pe butonul de login | 6 | ✓ | `·click │ ·pe │ ·buton │ ul │ ·de │ ·login` |
| upload-ul fișierului | 7 | ✓ | `·upload │ - │ ul │ ·fi │ și │ er │ ului` |
| am dat push pe branch | 6 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·bran │ ch` |
| release-ul de vineri | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 2 | ✓ | `·de │ ·asemenea` |
| în ceea ce privește | 4 | ✓ | `·în │ ·ceea │ ·ce │ ·privește` |
| în conformitate cu | 3 | ✓ | `·în │ ·conformitate │ ·cu` |
| pe de altă parte | 4 | ✓ | `·pe │ ·de │ ·altă │ ·parte` |
| în același timp | 3 | ✓ | `·în │ ·același │ ·timp` |
| din ce în ce mai mult | 6 | ✓ | `·din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| cu toate acestea | 3 | ✓ | `·cu │ ·toate │ ·acestea` |
| în primul rând | 3 | ✓ | `·în │ ·primul │ ·rând` |
| la nivel național | 3 | ✓ | `·la │ ·nivel │ ·național` |
| în cazul în care | 4 | ✓ | `·în │ ·cazul │ ·în │ ·care` |
| Monitorul Oficial al României | 5 | ✓ | `·Monitor │ ul │ ·Oficial │ ·al │ ·României` |
| Uniunea Europeană | 2 | ✓ | `·Uniunea │ ·Europeană` |
| Banca Națională a României | 5 | ✓ | `·Banca │ ·Național │ ă │ ·a │ ·României` |
| Curtea Constituțională | 4 | ✓ | `·Curtea │ ·Constit │ u │ țională` |
| în termen de 30 de zile | 6 | ✓ | `·în │ ·termen │ ·de │ ·30 │ ·de │ ·zile` |
| potrivit legii | 2 | ✓ | `·potrivit │ ·legii` |
| s-a dus într-o zi la București | 10 | ✓ | `·s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·București` |
| De asemenea, s-a stabilit că nu e cazul. | 12 | ✓ | `·De │ ·asemenea │ , │ ·s │ - │ a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 14 | ✓ | `·În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·adăuga │ t │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 12 | ✓ | `·Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 14 | ✓ | `·Banca │ ·Național │ ă │ ·a │ ·României │ ·a │ ·men │ ți │ nut │ ·rata │ ·dob │ ân │ zii │ .` |
| Copiii învață la școală despre istoria țării. | 12 | ✓ | `·Copii │ i │ ·în │ va │ ță │ ·la │ ·școală │ ·despre │ ·istoria │ ·țări │ i │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 20 | ✓ | `·M │ â │ ine │ ·di │ mine │ a │ ță │ ·plec │ ăm │ ·spre │ ·mun │ te │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 13 | ✓ | `·Legea │ ·in │ tră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicar │ e │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 15 | ✓ | `·Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·re │ uș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 19 | ✓ | `·Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·di │ mine │ ți │ le │ ·aduc │ ·mire │ as │ ma │ ·stu │ f │ ului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `·the` |
| internationalization | 2 | ✓ | `·international │ ization` |
| doesn't | 3 | ✓ | `·doesn │ ' │ t` |
| Tokenization splits text into pieces. | 9 | ✓ | `·To │ ken │ ization │ ·split │ s │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 13 | ✓ | `·The │ ·quick │ ·brown │ · │ fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 11 | ✓ | `·Romania │ n │ ·use │ s │ ·five │ ·letters │ ·with │ ·dia │ cri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 18 | ✓ | `·de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 15 | ✓ | `·for │ ·( │ let │ ·i │ ·= │ ·0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 13 | ✓ | `·SE │ LECT │ ·* │ ·F │ ROM │ ·users │ ·W │ H │ ERE │ ·id │ ·= │ ·42 │ ;` |
| if err != nil { return err } | 12 | ✓ | `·if │ ·er │ r │ ·! │ = │ · │ nil │ ·{ │ ·return │ ·er │ r │ ·}` |
| <div class="container"> | 7 | ✓ | `·< │ div │ ·class │ =" │ conta │ iner │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 8 | ✗ | `·Ane │ xa │ ·nr │ . │ ·2 │ ·Tabel │ ul │ ·3` |
| →Indentat↵→pe două rânduri | 7 | ✗ | `·In │ den │ tat │ ·pe │ ·două │ ·rând │ uri` |
| Mulțumesc! 😊 | 7 | ✓ | `·Mul │ ț │ um │ esc │ ! │ · │ 😊` |
| CO₂ și H₂O | 6 | ✗ | `·CO │ 2 │ ·și │ ·H │ 2 │ O` |
| x² + y² = z² | 8 | ✗ | `·x │ 2 │ ·+ │ ·y │ 2 │ ·= │ ·z │ 2` |
| „citat” – «ghilimele» | 10 | ✓ | `·„ │ cita │ t │ ” │ ·– │ ·« │ ghi │ lim │ ele │ »` |
