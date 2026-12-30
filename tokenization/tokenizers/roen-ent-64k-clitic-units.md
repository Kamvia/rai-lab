# roen-ent-64k (clitic units)

Family: RO-EN-entity · vocabulary `64,000` · **1639** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 1 | ✓ | `pentru` |
| România | 1 | ✓ | `România` |
| București | 1 | ✓ | `București` |
| guvernul | 3 | ✓ | `g │ uvern │ ul` |
| oamenii | 2 | ✓ | `o │ amenii` |
| frumoasă | 3 | ✓ | `f │ rum │ oasă` |
| întotdeauna | 2 | ✓ | `înt │ otdeauna` |
| calculator | 2 | ✓ | `calcul │ ator` |
| dezvoltare | 2 | ✓ | `de │ zvoltare` |
| învățământ | 3 | ✓ | `în │ văță │ mânt` |
| sănătate | 3 | ✓ | `să │ nă │ tate` |
| mulțumesc | 2 | ✓ | `mulț │ umesc` |
| țară | 2 | ✓ | `ț │ ară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `con │ stitu │ ționalitate` |
| neconstituționalitatea | 5 | ✓ | `ne │ con │ stitu │ țion │ alitatea` |
| responsabilitatea | 2 | ✓ | `responsa │ bilitatea` |
| internaționalizare | 4 | ✓ | `in │ terna │ țion │ alizare` |
| antiinflaționist | 5 | ✓ | `anti │ inf │ la │ țion │ ist` |
| binecuvântare | 4 | ✓ | `bine │ cu │ vân │ tare` |
| nemaipomenit | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| dezinformare | 3 | ✓ | `dez │ in │ formare` |
| autodeterminare | 4 | ✓ | `aut │ ode │ termin │ are` |
| electroalimentare | 2 | ✓ | `electro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 8 | ✓ | `lu │ cre │ z │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| știu știm știuserăm știind | 7 | ✓ | `ști │ u │ ·știm │ ·ști │ useră │ m │ ·știind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotăr │ ând` |
| țară țara țării țărilor | 5 | ✓ | `ț │ ară │ ·țara │ ·țării │ ·țărilor` |
| pădure pădurea pădurii pădurilor | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 5 | ✓ | `⟦^⟧ │ ⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 5 | ✓ | `⟦^⟧ │ ⟦l-am⟧ │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 5 | ✓ | `Nu │ ⟦mi-a⟧ │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 6 | ✓ | `⟦^⟧ │ ⟦într-o⟧ │ ·zi │ ·de │ ·vară │ .` |
| N-am timp acum. | 5 | ✓ | `⟦^⟧ │ ⟦n-am⟧ │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 5 | ✓ | `⟦^⟧ │ ⟦să-și⟧ │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 4 | ✓ | `⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| Dintr-un oraș mic. | 5 | ✓ | `⟦^⟧ │ ⟦dintr-un⟧ │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 5 | ✓ | `⟦^⟧ │ ⟦m-aș⟧ │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 5 | ✓ | `⟦^⟧ │ ⟦i-am⟧ │ ·dat │ ·cartea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 6 | ✓ | `⟦^⟧ │ ⟦m-a⟧ │ ·sunat │ ·ase │ ară │ .` |
| Te-a căutat cineva. | 5 | ✓ | `⟦^⟧ │ ⟦te-a⟧ │ ·căutat │ ·cineva │ .` |
| L-au prins pe hoț. | 7 | ✓ | `⟦^⟧ │ ⟦l-au⟧ │ ·prins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 6 | ✓ | `⟦^⟧ │ ⟦i-au⟧ │ ·scris │ ·o │ ·scrisoare │ .` |
| Ne-a invitat la masă. | 6 | ✓ | `⟦^⟧ │ ⟦ne-a⟧ │ ·invitat │ ·la │ ·masă │ .` |
| V-a plăcut filmul? | 5 | ✓ | `⟦^⟧ │ ⟦v-a⟧ │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 5 | ✓ | `⟦^⟧ │ ⟦le-am⟧ │ ·spus │ ·adevărul │ .` |
| Ți-am adus ceva. | 5 | ✓ | `⟦^⟧ │ ⟦ți-am⟧ │ ·adus │ ·ceva │ .` |
| Mi-ai promis. | 4 | ✓ | `⟦^⟧ │ ⟦mi-ai⟧ │ ·promis │ .` |
| S-au întâlnit la gară. | 7 | ✓ | `⟦^⟧ │ ⟦s-au⟧ │ ·întâlnit │ ·la │ ·g │ ară │ .` |
| Și-a cumpărat o mașină. | 6 | ✓ | `⟦^⟧ │ ⟦și-a⟧ │ ·cumpărat │ ·o │ ·mașină │ .` |
| Și-au luat rămas-bun. | 7 | ✓ | `⟦^⟧ │ ⟦și-au⟧ │ ·luat │ ·rămas │ - │ bun │ .` |
| V-ați gândit bine? | 5 | ✓ | `⟦^⟧ │ ⟦v-ați⟧ │ ·gândit │ ·bine │ ?` |
| Ne-ați ajutat mult. | 5 | ✓ | `⟦^⟧ │ ⟦ne-ați⟧ │ ·ajutat │ ·mult │ .` |
| L-ați văzut? | 4 | ✓ | `⟦^⟧ │ ⟦l-ați⟧ │ ·văzut │ ?` |
| M-ați înțeles? | 4 | ✓ | `⟦^⟧ │ ⟦m-ați⟧ │ ·înțeles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 6 | ✓ | `⟦^⟧ │ ⟦mi-l⟧ │ ·dai │ ·și │ ·mie │ ?` |
| Ți-o dau mâine. | 5 | ✓ | `⟦^⟧ │ ⟦ți-o⟧ │ ·dau │ ·mâine │ .` |
| I-l trimit azi. | 5 | ✓ | `⟦^⟧ │ ⟦i-l⟧ │ ·trimit │ ·azi │ .` |
| Ni-l prezintă directorul. | 5 | ✓ | `⟦^⟧ │ ⟦ni-l⟧ │ ·prezintă │ ·directorul │ .` |
| Vi-l recomand. | 4 | ✓ | `⟦^⟧ │ ⟦vi-l⟧ │ ·recomand │ .` |
| Li-l arăt eu. | 5 | ✓ | `⟦^⟧ │ ⟦li-l⟧ │ ·arăt │ ·eu │ .` |
| Mi-i aduce fratele. | 5 | ✓ | `⟦^⟧ │ ⟦mi-i⟧ │ ·aduce │ ·fratele │ .` |
| Ți-le dau înapoi. | 5 | ✓ | `⟦^⟧ │ ⟦ți-le⟧ │ ·dau │ ·înapoi │ .` |
| Mi l-a dat ieri. | 5 | ✓ | `Mi │ ⟦l-a⟧ │ ·dat │ ·ieri │ .` |
| Ți l-am trimis. | 5 | ✓ | `Ț │ i │ ⟦l-am⟧ │ ·trimis │ .` |
| Nu ți le-am dat. | 5 | ✓ | `Nu │ ·ți │ ⟦le-am⟧ │ ·dat │ .` |
| Și l-a asumat. | 4 | ✓ | `Și │ ⟦l-a⟧ │ ·asumat │ .` |
| Să mi-l dai. | 4 | ✓ | `Să │ ⟦mi-l⟧ │ ·dai │ .` |
| Nu mi-o mai cere. | 5 | ✓ | `Nu │ ⟦mi-o⟧ │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 4 | ✓ | `⟦^⟧ │ ⟦n-am⟧ │ ·înțeles │ .` |
| N-a venit nimeni. | 5 | ✓ | `⟦^⟧ │ ⟦n-a⟧ │ ·venit │ ·nimeni │ .` |
| N-au plecat încă. | 5 | ✓ | `⟦^⟧ │ ⟦n-au⟧ │ ·plecat │ ·încă │ .` |
| N-ai dreptate. | 4 | ✓ | `⟦^⟧ │ ⟦n-ai⟧ │ ·dreptate │ .` |
| N-ați auzit? | 4 | ✓ | `⟦^⟧ │ ⟦n-ați⟧ │ ·auzit │ ?` |
| N-aș zice asta. | 5 | ✓ | `⟦^⟧ │ ⟦n-aș⟧ │ ·zice │ ·asta │ .` |
| N-o cunosc. | 4 | ✓ | `⟦^⟧ │ ⟦n-o⟧ │ ·cunosc │ .` |
| N-are rost. | 5 | ✓ | `⟦^⟧ │ ⟦n-⟧ │ are │ ·rost │ .` |
| Nu-i nimic. | 4 | ✓ | `⟦^⟧ │ ⟦nu-i⟧ │ ·nimic │ .` |
| Nu-l mai văd. | 5 | ✓ | `⟦^⟧ │ ⟦nu-l⟧ │ ·mai │ ·văd │ .` |
| Nu-mi place. | 4 | ✓ | `⟦^⟧ │ ⟦nu-mi⟧ │ ·place │ .` |
| Nu-ți face griji. | 5 | ✓ | `⟦^⟧ │ ⟦nu-ți⟧ │ ·face │ ·griji │ .` |
| Nu-s acasă. | 4 | ✓ | `⟦^⟧ │ ⟦nu-s⟧ │ ·acasă │ .` |
| N-o să meargă. | 5 | ✓ | `⟦^⟧ │ ⟦n-o⟧ │ ·să │ ·meargă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 4 | ✓ | `⟦^⟧ │ ⟦m-aș⟧ │ ·bucura │ .` |
| L-aș întreba. | 4 | ✓ | `⟦^⟧ │ ⟦l-aș⟧ │ ·întreba │ .` |
| S-ar putea. | 4 | ✓ | `⟦^⟧ │ ⟦s-ar⟧ │ ·putea │ .` |
| I-ar plăcea. | 4 | ✓ | `⟦^⟧ │ ⟦i-ar⟧ │ ·plăcea │ .` |
| Ne-am duce dacă am putea. | 7 | ✓ | `⟦^⟧ │ ⟦ne-am⟧ │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| V-ați supăra? | 5 | ✓ | `⟦^⟧ │ ⟦v-ați⟧ │ ·supă │ ra │ ?` |
| Să-mi spui tot. | 5 | ✓ | `⟦^⟧ │ ⟦să-mi⟧ │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 6 | ✓ | `⟦^⟧ │ ⟦să-ți⟧ │ ·fie │ ·de │ ·bine │ .` |
| Să-i spunem. | 4 | ✓ | `⟦^⟧ │ ⟦să-i⟧ │ ·spunem │ .` |
| Să-l chemăm. | 6 | ✓ | `⟦^⟧ │ ⟦să-l⟧ │ ·che │ mă │ m │ .` |
| Să-și facă temele. | 5 | ✓ | `⟦^⟧ │ ⟦să-și⟧ │ ·facă │ ·temele │ .` |
| O să-l sun. | 4 | ✓ | `O │ ⟦să-l⟧ │ ·sun │ .` |
| Am să-ți scriu. | 4 | ✓ | `Am │ ⟦să-ți⟧ │ ·scriu │ .` |
| Hai s-o facem! | 4 | ✓ | `Hai │ ⟦s-o⟧ │ ·facem │ !` |
| Ar fi bine s-o știi. | 6 | ✓ | `Ar │ ·fi │ ·bine │ ⟦s-o⟧ │ ·știi │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 4 | ✓ | `⟦^⟧ │ ⟦într-un⟧ │ ·an │ .` |
| Dintr-o dată. | 4 | ✓ | `⟦^⟧ │ ⟦dintr-o⟧ │ ·dată │ .` |
| Printr-un miracol. | 4 | ✓ | `⟦^⟧ │ ⟦printr-un⟧ │ ·miracol │ .` |
| Printr-o fereastră. | 4 | ✓ | `⟦^⟧ │ ⟦printr-o⟧ │ ·fereastră │ .` |
| Dintr-un motiv. | 4 | ✓ | `⟦^⟧ │ ⟦dintr-un⟧ │ ·motiv │ .` |
| De-a lungul râului. | 5 | ✓ | `⟦^⟧ │ ⟦de-a⟧ │ ·lungul │ ·râului │ .` |
| Pe-a doua zi. | 5 | ✓ | `⟦^⟧ │ ⟦pe-a⟧ │ ·doua │ ·zi │ .` |
| De-a dreptul. | 4 | ✓ | `⟦^⟧ │ ⟦de-a⟧ │ ·dreptul │ .` |
| De-un an. | 4 | ✓ | `⟦^⟧ │ ⟦de-un⟧ │ ·an │ .` |
| Pe-un drum lung. | 5 | ✓ | `⟦^⟧ │ ⟦pe-un⟧ │ ·drum │ ·lung │ .` |
| Câte-o dată. | 5 | ✓ | `Câ │ te │ -o │ ·dată │ .` |
| Într-însul. | 5 | ✓ | `⟦^⟧ │ ⟦într-⟧ │ în │ sul │ .` |
| La-nceput a fost cuvântul. | 8 | ✓ | `⟦^⟧ │ ⟦la-⟧ │ n │ ceput │ ·a │ ·fost │ ·cuvântul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| Dă-mi-l! | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| Adu-mi-o aici. | 6 | ✓ | `A │ du │ -mi │ -o │ ·aici │ .` |
| Du-te acasă! | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| Uită-te la mine. | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| Lasă-mă în pace. | 6 | ✓ | `L │ asă │ -mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 4 | ✓ | `Fă │ -o │ ·acum │ .` |
| Spuneți-mi! | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| Dați-mi-le! | 5 | ✓ | `Da │ ți │ -mi │ -le │ !` |
| Zi-i ce vrei. | 5 | ✓ | `Zi │ -i │ ·ce │ ·vrei │ .` |
| Las-o baltă. | 5 | ✓ | `Las │ -o │ ·bal │ tă │ .` |
| Ajută-ne! | 4 | ✓ | `Aj │ ută │ -ne │ !` |
| Întoarce-te! | 4 | ✓ | `În │ toarce │ -te │ !` |
| Gândește-te bine. | 5 | ✓ | `G │ ândește │ -te │ ·bine │ .` |
| Spunându-mi asta, a plecat. | 9 | ✓ | `S │ pun │ ându │ -mi │ ·asta │ , │ ·a │ ·plecat │ .` |
| Făcându-se seară. | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| Dându-și seama de greșeală. | 7 | ✓ | `D │ ându │ -și │ ·seama │ ·de │ ·greșeală │ .` |
| Fără a-l întreba. | 4 | ✓ | `Fără │ ⟦a-l⟧ │ ·întreba │ .` |
| Înainte de a-și da seama. | 6 | ✓ | `Înainte │ ·de │ ⟦a-și⟧ │ ·da │ ·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 6 | ✓ | `D │ us │ u │ -s │ -a │ .` |
| Văzutu-l-am. | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| Fost-a odată ca niciodată. | 7 | ✓ | `F │ ost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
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
| C-am zis eu. | 5 | ✓ | `⟦^⟧ │ ⟦c-am⟧ │ ·zis │ ·eu │ .` |
| C-o să plouă. | 6 | ✓ | `⟦^⟧ │ ⟦c-o⟧ │ ·să │ ·pl │ ouă │ .` |
| Că-i frig. | 4 | ✓ | `⟦^⟧ │ ⟦că-i⟧ │ ·frig │ .` |
| De-aia am venit. | 5 | ✓ | `⟦^⟧ │ ⟦de-aia⟧ │ ·am │ ·venit │ .` |
| D-aia. | 3 | ✓ | `⟦^⟧ │ ⟦d-aia⟧ │ .` |
| De-acum înainte. | 4 | ✓ | `⟦^⟧ │ ⟦de-acum⟧ │ ·înainte │ .` |
| Pe-acolo. | 3 | ✓ | `⟦^⟧ │ ⟦pe-acolo⟧ │ .` |
| P-aici. | 3 | ✓ | `⟦^⟧ │ ⟦p-aici⟧ │ .` |
| Ca-n povești. | 4 | ✓ | `⟦^⟧ │ ⟦ca-n⟧ │ ·povești │ .` |
| Pân-acum. | 3 | ✓ | `⟦^⟧ │ ⟦pân-acum⟧ │ .` |
| Mi-e foame. | 4 | ✓ | `⟦^⟧ │ ⟦mi-e⟧ │ ·foame │ .` |
| Ți-e dor de casă? | 6 | ✓ | `⟦^⟧ │ ⟦ți-e⟧ │ ·dor │ ·de │ ·casă │ ?` |
| Care-i problema? | 4 | ✓ | `⟦^⟧ │ ⟦care-i⟧ │ ·problema │ ?` |
| Ce-i asta? | 4 | ✓ | `⟦^⟧ │ ⟦ce-i⟧ │ ·asta │ ?` |
| Cine-a fost? | 4 | ✓ | `⟦^⟧ │ ⟦cine-a⟧ │ ·fost │ ?` |
| Unde-ai fost? | 4 | ✓ | `⟦^⟧ │ ⟦unde-ai⟧ │ ·fost │ ?` |
| Cum ți-a mers? | 4 | ✓ | `Cum │ ⟦ți-a⟧ │ ·mers │ ?` |
| Când l-ai văzut? | 4 | ✓ | `Când │ ⟦l-ai⟧ │ ·văzut │ ?` |
| Mi-s dragi. | 4 | ✓ | `⟦^⟧ │ ⟦mi-s⟧ │ ·dragi │ .` |
| Nu-i așa? | 4 | ✓ | `⟦^⟧ │ ⟦nu-i⟧ │ ·așa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 8 | ✓ | `⟦^^⟧ │ ⟦s-a⟧ │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| ÎNTR-O ZI. | 4 | ✓ | `⟦^^⟧ │ ⟦într-o⟧ │ ·ZI │ .` |
| s-a dus. | 3 | ✓ | `⟦s-a⟧ │ ·dus │ .` |
| Sa-mi spui. | 5 | ✓ | `⟦^⟧ │ ⟦~⟧ │ ⟦să-mi⟧ │ ·spui │ .` |
| Si-a luat haina. | 6 | ✓ | `⟦^⟧ │ ⟦~⟧ │ ⟦și-a⟧ │ ·luat │ ·haina │ .` |
| Intr-o zi. | 5 | ✓ | `⟦^⟧ │ ⟦~⟧ │ ⟦într-o⟧ │ ·zi │ .` |
| Da-mi-l! | 4 | ✓ | `Da │ -mi │ -l │ !` |
| Dandu-i-le. | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| Sa-si ia haina. | 6 | ✓ | `⟦^⟧ │ ⟦~⟧ │ ⟦să-și⟧ │ ·ia │ ·haina │ .` |
| S–a dus. | 5 | ✓ | `⟦^⟧ │ ⟦–⟧ │ ⟦s-a⟧ │ ·dus │ .` |
| S‑a dus. | 5 | ✓ | `⟦^⟧ │ ⟦‑⟧ │ ⟦s-a⟧ │ ·dus │ .` |
| S - a dus. | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| Sa dus acasă. | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| S'a dus. | 5 | ✓ | `⟦^⟧ │ ⟦'⟧ │ ⟦s-a⟧ │ ·dus │ .` |
| Într'o zi. | 5 | ✓ | `⟦^⟧ │ ⟦'⟧ │ ⟦într-o⟧ │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 8 | ✓ | `Ia │ ·cartea │ . │ ⟦^⟧ │ ⟦i-a⟧ │ ·dat │ ·cartea │ .` |
| Casa sa. S-a dus acasă. | 8 | ✓ | `Casa │ ·sa │ . │ ⟦^⟧ │ ⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| Merg la mare. L-a văzut. | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ⟦^⟧ │ ⟦l-a⟧ │ ·văzut │ .` |
| Mama. M-am dus. | 6 | ✓ | `Mama │ . │ ⟦^⟧ │ ⟦m-am⟧ │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 7 | ✓ | `Nea │ ·Ion │ . │ ⟦^⟧ │ ⟦ne-a⟧ │ ·sunat │ .` |
| Vă rog. V-a sunat cineva. | 8 | ✓ | `Vă │ ·rog │ . │ ⟦^⟧ │ ⟦v-a⟧ │ ·sunat │ ·cineva │ .` |
| Sau poate. S-au dus. | 7 | ✓ | `Sau │ ·poate │ . │ ⟦^⟧ │ ⟦s-au⟧ │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 7 | ✓ | `Cea │ i │ . │ ⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 7 | ✓ | `Mai │ ·vino │ . │ ⟦^⟧ │ ⟦m-ai⟧ │ ·uitat │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 3 | ✓ | `n │ ord │ -est` |
| Cluj-Napoca | 3 | ✓ | `C │ luj │ -Napoca` |
| a II-a oară | 4 | ✓ | `a │ ·II │ -a │ ·oară` |
| prim-ministru | 2 | ✓ | `prim │ -ministru` |
| după-amiază | 3 | ✓ | `după │ -am │ iază` |
| bună-dimineața | 6 | ✓ | `b │ ună │ - │ dim │ inea │ ța` |
| floarea-soarelui | 5 | ✓ | `flo │ area │ -s │ oare │ lui` |
| e-mail | 2 | ✓ | `e │ -mail` |
| ex-ministru | 2 | ✓ | `ex │ -ministru` |
| Coca-Cola | 3 | ✓ | `C │ oca │ -Cola` |
| rămas-bun | 4 | ✓ | `ră │ mas │ - │ bun` |
| câine-lup | 4 | ✓ | `câ │ ine │ -l │ up` |
| sud-vest | 2 | ✓ | `sud │ -vest` |
| anti-COVID | 4 | ✓ | `anti │ - │ CO │ VID` |
| la-la-la | 3 | ✓ | `la │ -la │ -la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 11 | ✓ | `Nu │ ⟦mi-a⟧ │ ·spus │ ·nimeni │ ·că │ ⟦s-a⟧ │ ·mutat │ ⟦într-un⟧ │ ·alt │ ·oraș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 13 | ✓ | `Dacă │ ⟦l-aș⟧ │ ·fi │ ·știut │ , │ ⟦i-aș⟧ │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·ducă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 14 | ✓ | `⟦^⟧ │ ⟦mi-a⟧ │ ·zis │ ⟦c-o⟧ │ ·să │ ⟦mi-l⟧ │ ·aducă │ ·mâine │ , │ ·dar │ ⟦n-a⟧ │ ·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 14 | ✓ | `D │ ându │ -și │ ·seama │ ·că │ ⟦n-⟧ │ are │ ·timp │ , │ ⟦s-a⟧ │ ·grăbit │ ⟦să-i⟧ │ ·scrie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 10 | ✓ | `Spune │ -mi │ ⟦ce-ai⟧ │ ·făcut │ ·și │ ⟦nu-ți⟧ │ ·mai │ ·face │ ·griji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 10 | ✓ | `⟦^⟧ │ ⟦de-a⟧ │ ·lungul │ ·anilor │ , │ ⟦și-au⟧ │ ·construit │ ·singuri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 13 | ✓ | `⟦^⟧ │ ⟦te-am⟧ │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ ⟦n-am⟧ │ ·reușit │ ·să │ ·te │ ·găsesc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 14 | ✓ | `Ia │ -l │ ·de │ ·mână │ ·și │ ·du │ -l │ ·acasă │ , │ ·că │ ⟦s-a⟧ │ ·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 12 | ✓ | `Nu │ ·știu │ ·dacă │ ⟦mi-ar⟧ │ ·plăcea │ ·să │ ·mă │ ·mut │ ⟦într-o⟧ │ ·țară │ ·străină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 17 | ✓ | `⟦^⟧ │ ⟦ți-am⟧ │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ⟦nu-l⟧ │ ·mai │ ·lăsa │ ⟦să-și⟧ │ ·facă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 5 | ✓ | `Ș │ ti │ ința │ ·și │ ·țara` |
| Ştiinţa şi ţara | 5 | ✓ | `Ș │ ti │ ința │ ·și │ ·țara` |
| Stiinta si tara | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 9 | ✓ | `Ș │ T │ II │ NȚ │ A │ ·ȘI │ ·Ț │ A │ RA` |
| fată față | 3 | ✓ | `f │ ată │ ·față` |
| pește peste | 2 | ✓ | `pește │ ·peste` |
| mână mana | 2 | ✓ | `mână │ ·mana` |
| rău rau | 3 | ✓ | `ră │ u │ ·rau` |
| Țepeș | 4 | ✓ | `Ț │ e │ pe │ ș` |
| Ţepeş | 4 | ✓ | `Ț │ e │ pe │ ș` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 4 | ✓ | `Ș │ tefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `Mihai │ ·Eminescu` |
| Cluj-Napoca | 3 | ✓ | `C │ luj │ -Napoca` |
| Bistrița-Năsăud | 7 | ✓ | `B │ istri │ ța │ -N │ ă │ să │ ud` |
| Târgu Mureș | 4 | ✓ | `T │ âr │ gu │ ·Mureș` |
| Dunărea | 3 | ✓ | `D │ ună │ rea` |
| Munții Făgăraș | 4 | ✓ | `Mun │ ții │ ·Făgă │ raș` |
| Iași | 2 | ✓ | `I │ ași` |
| Timișoara | 3 | ✓ | `T │ imiș │ oara` |
| Constanța | 2 | ✓ | `Constan │ ța` |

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
| hotărârea definitivă și irevocabilă | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevoca │ bilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| click pe butonul de login | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| upload-ul fișierului | 4 | ✓ | `up │ load │ -ul │ ·fișierului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 5 | ✓ | `rele │ ase │ -ul │ ·de │ ·vineri` |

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
| Curtea Constituțională | 3 | ✓ | `Curtea │ ·Constitu │ țională` |
| în termen de 30 de zile | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| potrivit legii | 2 | ✓ | `potrivit │ ·legii` |
| s-a dus într-o zi la București | 6 | ✓ | `⟦s-a⟧ │ ·dus │ ⟦într-o⟧ │ ·zi │ ·la │ ·București` |
| De asemenea, s-a stabilit că nu e cazul. | 10 | ✓ | `De │ ·asemenea │ , │ ⟦s-a⟧ │ ·stabilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 11 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·privește │ , │ ⟦n-am⟧ │ ·nimic │ ·de │ ·adăugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 10 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ⟦l-am⟧ │ ·sunat │ ·a │ ·doua │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 14 | ✓ | `M │ âine │ ·dimineață │ ·ple │ căm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 14 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 13 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mire │ asma │ ·stu │ fului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 4 | ✓ | `in │ terna │ tion │ alization` |
| doesn't | 4 | ✓ | `do │ es │ n │ 't` |
| Tokenization splits text into pieces. | 11 | ✓ | `T │ ok │ eni │ zation │ ·sp │ li │ ts │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 12 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jum │ ps │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 9 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 16 | ✓ | `def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 15 | ✓ | `SE │ LECT │ ·* │ ·F │ ROM │ ·users │ ·W │ HE │ RE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| <div class="container"> | 9 | ✓ | `< │ div │ ·class │ =" │ con │ tain │ er │ " │ >` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 9 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| →Indentat↵→pe două rânduri | 8 | ✓ | `→ │ In │ den │ tat │ ↵ │ →pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 5 | ✓ | `Mulțumesc │ ! │ ·‹F0›‹9F› │ ‹98› │ ‹8A›` |
| CO₂ și H₂O | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 10 | ✓ | `„ │ ci │ tat │ ” │ ·– │ ·« │ gh │ ili │ mele │ »` |
