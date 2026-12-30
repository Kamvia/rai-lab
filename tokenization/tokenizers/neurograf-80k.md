# neurograf-80k

Family: RO-native-patched · vocabulary `80,192` · **1568** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 1 | ✓ | `pentru` |
| România | 1 | ✓ | `România` |
| București | 1 | ✓ | `București` |
| guvernul | 2 | ✓ | `guver │ nul` |
| oamenii | 1 | ✓ | `oamenii` |
| frumoasă | 2 | ✓ | `frum │ oasă` |
| întotdeauna | 2 | ✓ | `în │ totdeauna` |
| calculator | 2 | ✓ | `calcul │ ator` |
| dezvoltare | 1 | ✓ | `dezvoltare` |
| învățământ | 2 | ✓ | `învăță │ mânt` |
| sănătate | 2 | ✓ | `sănă │ tate` |
| mulțumesc | 2 | ✓ | `mul │ țumesc` |
| țară | 1 | ✓ | `țară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `con │ stitu │ ționalitate` |
| neconstituționalitatea | 4 | ✓ | `ne │ con │ stitu │ ționalitatea` |
| responsabilitatea | 2 | ✓ | `responsa │ bilitatea` |
| internaționalizare | 3 | ✓ | `interna │ ționali │ zare` |
| antiinflaționist | 3 | ✓ | `anti │ infla │ ționist` |
| binecuvântare | 3 | ✓ | `bine │ cuvân │ tare` |
| nemaipomenit | 4 | ✓ | `ne │ mai │ pomeni │ t` |
| dezinformare | 3 | ✓ | `dez │ in │ formare` |
| autodeterminare | 3 | ✓ | `auto │ deter │ minare` |
| electroalimentare | 3 | ✓ | `electro │ ali │ mentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 4 | ✓ | `casă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 6 | ✓ | `lu │ crez │ ·lucrăm │ ·lucra │ serăm │ ·lucrând` |
| știu știm știuserăm știind | 6 | ✓ | `știu │ ·știm │ ·ști │ us │ erăm │ ·știind` |
| hotărăsc hotărâm hotărâserăm hotărând | 9 | ✓ | `ho │ tă │ răsc │ ·hotărâ │ m │ ·hotărâ │ serăm │ ·hotăr │ ând` |
| țară țara țării țărilor | 4 | ✓ | `țară │ ·țara │ ·țării │ ·țărilor` |
| pădure pădurea pădurii pădurilor | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| N-am timp acum. | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 5 | ✓ | `Să │ -și │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 5 | ✓ | `Dintr │ -un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 5 | ✓ | `M │ -aș │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| Te-a căutat cineva. | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| L-au prins pe hoț. | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoț │ .` |
| I-au scris o scrisoare. | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| Ne-a invitat la masă. | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| V-a plăcut filmul? | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| Ți-am adus ceva. | 5 | ✓ | `Ți │ -am │ ·adus │ ·ceva │ .` |
| Mi-ai promis. | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| S-au întâlnit la gară. | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| Și-a cumpărat o mașină. | 6 | ✓ | `Și │ -a │ ·cumpărat │ ·o │ ·mașină │ .` |
| Și-au luat rămas-bun. | 6 | ✓ | `Și │ -au │ ·luat │ ·rămas │ -bun │ .` |
| V-ați gândit bine? | 5 | ✓ | `V │ -ați │ ·gândit │ ·bine │ ?` |
| Ne-ați ajutat mult. | 5 | ✓ | `Ne │ -ați │ ·ajutat │ ·mult │ .` |
| L-ați văzut? | 4 | ✓ | `L │ -ați │ ·văzut │ ?` |
| M-ați înțeles? | 4 | ✓ | `M │ -ați │ ·înțeles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| Ți-o dau mâine. | 5 | ✓ | `Ți │ -o │ ·dau │ ·mâine │ .` |
| I-l trimit azi. | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| Ni-l prezintă directorul. | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| Vi-l recomand. | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| Li-l arăt eu. | 5 | ✓ | `Li │ -l │ ·arăt │ ·eu │ .` |
| Mi-i aduce fratele. | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| Ți-le dau înapoi. | 5 | ✓ | `Ți │ -le │ ·dau │ ·înapoi │ .` |
| Mi l-a dat ieri. | 6 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·ieri │ .` |
| Ți l-am trimis. | 5 | ✓ | `Ți │ ·l │ -am │ ·trimis │ .` |
| Nu ți le-am dat. | 6 | ✓ | `Nu │ ·ți │ ·le │ -am │ ·dat │ .` |
| Și l-a asumat. | 5 | ✓ | `Și │ ·l │ -a │ ·asumat │ .` |
| Să mi-l dai. | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| Nu mi-o mai cere. | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 4 | ✓ | `N │ -am │ ·înțeles │ .` |
| N-a venit nimeni. | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| N-au plecat încă. | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| N-ai dreptate. | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| N-ați auzit? | 4 | ✓ | `N │ -ați │ ·auzit │ ?` |
| N-aș zice asta. | 5 | ✓ | `N │ -aș │ ·zice │ ·asta │ .` |
| N-o cunosc. | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| N-are rost. | 4 | ✓ | `N │ -are │ ·rost │ .` |
| Nu-i nimic. | 4 | ✓ | `Nu │ -i │ ·nimic │ .` |
| Nu-l mai văd. | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| Nu-mi place. | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| Nu-ți face griji. | 5 | ✓ | `Nu │ -ți │ ·face │ ·griji │ .` |
| Nu-s acasă. | 4 | ✓ | `Nu │ -s │ ·acasă │ .` |
| N-o să meargă. | 5 | ✓ | `N │ -o │ ·să │ ·meargă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 4 | ✓ | `M │ -aș │ ·bucura │ .` |
| L-aș întreba. | 4 | ✓ | `L │ -aș │ ·întreba │ .` |
| S-ar putea. | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| I-ar plăcea. | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| Ne-am duce dacă am putea. | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| V-ați supăra? | 4 | ✓ | `V │ -ați │ ·supăra │ ?` |
| Să-mi spui tot. | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 6 | ✓ | `Să │ -ți │ ·fie │ ·de │ ·bine │ .` |
| Să-i spunem. | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| Să-l chemăm. | 5 | ✓ | `Să │ -l │ ·che │ măm │ .` |
| Să-și facă temele. | 5 | ✓ | `Să │ -și │ ·facă │ ·temele │ .` |
| O să-l sun. | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| Am să-ți scriu. | 5 | ✓ | `Am │ ·să │ -ți │ ·scriu │ .` |
| Hai s-o facem! | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| Ar fi bine s-o știi. | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·știi │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 4 | ✓ | `Într │ -un │ ·an │ .` |
| Dintr-o dată. | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| Printr-un miracol. | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| Printr-o fereastră. | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| Dintr-un motiv. | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| De-a lungul râului. | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| Pe-a doua zi. | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| De-a dreptul. | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| De-un an. | 4 | ✓ | `De │ -un │ ·an │ .` |
| Pe-un drum lung. | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| Într-însul. | 4 | ✓ | `Într │ -în │ sul │ .` |
| La-nceput a fost cuvântul. | 6 | ✓ | `La │ -nceput │ ·a │ ·fost │ ·cuvântul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| Dă-mi-l! | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| Adu-mi-o aici. | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| Du-te acasă! | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| Uită-te la mine. | 5 | ✓ | `Uită │ -te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| Lasă-mă în pace. | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| Spuneți-mi! | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| Dați-mi-le! | 4 | ✓ | `Dați │ -mi │ -le │ !` |
| Zi-i ce vrei. | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| Las-o baltă. | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| Ajută-ne! | 3 | ✓ | `Ajută │ -ne │ !` |
| Întoarce-te! | 4 | ✓ | `În │ toarce │ -te │ !` |
| Gândește-te bine. | 5 | ✓ | `G │ ândește │ -te │ ·bine │ .` |
| Spunându-mi asta, a plecat. | 8 | ✓ | `Spun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| Făcându-se seară. | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| Dându-și seama de greșeală. | 7 | ✓ | `D │ ându │ -și │ ·seama │ ·de │ ·greșeală │ .` |
| Fără a-l întreba. | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| Înainte de a-și da seama. | 7 | ✓ | `Înainte │ ·de │ ·a │ -și │ ·da │ ·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| Văzutu-l-am. | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| Fost-a odată ca niciodată. | 6 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| Inima-mi bate. | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| Mama-ți spune. | 4 | ✓ | `Mama │ -ți │ ·spune │ .` |
| Casa-i mare. | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| Uite-l! | 3 | ✓ | `Uite │ -l │ !` |
| Iată-l! | 3 | ✓ | `Iată │ -l │ !` |
| Iat-o! | 4 | ✓ | `I │ at │ -o │ !` |
| Adu-ți aminte. | 5 | ✓ | `A │ du │ -ți │ ·aminte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| C-o să plouă. | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| Că-i frig. | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| De-aia am venit. | 5 | ✓ | `De │ -aia │ ·am │ ·venit │ .` |
| D-aia. | 3 | ✓ | `D │ -aia │ .` |
| De-acum înainte. | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| Pe-acolo. | 3 | ✓ | `Pe │ -acolo │ .` |
| P-aici. | 3 | ✓ | `P │ -aici │ .` |
| Ca-n povești. | 4 | ✓ | `Ca │ -n │ ·povești │ .` |
| Pân-acum. | 4 | ✓ | `P │ ân │ -acum │ .` |
| Mi-e foame. | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| Ți-e dor de casă? | 6 | ✓ | `Ți │ -e │ ·dor │ ·de │ ·casă │ ?` |
| Care-i problema? | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| Ce-i asta? | 4 | ✓ | `Ce │ -i │ ·asta │ ?` |
| Cine-a fost? | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| Unde-ai fost? | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| Cum ți-a mers? | 5 | ✓ | `Cum │ ·ți │ -a │ ·mers │ ?` |
| Când l-ai văzut? | 5 | ✓ | `Când │ ·l │ -ai │ ·văzut │ ?` |
| Mi-s dragi. | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| Nu-i așa? | 4 | ✓ | `Nu │ -i │ ·așa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 7 | ✓ | `S │ -A │ ·D │ US │ ·AC │ ASĂ │ .` |
| ÎNTR-O ZI. | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| s-a dus. | 4 | ✓ | `s │ -a │ ·dus │ .` |
| Sa-mi spui. | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| Si-a luat haina. | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| Intr-o zi. | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| Da-mi-l! | 4 | ✓ | `Da │ -mi │ -l │ !` |
| Dandu-i-le. | 5 | ✓ | `Dan │ du │ -i │ -le │ .` |
| Sa-si ia haina. | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| S–a dus. | 4 | ✓ | `S │ –a │ ·dus │ .` |
| S‑a dus. | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| S - a dus. | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| Sa dus acasă. | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| S'a dus. | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| Într'o zi. | 4 | ✓ | `Într │ 'o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| Casa sa. S-a dus acasă. | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| Merg la mare. L-a văzut. | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| Mama. M-am dus. | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 7 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| Vă rog. V-a sunat cineva. | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| Sau poate. S-au dus. | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 6 | ✓ | `Ceai │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 3 | ✓ | `n │ ord │ -est` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| a II-a oară | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| prim-ministru | 2 | ✓ | `prim │ -ministru` |
| după-amiază | 2 | ✓ | `după │ -amiază` |
| bună-dimineața | 3 | ✓ | `bună │ -diminea │ ța` |
| floarea-soarelui | 3 | ✓ | `flo │ area │ -soarelui` |
| e-mail | 2 | ✓ | `e │ -mail` |
| ex-ministru | 2 | ✓ | `ex │ -ministru` |
| Coca-Cola | 3 | ✓ | `C │ oca │ -Cola` |
| rămas-bun | 3 | ✓ | `ră │ mas │ -bun` |
| câine-lup | 4 | ✓ | `câ │ ine │ -lu │ p` |
| sud-vest | 2 | ✓ | `sud │ -vest` |
| anti-COVID | 2 | ✓ | `anti │ -COVID` |
| la-la-la | 3 | ✓ | `la │ -la │ -la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 14 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 15 | ✓ | `Dacă │ ·l │ -aș │ ·fi │ ·știut │ , │ ·i │ -aș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 17 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâine │ , │ ·dar │ ·n │ -a │ ·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 16 | ✓ | `D │ ându │ -și │ ·seama │ ·că │ ·n │ -are │ ·timp │ , │ ·s │ -a │ ·grăbit │ ·să │ -i │ ·scrie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·și │ ·nu │ -ți │ ·mai │ ·face │ ·griji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 11 | ✓ | `De │ -a │ ·lungul │ ·anilor │ , │ ·și │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 14 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 15 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·și │ ·du │ -l │ ·acasă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 14 | ✓ | `Nu │ ·știu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·țară │ ·străină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 19 | ✓ | `Ți │ -am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -și │ ·facă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 3 | ✓ | `Știința │ ·și │ ·țara` |
| Ştiinţa şi ţara | 3 | ✓ | `Știința │ ·și │ ·țara` |
| Stiinta si tara | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 6 | ✓ | `ȘTI │ IN │ ȚA │ ·ȘI │ ·Ț │ ARA` |
| fată față | 2 | ✓ | `fată │ ·față` |
| pește peste | 2 | ✓ | `pește │ ·peste` |
| mână mana | 2 | ✓ | `mână │ ·mana` |
| rău rau | 2 | ✓ | `rău │ ·rau` |
| Țepeș | 3 | ✓ | `Ț │ e │ peș` |
| Ţepeş | 3 | ✓ | `Ț │ e │ peș` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 3 | ✓ | `Ștefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `Mihai │ ·Eminescu` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| Bistrița-Năsăud | 3 | ✓ | `Bi │ strița │ -Năsăud` |
| Târgu Mureș | 3 | ✓ | `Târ │ gu │ ·Mureș` |
| Dunărea | 1 | ✓ | `Dunărea` |
| Munții Făgăraș | 3 | ✓ | `Mun │ ții │ ·Făgăraș` |
| Iași | 1 | ✓ | `Iași` |
| Timișoara | 1 | ✓ | `Timișoara` |
| Constanța | 1 | ✓ | `Constanța` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 7 | ✓ | `12 │ . │ 34 │ 5 │ , │ 67 │ ·lei` |
| 1 decembrie 1918 | 5 | ✓ | `1 │ ·decembrie │ · │ 19 │ 18` |
| ora 07:42 | 5 | ✓ | `ora │ · │ 07 │ : │ 42` |
| 3,5% | 4 | ✓ | `3 │ , │ 5 │ %` |
| 2026-12-30 | 6 | ✓ | `20 │ 26 │ - │ 12 │ - │ 30` |
| 1.000.000 | 7 | ✓ | `1 │ . │ 00 │ 0 │ . │ 00 │ 0` |
| a XX-a | 3 | ✓ | `a │ ·XX │ -a` |
| Anul 2026 | 4 | ✓ | `Anul │ · │ 20 │ 26` |
| tel. 0721 000 000 | 11 | ✓ | `tel │ . │ · │ 07 │ 21 │ · │ 00 │ 0 │ · │ 00 │ 0` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 9 | ✓ | `OUG │ ·nr │ . │ · │ 15 │ 5 │ / │ 20 │ 24` |
| Monitorul Oficial al României, Partea I | 7 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 8 | ✓ | `în │ ·termen │ ·de │ · │ 30 │ ·de │ ·zile │ ·lucrătoare` |
| Codul de procedură civilă | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 6 | ✓ | `ho │ tărâ │ rea │ ·definitivă │ ·și │ ·irevocabilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 8 | ✓ | `Am │ ·făcut │ ·dep │ loy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| un meeting cu stakeholderii | 7 | ✓ | `un │ ·meeting │ ·cu │ ·sta │ ke │ hol │ derii` |
| click pe butonul de login | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| upload-ul fișierului | 4 | ✓ | `uploa │ d │ -ul │ ·fișierului` |
| am dat push pe branch | 6 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·bran │ ch` |
| release-ul de vineri | 5 | ✓ | `re │ lease │ -ul │ ·de │ ·vineri` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 2 | ✓ | `de │ ·asemenea` |
| în ceea ce privește | 4 | ✓ | `în │ ·ceea │ ·ce │ ·privește` |
| în conformitate cu | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| pe de altă parte | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| în același timp | 3 | ✓ | `în │ ·același │ ·timp` |
| din ce în ce mai mult | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| cu toate acestea | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| în primul rând | 3 | ✓ | `în │ ·primul │ ·rând` |
| la nivel național | 3 | ✓ | `la │ ·nivel │ ·național` |
| în cazul în care | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| Monitorul Oficial al României | 4 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României` |
| Uniunea Europeană | 2 | ✓ | `Uniunea │ ·Europeană` |
| Banca Națională a României | 4 | ✓ | `Banca │ ·Națională │ ·a │ ·României` |
| Curtea Constituțională | 2 | ✓ | `Curtea │ ·Constituțională` |
| în termen de 30 de zile | 7 | ✓ | `în │ ·termen │ ·de │ · │ 30 │ ·de │ ·zile` |
| potrivit legii | 2 | ✓ | `potrivit │ ·legii` |
| s-a dus într-o zi la București | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·București` |
| De asemenea, s-a stabilit că nu e cazul. | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 12 | ✓ | `Mâine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 12 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reușim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 4 | ✓ | `interna │ tiona │ liza │ tion` |
| doesn't | 4 | ✓ | `do │ es │ n │ 't` |
| Tokenization splits text into pieces. | 10 | ✓ | `Tok │ eni │ zation │ ·split │ s │ ·text │ ·into │ ·pie │ ces │ .` |
| The quick brown fox jumps over the lazy dog. | 14 | ✓ | `The │ ·quick │ ·bro │ wn │ ·fo │ x │ ·ju │ mps │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 10 | ✓ | `Romanian │ ·uses │ ·fi │ ve │ ·let │ ters │ ·with │ ·diacri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 17 | ✓ | `de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 15 | ✓ | `SE │ LE │ CT │ ·* │ ·F │ ROM │ ·users │ ·W │ HE │ RE │ ·id │ ·= │ · │ 42 │ ;` |
| if err != nil { return err } | 12 | ✓ | `if │ ·er │ r │ ·! │ = │ ·ni │ l │ ·{ │ ·return │ ·er │ r │ ·}` |
| <div class="container"> | 7 | ✓ | `< │ div │ ·class │ =" │ conta │ iner │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 19 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ · │ · │ · │ · │ · │ · │ · │ · │ · │ · │ · │ ·Tabelul │ · │ 3` |
| →Indentat↵→pe două rânduri | 9 | ✓ | `→ │ In │ den │ tat │ ↵ │ → │ pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 3 | ✓ | `Mulțumesc │ ! │ ·😊` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 8 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ ghi │ limele │ »` |
