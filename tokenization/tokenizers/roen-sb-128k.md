# roen-sb-128k

Family: SuperBPE · vocabulary `128,000` · **1370** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `şi` |
| pentru | 1 | ✓ | `pentru` |
| România | 1 | ✓ | `România` |
| București | 1 | ✓ | `Bucureşti` |
| guvernul | 2 | ✓ | `guvern │ ul` |
| oamenii | 1 | ✓ | `oamenii` |
| frumoasă | 2 | ✓ | `frum │ oasă` |
| întotdeauna | 2 | ✓ | `înt │ otdeauna` |
| calculator | 2 | ✓ | `calcul │ ator` |
| dezvoltare | 2 | ✓ | `dezvol │ tare` |
| învățământ | 2 | ✓ | `învăţă │ mânt` |
| sănătate | 3 | ✓ | `să │ n │ ătate` |
| mulțumesc | 1 | ✓ | `mulţumesc` |
| țară | 1 | ✓ | `ţară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 2 | ✓ | `constitu │ ţionalitate` |
| neconstituționalitatea | 4 | ✓ | `ne │ constitu │ ţional │ itatea` |
| responsabilitatea | 2 | ✓ | `respons │ abilitatea` |
| internaționalizare | 3 | ✓ | `intern │ aţion │ alizare` |
| antiinflaționist | 4 | ✓ | `anti │ inf │ la │ ţionist` |
| binecuvântare | 3 | ✓ | `bine │ cuv │ ântare` |
| nemaipomenit | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| dezinformare | 3 | ✓ | `de │ zin │ formare` |
| autodeterminare | 4 | ✓ | `aut │ ode │ termin │ are` |
| electroalimentare | 2 | ✓ | `electro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frum │ oaselor` |
| lucrez lucrăm lucraserăm lucrând | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·luc │ ras │ erăm │ ·lucrând` |
| știu știm știuserăm știind | 6 | ✓ | `ştiu │ ·ştim │ ·şti │ us │ erăm │ ·ştiind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ s │ erăm │ ·hotăr │ ând` |
| țară țara țării țărilor | 4 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| pădure pădurea pădurii pădurilor | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 3 | ✓ | `S-a │ ·dus │ ·acasă.` |
| L-am văzut ieri. | 4 | ✓ | `L-am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 3 | ✓ | `Nu │ ·mi-a·spus │ ·nimic.` |
| Într-o zi de vară. | 4 | ✓ | `Într-o │ ·zi·de │ ·vară │ .` |
| N-am timp acum. | 3 | ✓ | `N-am │ ·timp │ ·acum.` |
| Să-și ia haina. | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 6 | ✓ | `D │ ându-i │ -le │ ,·a │ ·plecat │ .` |
| Ce-ai făcut? | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 4 | ✓ | `Dintr │ -un │ ·oraş │ ·mic.` |
| M-aș duce mâine. | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 5 | ✓ | `M │ -a │ ·sunat │ ·aseară │ .` |
| Te-a căutat cineva. | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| L-au prins pe hoț. | 6 | ✓ | `L │ -au │ ·prins │ ·pe │ ·hoţ │ .` |
| I-au scris o scrisoare. | 5 | ✓ | `I │ -au │ ·scris │ ·o·scrisoare │ .` |
| Ne-a invitat la masă. | 5 | ✓ | `Ne │ -a │ ·invitat │ ·la·masă │ .` |
| V-a plăcut filmul? | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 4 | ✓ | `Le │ -am·spus │ ·adevărul │ .` |
| Ți-am adus ceva. | 4 | ✓ | `Ţi │ -am │ ·adus │ ·ceva.` |
| Mi-ai promis. | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| S-au întâlnit la gară. | 5 | ✓ | `S-au │ ·întâlnit │ ·la │ ·gară │ .` |
| Și-a cumpărat o mașină. | 5 | ✓ | `Şi │ -a │ ·cumpărat │ ·o·maşină │ .` |
| Și-au luat rămas-bun. | 6 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ -bun │ .` |
| V-ați gândit bine? | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| Ne-ați ajutat mult. | 4 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult.` |
| L-ați văzut? | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| M-ați înțeles? | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| Ți-o dau mâine. | 5 | ✓ | `Ţi │ -o │ ·dau │ ·mâine │ .` |
| I-l trimit azi. | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| Ni-l prezintă directorul. | 5 | ✓ | `Ni │ -l │ ·prezintă │ ·directorul │ .` |
| Vi-l recomand. | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| Li-l arăt eu. | 4 | ✓ | `Li │ -l │ ·arăt │ ·eu.` |
| Mi-i aduce fratele. | 5 | ✓ | `Mi │ -i │ ·aduce │ ·fratele │ .` |
| Ți-le dau înapoi. | 5 | ✓ | `Ţi │ -le │ ·dau │ ·înapoi │ .` |
| Mi l-a dat ieri. | 5 | ✓ | `Mi │ ·l-a │ ·dat │ ·ieri │ .` |
| Ți l-am trimis. | 4 | ✓ | `Ţi │ ·l-am │ ·trimis │ .` |
| Nu ți le-am dat. | 5 | ✓ | `Nu │ ·ţi │ ·le-am │ ·dat │ .` |
| Și l-a asumat. | 4 | ✓ | `Şi │ ·l-a │ ·asumat │ .` |
| Să mi-l dai. | 4 | ✓ | `Să │ ·mi-l │ ·dai │ .` |
| Nu mi-o mai cere. | 5 | ✓ | `Nu │ ·mi-o │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 3 | ✓ | `N-am │ ·înţeles │ .` |
| N-a venit nimeni. | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| N-au plecat încă. | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| N-ai dreptate. | 3 | ✓ | `N │ -ai │ ·dreptate.` |
| N-ați auzit? | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| N-aș zice asta. | 4 | ✓ | `N │ -aş │ ·zice │ ·asta.` |
| N-o cunosc. | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| N-are rost. | 4 | ✓ | `N │ -are │ ·rost │ .` |
| Nu-i nimic. | 3 | ✓ | `Nu │ -i │ ·nimic.` |
| Nu-l mai văd. | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| Nu-mi place. | 3 | ✓ | `Nu │ -mi │ ·place.` |
| Nu-ți face griji. | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| Nu-s acasă. | 3 | ✓ | `Nu │ -s │ ·acasă.` |
| N-o să meargă. | 4 | ✓ | `N │ -o │ ·să·meargă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| L-aș întreba. | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| S-ar putea. | 3 | ✓ | `S │ -ar·putea │ .` |
| I-ar plăcea. | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| Ne-am duce dacă am putea. | 5 | ✓ | `Ne-am │ ·duce │ ·dacă │ ·am·putea │ .` |
| V-ați supăra? | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| Să-mi spui tot. | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 5 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine.` |
| Să-i spunem. | 4 | ✓ | `Să │ -i │ ·spunem │ .` |
| Să-l chemăm. | 4 | ✓ | `Să │ -l │ ·chemăm │ .` |
| Să-și facă temele. | 5 | ✓ | `Să │ -şi │ ·facă │ ·temele │ .` |
| O să-l sun. | 4 | ✓ | `O │ ·să-l │ ·sun │ .` |
| Am să-ți scriu. | 4 | ✓ | `Am │ ·să-ţi │ ·scriu │ .` |
| Hai s-o facem! | 4 | ✓ | `Hai │ ·s-o │ ·facem │ !` |
| Ar fi bine s-o știi. | 5 | ✓ | `Ar·fi │ ·bine │ ·s-o │ ·ştii │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 2 | ✓ | `Într-un │ ·an.` |
| Dintr-o dată. | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| Printr-un miracol. | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| Printr-o fereastră. | 4 | ✓ | `Printr │ -o │ ·fereastră │ .` |
| Dintr-un motiv. | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| De-a lungul râului. | 3 | ✓ | `De-a·lungul │ ·râului │ .` |
| Pe-a doua zi. | 4 | ✓ | `Pe │ -a │ ·doua │ ·zi.` |
| De-a dreptul. | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| De-un an. | 3 | ✓ | `De │ -un │ ·an.` |
| Pe-un drum lung. | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| Într-însul. | 4 | ✓ | `Într │ -în │ sul │ .` |
| La-nceput a fost cuvântul. | 5 | ✓ | `La │ -nceput │ ·a·fost │ ·cuvântul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| Dă-mi-l! | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| Adu-mi-o aici. | 4 | ✓ | `Adu │ -mi │ -o │ ·aici.` |
| Du-te acasă! | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| Uită-te la mine. | 4 | ✓ | `U │ ită │ -te·la │ ·mine.` |
| Ia-l cu tine. | 4 | ✓ | `Ia │ -l │ ·cu·tine │ .` |
| Lasă-mă în pace. | 4 | ✓ | `Lasă │ -mă │ ·în·pace │ .` |
| Fă-o acum. | 3 | ✓ | `Fă │ -o │ ·acum.` |
| Spuneți-mi! | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| Dați-mi-le! | 4 | ✓ | `Daţi │ -mi │ -le │ !` |
| Zi-i ce vrei. | 4 | ✓ | `Zi │ -i │ ·ce·vrei │ .` |
| Las-o baltă. | 4 | ✓ | `Las │ -o │ ·baltă │ .` |
| Ajută-ne! | 3 | ✓ | `Ajută │ -ne │ !` |
| Întoarce-te! | 4 | ✓ | `Înt │ oarce │ -te │ !` |
| Gândește-te bine. | 4 | ✓ | `G │ ândeşte │ -te │ ·bine.` |
| Spunându-mi asta, a plecat. | 7 | ✓ | `Spun │ ându │ -mi │ ·asta │ ,·a │ ·plecat │ .` |
| Făcându-se seară. | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| Dându-și seama de greșeală. | 5 | ✓ | `D │ ându-şi │ ·seama·de │ ·greşeală │ .` |
| Fără a-l întreba. | 5 | ✓ | `Fără │ ·a │ -l │ ·întreba │ .` |
| Înainte de a-și da seama. | 4 | ✓ | `Înainte │ ·de·a-şi │ ·da·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| Văzutu-l-am. | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| Fost-a odată ca niciodată. | 5 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată.` |
| Inima-mi bate. | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| Mama-ți spune. | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| Casa-i mare. | 3 | ✓ | `Casa │ -i │ ·mare.` |
| Uite-l! | 3 | ✓ | `Uite │ -l │ !` |
| Iată-l! | 3 | ✓ | `Iată │ -l │ !` |
| Iat-o! | 4 | ✓ | `I │ at │ -o │ !` |
| Adu-ți aminte. | 4 | ✓ | `Adu │ -ţi │ ·aminte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 4 | ✓ | `C │ -am │ ·zis │ ·eu.` |
| C-o să plouă. | 5 | ✓ | `C │ -o │ ·să │ ·plouă │ .` |
| Că-i frig. | 4 | ✓ | `Că │ -i │ ·frig │ .` |
| De-aia am venit. | 4 | ✓ | `De │ -aia │ ·am·venit │ .` |
| D-aia. | 3 | ✓ | `D │ -aia │ .` |
| De-acum înainte. | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| Pe-acolo. | 3 | ✓ | `Pe │ -acolo │ .` |
| P-aici. | 3 | ✓ | `P │ -aici │ .` |
| Ca-n povești. | 4 | ✓ | `Ca │ -n │ ·poveşti │ .` |
| Pân-acum. | 4 | ✓ | `P │ ân │ -acum │ .` |
| Mi-e foame. | 4 | ✓ | `Mi │ -e │ ·foame │ .` |
| Ți-e dor de casă? | 5 | ✓ | `Ţi │ -e │ ·dor │ ·de·casă │ ?` |
| Care-i problema? | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| Ce-i asta? | 3 | ✓ | `Ce │ -i │ ·asta?` |
| Cine-a fost? | 3 | ✓ | `Cine │ -a·fost │ ?` |
| Unde-ai fost? | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| Cum ți-a mers? | 4 | ✓ | `Cum │ ·ţi-a │ ·mers │ ?` |
| Când l-ai văzut? | 4 | ✓ | `Când │ ·l-ai │ ·văzut │ ?` |
| Mi-s dragi. | 4 | ✓ | `Mi │ -s │ ·dragi │ .` |
| Nu-i așa? | 4 | ✓ | `Nu │ -i │ ·aşa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 7 | ✓ | `S │ -A │ ·D │ US │ ·AC │ ASĂ │ .` |
| ÎNTR-O ZI. | 5 | ✓ | `ÎN │ TR │ -O │ ·ZI │ .` |
| s-a dus. | 3 | ✓ | `s-a │ ·dus │ .` |
| Sa-mi spui. | 4 | ✓ | `Sa │ -mi │ ·spui │ .` |
| Si-a luat haina. | 5 | ✓ | `Si │ -a │ ·luat │ ·haina │ .` |
| Intr-o zi. | 2 | ✓ | `Intr-o │ ·zi.` |
| Da-mi-l! | 4 | ✓ | `Da │ -mi │ -l │ !` |
| Dandu-i-le. | 4 | ✓ | `D │ andu-i │ -le │ .` |
| Sa-si ia haina. | 5 | ✓ | `Sa │ -si │ ·ia │ ·haina │ .` |
| S–a dus. | 4 | ✓ | `S │ –a │ ·dus │ .` |
| S‑a dus. | 4 | ✓ | `S │ ‑a │ ·dus │ .` |
| S - a dus. | 4 | ✓ | `S │ ·-·a │ ·dus │ .` |
| Sa dus acasă. | 3 | ✓ | `Sa │ ·dus │ ·acasă.` |
| S'a dus. | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| Într'o zi. | 3 | ✓ | `Într │ 'o │ ·zi.` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 7 | ✓ | `Ia │ ·cartea │ .·I │ -a │ ·dat │ ·cartea │ .` |
| Casa sa. S-a dus acasă. | 5 | ✓ | `Casa │ ·sa │ .·S-a │ ·dus │ ·acasă.` |
| Merg la mare. L-a văzut. | 6 | ✓ | `Merg │ ·la·mare │ .·L │ -a │ ·văzut │ .` |
| Mama. M-am dus. | 4 | ✓ | `Mama │ .·M-am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 6 | ✓ | `Nea │ ·Ion │ .·Ne │ -a │ ·sunat │ .` |
| Vă rog. V-a sunat cineva. | 7 | ✓ | `Vă │ ·rog │ .·V │ -a │ ·sunat │ ·cineva │ .` |
| Sau poate. S-au dus. | 5 | ✓ | `Sau │ ·poate │ .·S-au │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 5 | ✓ | `Ceai │ .·Ce │ -ai │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 6 | ✓ | `Mai │ ·vino │ .·M │ -ai │ ·uitat │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 3 | ✓ | `n │ ord │ -est` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| a II-a oară | 3 | ✓ | `a │ ·II-a │ ·oară` |
| prim-ministru | 2 | ✓ | `prim │ -ministru` |
| după-amiază | 2 | ✓ | `după │ -amiază` |
| bună-dimineața | 3 | ✓ | `bună │ -dim │ ineaţa` |
| floarea-soarelui | 3 | ✓ | `f │ loarea │ -soarelui` |
| e-mail | 2 | ✓ | `e │ -mail` |
| ex-ministru | 2 | ✓ | `ex │ -ministru` |
| Coca-Cola | 2 | ✓ | `Coca │ -Cola` |
| rămas-bun | 3 | ✓ | `ră │ mas │ -bun` |
| câine-lup | 4 | ✓ | `c │ âine │ -l │ up` |
| sud-vest | 2 | ✓ | `sud │ -vest` |
| anti-COVID | 4 | ✓ | `anti │ -C │ O │ VID` |
| la-la-la | 3 | ✓ | `la │ -la │ -la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 9 | ✓ | `Nu │ ·mi-a·spus │ ·nimeni │ ·că │ ·s-a·mutat │ ·într-un │ ·alt │ ·oraş │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 10 | ✓ | `Dacă │ ·l │ -aş·fi │ ·ştiut │ ,·i │ -aş·fi │ ·spus │ ·să·nu·se │ ·ducă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 12 | ✓ | `Mi-a │ ·zis │ ·c │ -o │ ·să │ ·mi-l │ ·aducă │ ·mâine │ ,·dar │ ·n-a·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 11 | ✓ | `D │ ându-şi │ ·seama │ ·că │ ·n-are │ ·timp │ ,·s-a │ ·grăbit │ ·să-i │ ·scrie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 11 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 7 | ✓ | `De-a·lungul │ ·anilor │ ,·şi │ -au │ ·construit │ ·singuri │ ·casa.` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 10 | ✓ | `Te │ -am │ ·căutat │ ·peste·tot │ ,·dar │ ·n-am │ ·reuşit │ ·să·te │ ·găsesc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 11 | ✓ | `Ia │ -l │ ·de·mână │ ·şi │ ·du │ -l │ ·acasă │ ,·că │ ·s-a·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 10 | ✓ | `Nu·ştiu │ ·dacă │ ·mi-ar │ ·plăcea │ ·să·mă │ ·mut │ ·într-o │ ·ţară │ ·străină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 12 | ✓ | `Ţi │ -am·spus │ ·de·o │ ·mie │ ·de·ori │ : │ ·nu-l │ ·mai │ ·lăsa │ ·să-şi·facă │ ·de·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| Ştiinţa şi ţara | 3 | ✓ | `Ştiinţa │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 7 | ✓ | `Ş │ TII │ N │ ŢA │ ·ŞI │ ·Ţ │ ARA` |
| fată față | 3 | ✓ | `f │ ată │ ·faţă` |
| pește peste | 2 | ✓ | `peşte │ ·peste` |
| mână mana | 2 | ✓ | `mână │ ·mana` |
| rău rau | 2 | ✓ | `rău │ ·rau` |
| Țepeș | 3 | ✓ | `Ţ │ e │ peş` |
| Ţepeş | 3 | ✓ | `Ţ │ e │ peş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 2 | ✓ | `Ştefan │ ·cel·Mare` |
| Mihai Eminescu | 2 | ✓ | `Mihai │ ·Eminescu` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| Bistrița-Năsăud | 4 | ✓ | `B │ ist │ riţa │ -Năsăud` |
| Târgu Mureș | 3 | ✓ | `Târ │ gu │ ·Mureş` |
| Dunărea | 1 | ✓ | `Dunărea` |
| Munții Făgăraș | 3 | ✓ | `Mun │ ţii │ ·Făgăraş` |
| Iași | 1 | ✓ | `Iaşi` |
| Timișoara | 1 | ✓ | `Timişoara` |
| Constanța | 1 | ✓ | `Constanţa` |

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
| Art. 5 alin. (2) lit. b) | 8 | ✓ | `Art. │ · │ 5 │ ·alin.·( │ 2 │ ) │ ·lit. │ ·b)` |
| OUG nr. 155/2024 | 11 | ✓ | `OUG │ ·nr. │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 6 | ✓ | `Monitorul │ ·Oficial │ ·al·României │ , │ ·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 7 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile │ ·lucrătoare` |
| Codul de procedură civilă | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoc │ abilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| fine-tuning-ul modelului | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| click pe butonul de login | 4 | ✓ | `click │ ·pe·butonul │ ·de │ ·login` |
| upload-ul fișierului | 4 | ✓ | `up │ load │ -ul │ ·fişierului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 4 | ✓ | `rele │ ase │ -ul·de │ ·vineri` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 2 | ✓ | `de │ ·asemenea` |
| în ceea ce privește | 2 | ✓ | `în │ ·ceea·ce·priveşte` |
| în conformitate cu | 2 | ✓ | `în │ ·conformitate·cu` |
| pe de altă parte | 2 | ✓ | `pe │ ·de·altă·parte` |
| în același timp | 2 | ✓ | `în │ ·acelaşi·timp` |
| din ce în ce mai mult | 4 | ✓ | `din │ ·ce │ ·în·ce │ ·mai·mult` |
| cu toate acestea | 2 | ✓ | `cu │ ·toate·acestea` |
| în primul rând | 2 | ✓ | `în │ ·primul·rând` |
| la nivel național | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| în cazul în care | 2 | ✓ | `în │ ·cazul·în·care` |
| Monitorul Oficial al României | 3 | ✓ | `Monitorul │ ·Oficial │ ·al·României` |
| Uniunea Europeană | 2 | ✓ | `Uniunea │ ·Europeană` |
| Banca Națională a României | 3 | ✓ | `Banca │ ·Naţională │ ·a·României` |
| Curtea Constituțională | 2 | ✓ | `Curtea │ ·Constituţională` |
| în termen de 30 de zile | 6 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile` |
| potrivit legii | 2 | ✓ | `potrivit │ ·legii` |
| s-a dus într-o zi la București | 4 | ✓ | `s-a │ ·dus │ ·într-o·zi │ ·la·Bucureşti` |
| De asemenea, s-a stabilit că nu e cazul. | 5 | ✓ | `De·asemenea, │ ·s-a·stabilit │ ·că·nu·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 8 | ✓ | `În │ ·ceea·ce │ ·mă │ ·priveşte │ ,·n-am │ ·nimic·de │ ·adăugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 5 | ✓ | `Cu·toate·acestea, │ ·l-am │ ·sunat │ ·a·doua │ ·zi.` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 8 | ✓ | `Banca │ ·Naţională │ ·a·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 6 | ✓ | `Copiii │ ·învaţă │ ·la·şcoală │ ·despre │ ·istoria │ ·ţării.` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 10 | ✓ | `Mâine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de·la·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 8 | ✓ | `Legea │ ·intră │ ·în·vigoare │ ·la │ ·trei·zile │ ·de·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 10 | ✓ | `Nu·ştiu │ ·dacă │ ·o·să │ ·reuşim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 11 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimineţile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 3 | ✓ | `intern │ ation │ alization` |
| doesn't | 2 | ✓ | `does │ n't` |
| Tokenization splits text into pieces. | 8 | ✓ | `T │ oken │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 9 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 8 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 14 | ✓ | `def │ ·get │ _ │ user │ _name │ ( │ user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 12 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·W │ HERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| <div class="container"> | 7 | ✓ | `< │ div │ ·class │ =" │ con │ tainer │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 8 | ✓ | `Anexa │ ·nr. │ · │ 2 │ ············ │ Tabelul │ · │ 3` |
| →Indentat↵→pe două rânduri | 8 | ✓ | `→ │ In │ dent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 7 | ✓ | `„ │ citat │ ”·– │ ·« │ ghil │ imele │ »` |
