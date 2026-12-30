# bpe-64k-ro70

Family: RO-native · vocabulary `64,000` · **1633** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 1 | ✓ | `pentru` |
| România | 1 | ✓ | `România` |
| București | 1 | ✓ | `București` |
| guvernul | 2 | ✓ | `guvern │ ul` |
| oamenii | 2 | ✓ | `o │ amenii` |
| frumoasă | 2 | ✓ | `fru │ moasă` |
| întotdeauna | 2 | ✓ | `înt │ otdeauna` |
| calculator | 2 | ✓ | `calcul │ ator` |
| dezvoltare | 2 | ✓ | `dezvol │ tare` |
| învățământ | 4 | ✓ | `în │ vă │ țăm │ ânt` |
| sănătate | 2 | ✓ | `sănăt │ ate` |
| mulțumesc | 2 | ✓ | `mul │ țumesc` |
| țară | 2 | ✓ | `ț │ ară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `con │ stitu │ ționalitate` |
| neconstituționalitatea | 5 | ✓ | `ne │ con │ stitu │ țion │ alitatea` |
| responsabilitatea | 2 | ✓ | `responsabil │ itatea` |
| internaționalizare | 3 | ✓ | `intern │ ațion │ alizare` |
| antiinflaționist | 5 | ✓ | `anti │ inf │ la │ țion │ ist` |
| binecuvântare | 3 | ✓ | `bine │ cuvânt │ are` |
| nemaipomenit | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| dezinformare | 3 | ✓ | `dez │ inform │ are` |
| autodeterminare | 4 | ✓ | `aut │ ode │ termin │ are` |
| electroalimentare | 3 | ✓ | `elect │ ro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 5 | ✓ | `cop │ il │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 6 | ✓ | `f │ rumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·lucra │ ser │ ăm │ ·lucrând` |
| știu știm știuserăm știind | 7 | ✓ | `ști │ u │ ·știm │ ·ști │ user │ ăm │ ·știind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| țară țara țării țărilor | 5 | ✓ | `ț │ ară │ ·țara │ ·țării │ ·țărilor` |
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
| Dintr-un oraș mic. | 6 | ✓ | `Din │ tr │ -un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 5 | ✓ | `M │ -aș │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| Te-a căutat cineva. | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| L-au prins pe hoț. | 7 | ✓ | `L │ -au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 6 | ✓ | `I │ -au │ ·scris │ ·o │ ·scrisoare │ .` |
| Ne-a invitat la masă. | 6 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·masă │ .` |
| V-a plăcut filmul? | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| Ți-am adus ceva. | 5 | ✓ | `Ți │ -am │ ·adus │ ·ceva │ .` |
| Mi-ai promis. | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| S-au întâlnit la gară. | 6 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gară │ .` |
| Și-a cumpărat o mașină. | 6 | ✓ | `Și │ -a │ ·cumpărat │ ·o │ ·mașină │ .` |
| Și-au luat rămas-bun. | 7 | ✓ | `Și │ -au │ ·luat │ ·rămas │ -b │ un │ .` |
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
| V-ați supăra? | 5 | ✓ | `V │ -ați │ ·sup │ ăra │ ?` |
| Să-mi spui tot. | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 6 | ✓ | `Să │ -ți │ ·fie │ ·de │ ·bine │ .` |
| Să-i spunem. | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| Să-l chemăm. | 5 | ✓ | `Să │ -l │ ·chem │ ăm │ .` |
| Să-și facă temele. | 5 | ✓ | `Să │ -și │ ·facă │ ·temele │ .` |
| O să-l sun. | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| Am să-ți scriu. | 5 | ✓ | `Am │ ·să │ -ți │ ·scriu │ .` |
| Hai s-o facem! | 5 | ✓ | `Hai │ ·s │ -o │ ·facem │ !` |
| Ar fi bine s-o știi. | 7 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ -o │ ·știi │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 4 | ✓ | `Într │ -un │ ·an │ .` |
| Dintr-o dată. | 5 | ✓ | `Din │ tr │ -o │ ·dată │ .` |
| Printr-un miracol. | 5 | ✓ | `Prin │ tr │ -un │ ·miracol │ .` |
| Printr-o fereastră. | 5 | ✓ | `Prin │ tr │ -o │ ·fereastră │ .` |
| Dintr-un motiv. | 5 | ✓ | `Din │ tr │ -un │ ·motiv │ .` |
| De-a lungul râului. | 5 | ✓ | `De │ -a │ ·lungul │ ·râului │ .` |
| Pe-a doua zi. | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| De-a dreptul. | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| De-un an. | 4 | ✓ | `De │ -un │ ·an │ .` |
| Pe-un drum lung. | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| Într-însul. | 4 | ✓ | `Într │ -în │ sul │ .` |
| La-nceput a fost cuvântul. | 7 | ✓ | `La │ -n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| Dă-mi-l! | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| Adu-mi-o aici. | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| Du-te acasă! | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| Uită-te la mine. | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| Lasă-mă în pace. | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| Spuneți-mi! | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| Dați-mi-le! | 5 | ✓ | `D │ ați │ -mi │ -le │ !` |
| Zi-i ce vrei. | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| Las-o baltă. | 5 | ✓ | `Las │ -o │ ·bal │ tă │ .` |
| Ajută-ne! | 4 | ✓ | `Aj │ ută │ -ne │ !` |
| Întoarce-te! | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| Gândește-te bine. | 5 | ✓ | `G │ ândește │ -te │ ·bine │ .` |
| Spunându-mi asta, a plecat. | 9 | ✓ | `Sp │ un │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| Făcându-se seară. | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| Dându-și seama de greșeală. | 7 | ✓ | `D │ ându │ -și │ ·seama │ ·de │ ·greșeală │ .` |
| Fără a-l întreba. | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| Înainte de a-și da seama. | 7 | ✓ | `Înainte │ ·de │ ·a │ -și │ ·da │ ·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| Văzutu-l-am. | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| Fost-a odată ca niciodată. | 7 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| Inima-mi bate. | 5 | ✓ | `In │ ima │ -mi │ ·bate │ .` |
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
| S-A DUS ACASĂ. | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| ÎNTR-O ZI. | 6 | ✓ | `ÎN │ TR │ -O │ ·Z │ I │ .` |
| s-a dus. | 4 | ✓ | `s │ -a │ ·dus │ .` |
| Sa-mi spui. | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| Si-a luat haina. | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| Intr-o zi. | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| Da-mi-l! | 4 | ✓ | `Da │ -mi │ -l │ !` |
| Dandu-i-le. | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| Sa-si ia haina. | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| S–a dus. | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| S‑a dus. | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| S - a dus. | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| Sa dus acasă. | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| S'a dus. | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| Într'o zi. | 5 | ✓ | `Într │ ' │ o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 8 | ✓ | `Ia │ ·cartea │ . │ ·I │ -a │ ·dat │ ·cartea │ .` |
| Casa sa. S-a dus acasă. | 8 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acasă │ .` |
| Merg la mare. L-a văzut. | 9 | ✓ | `Mer │ g │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| Mama. M-am dus. | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 8 | ✓ | `N │ ea │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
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
| bună-dimineața | 5 | ✓ | `b │ ună │ -d │ im │ ineața` |
| floarea-soarelui | 4 | ✓ | `f │ lo │ area │ -soarelui` |
| e-mail | 2 | ✓ | `e │ -mail` |
| ex-ministru | 2 | ✓ | `ex │ -ministru` |
| Coca-Cola | 3 | ✓ | `C │ oca │ -Cola` |
| rămas-bun | 4 | ✓ | `răm │ as │ -b │ un` |
| câine-lup | 4 | ✓ | `câ │ ine │ -l │ up` |
| sud-vest | 3 | ✓ | `s │ ud │ -vest` |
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
| Știința și țara | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| Ştiinţa şi ţara | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| Stiinta si tara | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 6 | ✓ | `ȘTI │ IN │ ȚA │ ·ȘI │ ·Ț │ ARA` |
| fată față | 3 | ✓ | `f │ ată │ ·față` |
| pește peste | 2 | ✓ | `pește │ ·peste` |
| mână mana | 3 | ✓ | `m │ ână │ ·mana` |
| rău rau | 3 | ✓ | `ră │ u │ ·rau` |
| Țepeș | 3 | ✓ | `Ț │ epe │ ș` |
| Ţepeş | 3 | ✓ | `Ț │ epe │ ș` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 3 | ✓ | `Ștefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `Mihai │ ·Eminescu` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| Bistrița-Năsăud | 4 | ✓ | `B │ ist │ rița │ -Năsăud` |
| Târgu Mureș | 3 | ✓ | `Târ │ gu │ ·Mureș` |
| Dunărea | 3 | ✓ | `D │ ună │ rea` |
| Munții Făgăraș | 3 | ✓ | `Mun │ ții │ ·Făgăraș` |
| Iași | 2 | ✓ | `I │ ași` |
| Timișoara | 2 | ✓ | `Tim │ ișoara` |
| Constanța | 2 | ✓ | `Con │ stanța` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| 1 decembrie 1918 | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| ora 07:42 | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| 3,5% | 4 | ✓ | `3 │ , │ 5 │ %` |
| 2026-12-30 | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| 1.000.000 | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| a XX-a | 3 | ✓ | `a │ ·XX │ -a` |
| Anul 2026 | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| tel. 0721 000 000 | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 8 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| Codul de procedură civilă | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevoc │ abilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 7 | ✓ | `f │ ine │ -t │ un │ ing │ -ul │ ·modelului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| click pe butonul de login | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| upload-ul fișierului | 4 | ✓ | `upload │ -ul │ ·fiși │ erului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 4 | ✓ | `release │ -ul │ ·de │ ·vineri` |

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
| Monitorul Oficial al României | 5 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României` |
| Uniunea Europeană | 2 | ✓ | `Uniunea │ ·Europeană` |
| Banca Națională a României | 4 | ✓ | `Banca │ ·Națională │ ·a │ ·României` |
| Curtea Constituțională | 2 | ✓ | `Curtea │ ·Constituțională` |
| în termen de 30 de zile | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| potrivit legii | 3 | ✓ | `p │ otrivit │ ·legii` |
| s-a dus într-o zi la București | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·București` |
| De asemenea, s-a stabilit că nu e cazul. | 11 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 12 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ·n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 11 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sunat │ ·a │ ·doua │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 13 | ✓ | `M │ âine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 13 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reușim │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 13 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mire │ asma │ ·stuf │ ului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 3 | ✓ | `intern │ ation │ alization` |
| doesn't | 3 | ✓ | `does │ n │ 't` |
| Tokenization splits text into pieces. | 8 | ✓ | `Token │ ization │ ·sp │ lits │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 12 | ✓ | `The │ ·quick │ ·brown │ ·fo │ x │ ·jum │ ps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 10 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diac │ ri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ + │ +) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 9 | ✓ | `if │ ·err │ ·!= │ ·n │ il │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 11 | ✓ | `A │ nexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tab │ elul │ · │ 3` |
| →Indentat↵→pe două rânduri | 9 | ✓ | `→ │ In │ dent │ at │ ↵ │ → │ pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 4 | ✓ | `Mulțumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| CO₂ și H₂O | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 10 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ imele │ »` |
