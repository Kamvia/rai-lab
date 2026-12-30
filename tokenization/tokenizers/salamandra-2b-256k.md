# salamandra-2b-256k

Family: EU-35-lang · vocabulary `256,000` · **1933** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `·și` |
| pentru | 1 | ✓ | `·pentru` |
| România | 1 | ✓ | `·România` |
| București | 1 | ✓ | `·București` |
| guvernul | 1 | ✓ | `·guvernul` |
| oamenii | 1 | ✓ | `·oamenii` |
| frumoasă | 1 | ✓ | `·frumoasă` |
| întotdeauna | 1 | ✓ | `·întotdeauna` |
| calculator | 1 | ✓ | `·calculator` |
| dezvoltare | 1 | ✓ | `·dezvoltare` |
| învățământ | 1 | ✓ | `·învățământ` |
| sănătate | 1 | ✓ | `·sănătate` |
| mulțumesc | 2 | ✓ | `·mulț │ umesc` |
| țară | 1 | ✓ | `·țară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `·constitu │ țional │ itate` |
| neconstituționalitatea | 3 | ✓ | `·neconstitu │ țional │ itatea` |
| responsabilitatea | 2 | ✓ | `·responsabil │ itatea` |
| internaționalizare | 3 | ✓ | `·interna │ țion │ alizare` |
| antiinflaționist | 4 | ✓ | `·anti │ infla │ țion │ ist` |
| binecuvântare | 2 | ✓ | `·binecuvânt │ are` |
| nemaipomenit | 4 | ✓ | `·nem │ aip │ omen │ it` |
| dezinformare | 3 | ✓ | `·dez │ inform │ are` |
| autodeterminare | 2 | ✓ | `·autodetermin │ are` |
| electroalimentare | 3 | ✓ | `·electro │ aliment │ are` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 5 | ✓ | `·casă │ ·casa │ ·casei │ ·cas │ elor` |
| copil copilul copilului copiilor | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 6 | ✓ | `·frumos │ ·frumoasă │ ·frumo │ și │ ·frumo │ aselor` |
| lucrez lucrăm lucraserăm lucrând | 9 | ✓ | `·luc │ rez │ ·lucr │ ăm │ ·luc │ raser │ ăm │ ·lucr │ ând` |
| știu știm știuserăm știind | 8 | ✓ | `·știu │ ·ș │ tim │ ·ști │ user │ ăm │ ·ști │ ind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `·hot │ ără │ sc │ ·hotăr │ âm │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| țară țara țării țărilor | 5 | ✓ | `·țară │ ·țara │ ·țării │ ·ț │ ărilor` |
| pădure pădurea pădurii pădurilor | 10 | ✓ | `·pădure │ ·pă │ du │ rea │ ·pă │ du │ rii │ ·pă │ d │ urilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 7 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·vară │ .` |
| N-am timp acum. | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 7 | ✓ | `·Să │ - │ și │ ·ia │ ·ha │ ina │ .` |
| Spune-mi-o! | 7 | ✓ | `·Sp │ une │ - │ mi │ - │ o │ !` |
| Dându-i-le, a plecat. | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 7 | ✓ | `·Din │ tr │ - │ un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 6 | ✓ | `·M │ - │ aș │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 7 | ✓ | `·M │ - │ a │ ·sunat │ ·ase │ ară │ .` |
| Te-a căutat cineva. | 6 | ✓ | `·Te │ - │ a │ ·căutat │ ·cineva │ .` |
| L-au prins pe hoț. | 8 | ✓ | `·L │ - │ au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 7 | ✓ | `·I │ - │ au │ ·scris │ ·o │ ·scrisoare │ .` |
| Ne-a invitat la masă. | 7 | ✓ | `·Ne │ - │ a │ ·invitat │ ·la │ ·masă │ .` |
| V-a plăcut filmul? | 6 | ✓ | `·V │ - │ a │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 6 | ✓ | `·Le │ - │ am │ ·spus │ ·adevărul │ .` |
| Ți-am adus ceva. | 9 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ am │ ·adus │ ·ceva │ .` |
| Mi-ai promis. | 5 | ✓ | `·Mi │ - │ ai │ ·promis │ .` |
| S-au întâlnit la gară. | 8 | ✓ | `·S │ - │ au │ ·întâlnit │ ·la │ ·gar │ ă │ .` |
| Și-a cumpărat o mașină. | 11 | ✓ | `· │ ‹C8› │ ‹98› │ i │ - │ a │ ·cumpărat │ ·o │ ·maș │ ină │ .` |
| Și-au luat rămas-bun. | 11 | ✓ | `· │ ‹C8› │ ‹98› │ i │ - │ au │ ·luat │ ·rămas │ - │ bun │ .` |
| V-ați gândit bine? | 6 | ✓ | `·V │ - │ ați │ ·gândit │ ·bine │ ?` |
| Ne-ați ajutat mult. | 6 | ✓ | `·Ne │ - │ ați │ ·ajutat │ ·mult │ .` |
| L-ați văzut? | 5 | ✓ | `·L │ - │ ați │ ·văzut │ ?` |
| M-ați înțeles? | 5 | ✓ | `·M │ - │ ați │ ·înțeles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 7 | ✓ | `·Mi │ - │ l │ ·dai │ ·și │ ·mie │ ?` |
| Ți-o dau mâine. | 9 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ o │ ·dau │ ·mâine │ .` |
| I-l trimit azi. | 6 | ✓ | `·I │ - │ l │ ·trimit │ ·azi │ .` |
| Ni-l prezintă directorul. | 6 | ✓ | `·Ni │ - │ l │ ·prezintă │ ·directorul │ .` |
| Vi-l recomand. | 5 | ✓ | `·Vi │ - │ l │ ·recomand │ .` |
| Li-l arăt eu. | 6 | ✓ | `·Li │ - │ l │ ·arăt │ ·eu │ .` |
| Mi-i aduce fratele. | 6 | ✓ | `·Mi │ - │ i │ ·aduce │ ·fratele │ .` |
| Ți-le dau înapoi. | 9 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ le │ ·dau │ ·înapoi │ .` |
| Mi l-a dat ieri. | 7 | ✓ | `·Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| Ți l-am trimis. | 9 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ ·l │ - │ am │ ·trimis │ .` |
| Nu ți le-am dat. | 7 | ✓ | `·Nu │ ·ți │ ·le │ - │ am │ ·dat │ .` |
| Și l-a asumat. | 10 | ✓ | `· │ ‹C8› │ ‹98› │ i │ ·l │ - │ a │ ·as │ umat │ .` |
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
| N-aș zice asta. | 6 | ✓ | `·N │ - │ aș │ ·zice │ ·asta │ .` |
| N-o cunosc. | 5 | ✓ | `·N │ - │ o │ ·cunosc │ .` |
| N-are rost. | 5 | ✓ | `·N │ - │ are │ ·rost │ .` |
| Nu-i nimic. | 5 | ✓ | `·Nu │ - │ i │ ·nimic │ .` |
| Nu-l mai văd. | 6 | ✓ | `·Nu │ - │ l │ ·mai │ ·văd │ .` |
| Nu-mi place. | 5 | ✓ | `·Nu │ - │ mi │ ·place │ .` |
| Nu-ți face griji. | 6 | ✓ | `·Nu │ - │ ți │ ·face │ ·griji │ .` |
| Nu-s acasă. | 5 | ✓ | `·Nu │ - │ s │ ·acasă │ .` |
| N-o să meargă. | 6 | ✓ | `·N │ - │ o │ ·să │ ·meargă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 5 | ✓ | `·M │ - │ aș │ ·bucura │ .` |
| L-aș întreba. | 5 | ✓ | `·L │ - │ aș │ ·întreba │ .` |
| S-ar putea. | 5 | ✓ | `·S │ - │ ar │ ·putea │ .` |
| I-ar plăcea. | 5 | ✓ | `·I │ - │ ar │ ·plăcea │ .` |
| Ne-am duce dacă am putea. | 8 | ✓ | `·Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| V-ați supăra? | 6 | ✓ | `·V │ - │ ați │ ·sup │ ăra │ ?` |
| Să-mi spui tot. | 6 | ✓ | `·Să │ - │ mi │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 7 | ✓ | `·Să │ - │ ți │ ·fie │ ·de │ ·bine │ .` |
| Să-i spunem. | 5 | ✓ | `·Să │ - │ i │ ·spunem │ .` |
| Să-l chemăm. | 6 | ✓ | `·Să │ - │ l │ ·chem │ ăm │ .` |
| Să-și facă temele. | 7 | ✓ | `·Să │ - │ și │ ·facă │ ·tem │ ele │ .` |
| O să-l sun. | 6 | ✓ | `·O │ ·să │ - │ l │ ·sun │ .` |
| Am să-ți scriu. | 6 | ✓ | `·Am │ ·să │ - │ ți │ ·scriu │ .` |
| Hai s-o facem! | 6 | ✓ | `·Hai │ ·s │ - │ o │ ·facem │ !` |
| Ar fi bine s-o știi. | 8 | ✓ | `·Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·știi │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 5 | ✓ | `·Într │ - │ un │ ·an │ .` |
| Dintr-o dată. | 6 | ✓ | `·Din │ tr │ - │ o │ ·dată │ .` |
| Printr-un miracol. | 7 | ✓ | `·Prin │ tr │ - │ un │ ·mira │ col │ .` |
| Printr-o fereastră. | 7 | ✓ | `·Prin │ tr │ - │ o │ ·fere │ astră │ .` |
| Dintr-un motiv. | 6 | ✓ | `·Din │ tr │ - │ un │ ·motiv │ .` |
| De-a lungul râului. | 7 | ✓ | `·De │ - │ a │ ·lungul │ ·râ │ ului │ .` |
| Pe-a doua zi. | 6 | ✓ | `·Pe │ - │ a │ ·doua │ ·zi │ .` |
| De-a dreptul. | 5 | ✓ | `·De │ - │ a │ ·dreptul │ .` |
| De-un an. | 5 | ✓ | `·De │ - │ un │ ·an │ .` |
| Pe-un drum lung. | 6 | ✓ | `·Pe │ - │ un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 6 | ✓ | `·Câ │ te │ - │ o │ ·dată │ .` |
| Într-însul. | 6 | ✓ | `·Într │ - │ î │ ns │ ul │ .` |
| La-nceput a fost cuvântul. | 8 | ✓ | `·La │ - │ nce │ put │ ·a │ ·fost │ ·cuvântul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 6 | ✓ | `·Sp │ une │ - │ mi │ ·adevărul │ !` |
| Dă-mi-l! | 6 | ✓ | `·Dă │ - │ mi │ - │ l │ !` |
| Adu-mi-o aici. | 7 | ✓ | `·Adu │ - │ mi │ - │ o │ ·aici │ .` |
| Du-te acasă! | 5 | ✓ | `·Du │ - │ te │ ·acasă │ !` |
| Uită-te la mine. | 7 | ✓ | `·U │ ită │ - │ te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 6 | ✓ | `·Ia │ - │ l │ ·cu │ ·tine │ .` |
| Lasă-mă în pace. | 6 | ✓ | `·Lasă │ - │ mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 5 | ✓ | `·Fă │ - │ o │ ·acum │ .` |
| Spuneți-mi! | 6 | ✓ | `·Sp │ une │ ți │ - │ mi │ !` |
| Dați-mi-le! | 7 | ✓ | `·Da │ ți │ - │ mi │ - │ le │ !` |
| Zi-i ce vrei. | 6 | ✓ | `·Zi │ - │ i │ ·ce │ ·vrei │ .` |
| Las-o baltă. | 6 | ✓ | `·Las │ - │ o │ ·balt │ ă │ .` |
| Ajută-ne! | 5 | ✓ | `·Ajut │ ă │ - │ ne │ !` |
| Întoarce-te! | 6 | ✓ | `·În │ to │ arce │ - │ te │ !` |
| Gândește-te bine. | 7 | ✓ | `·G │ ânde │ ște │ - │ te │ ·bine │ .` |
| Spunându-mi asta, a plecat. | 10 | ✓ | `·Sp │ un │ ându │ - │ mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| Făcându-se seară. | 7 | ✓ | `·Fă │ c │ ându │ - │ se │ ·seară │ .` |
| Dându-și seama de greșeală. | 10 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·de │ ·gre │ șe │ ală │ .` |
| Fără a-l întreba. | 6 | ✓ | `·Fără │ ·a │ - │ l │ ·întreba │ .` |
| Înainte de a-și da seama. | 8 | ✓ | `·Înainte │ ·de │ ·a │ - │ și │ ·da │ ·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 7 | ✓ | `·D │ usu │ - │ s │ - │ a │ .` |
| Văzutu-l-am. | 8 | ✓ | `·Vă │ z │ utu │ - │ l │ - │ am │ .` |
| Fost-a odată ca niciodată. | 7 | ✓ | `·Fost │ - │ a │ ·odată │ ·ca │ ·niciodată │ .` |
| Inima-mi bate. | 6 | ✓ | `·In │ ima │ - │ mi │ ·bate │ .` |
| Mama-ți spune. | 5 | ✓ | `·Mama │ - │ ți │ ·spune │ .` |
| Casa-i mare. | 5 | ✓ | `·Casa │ - │ i │ ·mare │ .` |
| Uite-l! | 4 | ✓ | `·Uite │ - │ l │ !` |
| Iată-l! | 4 | ✓ | `·Iată │ - │ l │ !` |
| Iat-o! | 5 | ✓ | `·I │ at │ - │ o │ !` |
| Adu-ți aminte. | 5 | ✓ | `·Adu │ - │ ți │ ·aminte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 6 | ✓ | `·C │ - │ am │ ·zis │ ·eu │ .` |
| C-o să plouă. | 8 | ✓ | `·C │ - │ o │ ·să │ ·pl │ ou │ ă │ .` |
| Că-i frig. | 5 | ✓ | `·Că │ - │ i │ ·frig │ .` |
| De-aia am venit. | 6 | ✓ | `·De │ - │ aia │ ·am │ ·venit │ .` |
| D-aia. | 4 | ✓ | `·D │ - │ aia │ .` |
| De-acum înainte. | 5 | ✓ | `·De │ - │ acum │ ·înainte │ .` |
| Pe-acolo. | 5 | ✓ | `·Pe │ - │ ac │ olo │ .` |
| P-aici. | 4 | ✓ | `·P │ - │ aici │ .` |
| Ca-n povești. | 6 | ✓ | `·Ca │ - │ n │ ·pove │ ști │ .` |
| Pân-acum. | 5 | ✓ | `·P │ ân │ - │ acum │ .` |
| Mi-e foame. | 5 | ✓ | `·Mi │ - │ e │ ·foame │ .` |
| Ți-e dor de casă? | 10 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| Care-i problema? | 5 | ✓ | `·Care │ - │ i │ ·problema │ ?` |
| Ce-i asta? | 5 | ✓ | `·Ce │ - │ i │ ·asta │ ?` |
| Cine-a fost? | 5 | ✓ | `·Cine │ - │ a │ ·fost │ ?` |
| Unde-ai fost? | 5 | ✓ | `·Unde │ - │ ai │ ·fost │ ?` |
| Cum ți-a mers? | 6 | ✓ | `·Cum │ ·ți │ - │ a │ ·mers │ ?` |
| Când l-ai văzut? | 6 | ✓ | `·Când │ ·l │ - │ ai │ ·văzut │ ?` |
| Mi-s dragi. | 5 | ✓ | `·Mi │ - │ s │ ·dragi │ .` |
| Nu-i așa? | 5 | ✓ | `·Nu │ - │ i │ ·așa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 10 | ✓ | `·S │ - │ A │ ·D │ US │ ·AC │ AS │ ‹C4› │ ‹82› │ .` |
| ÎNTR-O ZI. | 6 | ✓ | `·ÎN │ TR │ - │ O │ ·ZI │ .` |
| s-a dus. | 5 | ✓ | `·s │ - │ a │ ·dus │ .` |
| Sa-mi spui. | 5 | ✓ | `·Sa │ - │ mi │ ·spui │ .` |
| Si-a luat haina. | 7 | ✓ | `·Si │ - │ a │ ·luat │ ·ha │ ina │ .` |
| Intr-o zi. | 5 | ✓ | `·Intr │ - │ o │ ·zi │ .` |
| Da-mi-l! | 6 | ✓ | `·Da │ - │ mi │ - │ l │ !` |
| Dandu-i-le. | 7 | ✓ | `·D │ andu │ - │ i │ - │ le │ .` |
| Sa-si ia haina. | 7 | ✓ | `·Sa │ - │ si │ ·ia │ ·ha │ ina │ .` |
| S–a dus. | 5 | ✓ | `·S │ – │ a │ ·dus │ .` |
| S‑a dus. | 5 | ✓ | `·S │ ‑ │ a │ ·dus │ .` |
| S - a dus. | 5 | ✓ | `·S │ ·- │ ·a │ ·dus │ .` |
| Sa dus acasă. | 4 | ✓ | `·Sa │ ·dus │ ·acasă │ .` |
| S'a dus. | 5 | ✓ | `·S │ ' │ a │ ·dus │ .` |
| Într'o zi. | 5 | ✓ | `·Într │ ' │ o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 9 | ✓ | `·Ia │ ·cartea │ . │ ·I │ - │ a │ ·dat │ ·cartea │ .` |
| Casa sa. S-a dus acasă. | 9 | ✓ | `·Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·acasă │ .` |
| Merg la mare. L-a văzut. | 9 | ✓ | `·Merg │ ·la │ ·mare │ . │ ·L │ - │ a │ ·văzut │ .` |
| Mama. M-am dus. | 7 | ✓ | `·Mama │ . │ ·M │ - │ am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 9 | ✓ | `·Ne │ a │ ·Ion │ . │ ·Ne │ - │ a │ ·sunat │ .` |
| Vă rog. V-a sunat cineva. | 9 | ✓ | `·Vă │ ·rog │ . │ ·V │ - │ a │ ·sunat │ ·cineva │ .` |
| Sau poate. S-au dus. | 8 | ✓ | `·Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 8 | ✓ | `·Ce │ ai │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 8 | ✓ | `·Mai │ ·vino │ . │ ·M │ - │ ai │ ·uitat │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 3 | ✓ | `·nord │ - │ est` |
| Cluj-Napoca | 3 | ✓ | `·Cluj │ - │ Napoca` |
| a II-a oară | 5 | ✓ | `·a │ ·II │ - │ a │ ·oară` |
| prim-ministru | 3 | ✓ | `·prim │ - │ ministru` |
| după-amiază | 4 | ✓ | `·după │ - │ amia │ ză` |
| bună-dimineața | 5 | ✓ | `·bună │ - │ dim │ inea │ ța` |
| floarea-soarelui | 5 | ✓ | `·flo │ area │ - │ so │ arelui` |
| e-mail | 3 | ✓ | `·e │ - │ mail` |
| ex-ministru | 3 | ✓ | `·ex │ - │ ministru` |
| Coca-Cola | 3 | ✓ | `·Coca │ - │ Cola` |
| rămas-bun | 3 | ✓ | `·rămas │ - │ bun` |
| câine-lup | 4 | ✓ | `·câ │ ine │ - │ lup` |
| sud-vest | 3 | ✓ | `·sud │ - │ vest` |
| anti-COVID | 3 | ✓ | `·anti │ - │ COVID` |
| la-la-la | 5 | ✓ | `·la │ - │ la │ - │ la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 17 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 18 | ✓ | `·Dacă │ ·l │ - │ aș │ ·fi │ ·ști │ ut │ , │ ·i │ - │ aș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 21 | ✓ | `·Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 21 | ✓ | `·D │ ându │ - │ și │ ·seama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·gră │ bit │ ·să │ - │ i │ ·scrie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 16 | ✓ | `·Sp │ une │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·griji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 13 | ✓ | `·De │ - │ a │ ·lungul │ ·anilor │ , │ ·și │ - │ au │ ·construit │ ·singuri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 16 | ✓ | `·Te │ - │ am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 18 | ✓ | `·Ia │ - │ l │ ·de │ ·mână │ ·și │ ·du │ - │ l │ ·acasă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 17 | ✓ | `·Nu │ ·știu │ ·dacă │ ·mi │ - │ ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·țară │ ·stră │ ină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 25 | ✓ | `· │ ‹C8› │ ‹9A› │ i │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lăsa │ ·să │ - │ și │ ·facă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 7 | ✓ | `· │ ‹C8› │ ‹98› │ tiin │ ța │ ·și │ ·țara` |
| Ştiinţa şi ţara | 4 | ✓ | `·Ştiin │ ţa │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `·Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 16 | ✓ | `· │ ‹C8› │ ‹98› │ T │ IIN │ ‹C8› │ ‹9A› │ A │ · │ ‹C8› │ ‹98› │ I │ · │ ‹C8› │ ‹9A› │ ARA` |
| fată față | 2 | ✓ | `·fată │ ·față` |
| pește peste | 3 | ✓ | `·pe │ ște │ ·peste` |
| mână mana | 2 | ✓ | `·mână │ ·mana` |
| rău rau | 2 | ✓ | `·rău │ ·rau` |
| Țepeș | 6 | ✓ | `· │ ‹C8› │ ‹9A› │ e │ pe │ ș` |
| Ţepeş | 6 | ✓ | `· │ ‹C5› │ ‹A2› │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 6 | ✓ | `· │ ‹C8› │ ‹98› │ tefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `·Mihai │ ·Eminescu` |
| Cluj-Napoca | 3 | ✓ | `·Cluj │ - │ Napoca` |
| Bistrița-Năsăud | 7 | ✓ | `·Bistri │ ța │ - │ N │ ă │ să │ ud` |
| Târgu Mureș | 2 | ✓ | `·Târgu │ ·Mureș` |
| Dunărea | 3 | ✓ | `·Dun │ ă │ rea` |
| Munții Făgăraș | 6 | ✓ | `·Mun │ ții │ ·F │ ăg │ ăra │ ș` |
| Iași | 1 | ✓ | `·Iași` |
| Timișoara | 1 | ✓ | `·Timișoara` |
| Constanța | 1 | ✓ | `·Constanța` |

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
| OUG nr. 155/2024 | 13 | ✓ | `·O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 7 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 10 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucr │ ătoare` |
| Codul de procedură civilă | 4 | ✓ | `·Codul │ ·de │ ·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 8 | ✓ | `·hotărârea │ ·definitiv │ ă │ ·și │ ·i │ rev │ oc │ abilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `·Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 8 | ✓ | `·fine │ - │ tun │ ing │ - │ ul │ ·model │ ului` |
| un meeting cu stakeholderii | 6 | ✓ | `·un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| click pe butonul de login | 6 | ✓ | `·click │ ·pe │ ·but │ onul │ ·de │ ·login` |
| upload-ul fișierului | 7 | ✓ | `·upload │ - │ ul │ ·fi │ ș │ ier │ ului` |
| am dat push pe branch | 5 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·branch` |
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
| Monitorul Oficial al României | 4 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României` |
| Uniunea Europeană | 2 | ✓ | `·Uniunea │ ·Europeană` |
| Banca Națională a României | 4 | ✓ | `·Banca │ ·Națională │ ·a │ ·României` |
| Curtea Constituțională | 3 | ✓ | `·Curtea │ ·Constitu │ țională` |
| în termen de 30 de zile | 8 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| potrivit legii | 2 | ✓ | `·potrivit │ ·legii` |
| s-a dus într-o zi la București | 10 | ✓ | `·s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·București` |
| De asemenea, s-a stabilit că nu e cazul. | 12 | ✓ | `·De │ ·asemenea │ , │ ·s │ - │ a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 13 | ✓ | `·În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·adăugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 12 | ✓ | `·Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 11 | ✓ | `·Banca │ ·Națională │ ·a │ ·României │ ·a │ ·men │ ținut │ ·rata │ ·dobân │ zii │ .` |
| Copiii învață la școală despre istoria țării. | 10 | ✓ | `·Cop │ iii │ ·înva │ ță │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 15 | ✓ | `·Mâ │ ine │ ·diminea │ ță │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 12 | ✓ | `·Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·public │ are │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 14 | ✓ | `·Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 18 | ✓ | `·Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·dim │ ine │ țile │ ·aduc │ ·mire │ as │ ma │ ·st │ uf │ ului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `·the` |
| internationalization | 2 | ✓ | `·internation │ alization` |
| doesn't | 3 | ✓ | `·doesn │ ' │ t` |
| Tokenization splits text into pieces. | 8 | ✓ | `·Token │ ization │ ·spl │ its │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 12 | ✓ | `·The │ ·quick │ ·brown │ ·fo │ x │ ·jum │ ps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 9 | ✓ | `·Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·dia │ crit │ ics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 16 | ✓ | `·def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 15 | ✓ | `·for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 11 | ✓ | `·SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 8 | ✓ | `·if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 6 | ✓ | `·< │ div │ ·class │ =" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 10 | ✓ | `·Anexa │ ·nr │ . │ · │ 2 │ ············ │ Tabel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 9 | ✓ | `· │ ‹09› │ Ind │ entat │ ‹0A› │ ‹09› │ pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 9 | ✓ | `·Mul │ ț │ umesc │ ! │ · │ ‹F0› │ ‹9F› │ ‹98› │ ‹8A›` |
| CO₂ și H₂O | 10 | ✓ | `·CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| x² + y² = z² | 8 | ✓ | `·x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 11 | ✓ | `·„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ im │ ele │ »` |
