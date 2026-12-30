# roen-ent-sb-128k (clitic units + multi-word)

Family: RO-EN-entity-SuperBPE · vocabulary `128,000` · **1392** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 1 | ✓ | `pentru` |
| România | 1 | ✓ | `România` |
| București | 1 | ✓ | `București` |
| guvernul | 2 | ✓ | `guvern │ ul` |
| oamenii | 1 | ✓ | `oamenii` |
| frumoasă | 2 | ✓ | `frum │ oasă` |
| întotdeauna | 2 | ✓ | `înt │ otdeauna` |
| calculator | 1 | ✓ | `calculator` |
| dezvoltare | 1 | ✓ | `dezvoltare` |
| învățământ | 2 | ✓ | `învăță │ mânt` |
| sănătate | 3 | ✓ | `să │ nă │ tate` |
| mulțumesc | 2 | ✓ | `mulț │ umesc` |
| țară | 1 | ✓ | `țară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 2 | ✓ | `constitu │ ționalitate` |
| neconstituționalitatea | 4 | ✓ | `ne │ constitu │ țion │ alitatea` |
| responsabilitatea | 2 | ✓ | `responsa │ bilitatea` |
| internaționalizare | 3 | ✓ | `interna │ țion │ alizare` |
| antiinflaționist | 4 | ✓ | `anti │ inf │ la │ ționist` |
| binecuvântare | 3 | ✓ | `bine │ cuvân │ tare` |
| nemaipomenit | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| dezinformare | 3 | ✓ | `dez │ in │ formare` |
| autodeterminare | 4 | ✓ | `aut │ ode │ termin │ are` |
| electroalimentare | 2 | ✓ | `electro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 4 | ✓ | `casă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 8 | ✓ | `lu │ cre │ z │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| știu știm știuserăm știind | 7 | ✓ | `ști │ u │ ·știm │ ·ști │ useră │ m │ ·știind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotăr │ ând` |
| țară țara țării țărilor | 4 | ✓ | `țară │ ·țara │ ·țării │ ·țărilor` |
| pădure pădurea pădurii pădurilor | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 4 | ✓ | `⟦^⟧⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 4 | ✓ | `⟦^⟧⟦l-am⟧ │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 3 | ✓ | `Nu │ ⟦mi-a⟧·spus │ ·nimic.` |
| Într-o zi de vară. | 4 | ✓ | `⟦^⟧⟦într-o⟧ │ ·zi·de │ ·vară │ .` |
| N-am timp acum. | 3 | ✓ | `⟦^⟧⟦n-am⟧ │ ·timp │ ·acum.` |
| Să-și ia haina. | 5 | ✓ | `⟦^⟧ │ ⟦să-și⟧ │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 6 | ✓ | `D │ ându-i │ -le │ ,·a │ ·plecat │ .` |
| Ce-ai făcut? | 4 | ✓ | `⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| Dintr-un oraș mic. | 4 | ✓ | `⟦^⟧ │ ⟦dintr-un⟧ │ ·oraș │ ·mic.` |
| M-aș duce mâine. | 5 | ✓ | `⟦^⟧ │ ⟦m-aș⟧ │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 4 | ✓ | `⟦^⟧ │ ⟦i-am⟧·dat │ ·cartea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 5 | ✓ | `⟦^⟧ │ ⟦m-a⟧ │ ·sunat │ ·aseară │ .` |
| Te-a căutat cineva. | 5 | ✓ | `⟦^⟧ │ ⟦te-a⟧ │ ·căutat │ ·cineva │ .` |
| L-au prins pe hoț. | 7 | ✓ | `⟦^⟧ │ ⟦l-au⟧ │ ·prins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 5 | ✓ | `⟦^⟧ │ ⟦i-au⟧ │ ·scris │ ·o·scrisoare │ .` |
| Ne-a invitat la masă. | 6 | ✓ | `⟦^⟧ │ ⟦ne-a⟧ │ ·invitat │ ·la │ ·masă │ .` |
| V-a plăcut filmul? | 5 | ✓ | `⟦^⟧ │ ⟦v-a⟧ │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 5 | ✓ | `⟦^⟧ │ ⟦le-am⟧ │ ·spus │ ·adevărul │ .` |
| Ți-am adus ceva. | 4 | ✓ | `⟦^⟧ │ ⟦ți-am⟧ │ ·adus │ ·ceva.` |
| Mi-ai promis. | 4 | ✓ | `⟦^⟧ │ ⟦mi-ai⟧ │ ·promis │ .` |
| S-au întâlnit la gară. | 5 | ✓ | `⟦^⟧⟦s-au⟧ │ ·întâlnit │ ·la │ ·gară │ .` |
| Și-a cumpărat o mașină. | 6 | ✓ | `⟦^⟧ │ ⟦și-a⟧ │ ·cumpărat │ ·o │ ·mașină │ .` |
| Și-au luat rămas-bun. | 6 | ✓ | `⟦^⟧ │ ⟦și-au⟧ │ ·luat │ ·rămas │ -bun │ .` |
| V-ați gândit bine? | 5 | ✓ | `⟦^⟧ │ ⟦v-ați⟧ │ ·gândit │ ·bine │ ?` |
| Ne-ați ajutat mult. | 4 | ✓ | `⟦^⟧ │ ⟦ne-ați⟧ │ ·ajutat │ ·mult.` |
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
| Li-l arăt eu. | 4 | ✓ | `⟦^⟧ │ ⟦li-l⟧ │ ·arăt │ ·eu.` |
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
| N-am înțeles. | 3 | ✓ | `⟦^⟧⟦n-am⟧ │ ·înțeles │ .` |
| N-a venit nimeni. | 5 | ✓ | `⟦^⟧ │ ⟦n-a⟧ │ ·venit │ ·nimeni │ .` |
| N-au plecat încă. | 5 | ✓ | `⟦^⟧ │ ⟦n-au⟧ │ ·plecat │ ·încă │ .` |
| N-ai dreptate. | 3 | ✓ | `⟦^⟧ │ ⟦n-ai⟧ │ ·dreptate.` |
| N-ați auzit? | 4 | ✓ | `⟦^⟧ │ ⟦n-ați⟧ │ ·auzit │ ?` |
| N-aș zice asta. | 4 | ✓ | `⟦^⟧ │ ⟦n-aș⟧ │ ·zice │ ·asta.` |
| N-o cunosc. | 4 | ✓ | `⟦^⟧ │ ⟦n-o⟧ │ ·cunosc │ .` |
| N-are rost. | 4 | ✓ | `⟦^⟧ │ ⟦n-⟧are │ ·rost │ .` |
| Nu-i nimic. | 2 | ✓ | `⟦^⟧⟦nu-i⟧ │ ·nimic.` |
| Nu-l mai văd. | 5 | ✓ | `⟦^⟧ │ ⟦nu-l⟧ │ ·mai │ ·văd │ .` |
| Nu-mi place. | 3 | ✓ | `⟦^⟧ │ ⟦nu-mi⟧ │ ·place.` |
| Nu-ți face griji. | 5 | ✓ | `⟦^⟧ │ ⟦nu-ți⟧ │ ·face │ ·griji │ .` |
| Nu-s acasă. | 4 | ✓ | `⟦^⟧ │ ⟦nu-s⟧ │ ·acasă │ .` |
| N-o să meargă. | 4 | ✓ | `⟦^⟧ │ ⟦n-o⟧ │ ·să·meargă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 4 | ✓ | `⟦^⟧ │ ⟦m-aș⟧ │ ·bucura │ .` |
| L-aș întreba. | 4 | ✓ | `⟦^⟧ │ ⟦l-aș⟧ │ ·întreba │ .` |
| S-ar putea. | 3 | ✓ | `⟦^⟧ │ ⟦s-ar⟧·putea │ .` |
| I-ar plăcea. | 4 | ✓ | `⟦^⟧ │ ⟦i-ar⟧ │ ·plăcea │ .` |
| Ne-am duce dacă am putea. | 5 | ✓ | `⟦^⟧⟦ne-am⟧ │ ·duce │ ·dacă │ ·am·putea │ .` |
| V-ați supăra? | 5 | ✓ | `⟦^⟧ │ ⟦v-ați⟧ │ ·supă │ ra │ ?` |
| Să-mi spui tot. | 5 | ✓ | `⟦^⟧ │ ⟦să-mi⟧ │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 5 | ✓ | `⟦^⟧ │ ⟦să-ți⟧ │ ·fie │ ·de │ ·bine.` |
| Să-i spunem. | 4 | ✓ | `⟦^⟧ │ ⟦să-i⟧ │ ·spunem │ .` |
| Să-l chemăm. | 5 | ✓ | `⟦^⟧ │ ⟦să-l⟧ │ ·che │ măm │ .` |
| Să-și facă temele. | 4 | ✓ | `⟦^⟧ │ ⟦să-și⟧·facă │ ·temele │ .` |
| O să-l sun. | 4 | ✓ | `O │ ⟦să-l⟧ │ ·sun │ .` |
| Am să-ți scriu. | 4 | ✓ | `Am │ ⟦să-ți⟧ │ ·scriu │ .` |
| Hai s-o facem! | 4 | ✓ | `Hai │ ⟦s-o⟧ │ ·facem │ !` |
| Ar fi bine s-o știi. | 6 | ✓ | `Ar │ ·fi │ ·bine │ ⟦s-o⟧ │ ·știi │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 2 | ✓ | `⟦^⟧⟦într-un⟧ │ ·an.` |
| Dintr-o dată. | 4 | ✓ | `⟦^⟧ │ ⟦dintr-o⟧ │ ·dată │ .` |
| Printr-un miracol. | 4 | ✓ | `⟦^⟧ │ ⟦printr-un⟧ │ ·miracol │ .` |
| Printr-o fereastră. | 4 | ✓ | `⟦^⟧ │ ⟦printr-o⟧ │ ·fereastră │ .` |
| Dintr-un motiv. | 4 | ✓ | `⟦^⟧ │ ⟦dintr-un⟧ │ ·motiv │ .` |
| De-a lungul râului. | 4 | ✓ | `⟦^⟧ │ ⟦de-a⟧·lungul │ ·râului │ .` |
| Pe-a doua zi. | 4 | ✓ | `⟦^⟧ │ ⟦pe-a⟧ │ ·doua │ ·zi.` |
| De-a dreptul. | 3 | ✓ | `⟦^⟧ │ ⟦de-a⟧·dreptul │ .` |
| De-un an. | 3 | ✓ | `⟦^⟧ │ ⟦de-un⟧ │ ·an.` |
| Pe-un drum lung. | 5 | ✓ | `⟦^⟧ │ ⟦pe-un⟧ │ ·drum │ ·lung │ .` |
| Câte-o dată. | 4 | ✓ | `Câte │ -o │ ·dată │ .` |
| Într-însul. | 5 | ✓ | `⟦^⟧ │ ⟦într-⟧ │ în │ sul │ .` |
| La-nceput a fost cuvântul. | 7 | ✓ | `⟦^⟧ │ ⟦la-⟧ │ n │ ceput │ ·a·fost │ ·cuvântul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| Dă-mi-l! | 4 | ✓ | `Dă │ -mi │ -l │ !` |
| Adu-mi-o aici. | 4 | ✓ | `Adu │ -mi │ -o │ ·aici.` |
| Du-te acasă! | 4 | ✓ | `Du │ -te │ ·acasă │ !` |
| Uită-te la mine. | 5 | ✓ | `U │ ită │ -te │ ·la·mine │ .` |
| Ia-l cu tine. | 4 | ✓ | `Ia │ -l │ ·cu·tine │ .` |
| Lasă-mă în pace. | 5 | ✓ | `Lasă │ -mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 3 | ✓ | `Fă │ -o │ ·acum.` |
| Spuneți-mi! | 4 | ✓ | `Spune │ ți │ -mi │ !` |
| Dați-mi-le! | 5 | ✓ | `Da │ ți │ -mi │ -le │ !` |
| Zi-i ce vrei. | 4 | ✓ | `Zi │ -i │ ·ce·vrei │ .` |
| Las-o baltă. | 4 | ✓ | `Las │ -o │ ·bal │ tă.` |
| Ajută-ne! | 4 | ✓ | `Aj │ ută │ -ne │ !` |
| Întoarce-te! | 4 | ✓ | `În │ toarce │ -te │ !` |
| Gândește-te bine. | 4 | ✓ | `G │ ândește │ -te │ ·bine.` |
| Spunându-mi asta, a plecat. | 7 | ✓ | `Spun │ ându │ -mi │ ·asta │ ,·a │ ·plecat │ .` |
| Făcându-se seară. | 5 | ✓ | `Fă │ cându │ -se │ ·seară │ .` |
| Dându-și seama de greșeală. | 5 | ✓ | `D │ ându-și │ ·seama·de │ ·greșeală │ .` |
| Fără a-l întreba. | 4 | ✓ | `Fără │ ⟦a-l⟧ │ ·întreba │ .` |
| Înainte de a-și da seama. | 4 | ✓ | `Înainte │ ·de⟦a-și⟧ │ ·da·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 5 | ✓ | `Dus │ u │ -s │ -a │ .` |
| Văzutu-l-am. | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| Fost-a odată ca niciodată. | 6 | ✓ | `Fost │ -a │ ·odată │ ·ca │ ·niciodată │ .` |
| Inima-mi bate. | 4 | ✓ | `Inima │ -mi │ ·bate │ .` |
| Mama-ți spune. | 4 | ✓ | `Mama │ -ți │ ·spune │ .` |
| Casa-i mare. | 3 | ✓ | `Casa │ -i │ ·mare.` |
| Uite-l! | 3 | ✓ | `Uite │ -l │ !` |
| Iată-l! | 3 | ✓ | `Iată │ -l │ !` |
| Iat-o! | 4 | ✓ | `I │ at │ -o │ !` |
| Adu-ți aminte. | 4 | ✓ | `Adu │ -ți │ ·aminte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 4 | ✓ | `⟦^⟧ │ ⟦c-am⟧ │ ·zis │ ·eu.` |
| C-o să plouă. | 5 | ✓ | `⟦^⟧ │ ⟦c-o⟧ │ ·să │ ·plouă │ .` |
| Că-i frig. | 4 | ✓ | `⟦^⟧ │ ⟦că-i⟧ │ ·frig │ .` |
| De-aia am venit. | 5 | ✓ | `⟦^⟧ │ ⟦de-aia⟧ │ ·am │ ·venit │ .` |
| D-aia. | 3 | ✓ | `⟦^⟧ │ ⟦d-aia⟧ │ .` |
| De-acum înainte. | 4 | ✓ | `⟦^⟧ │ ⟦de-acum⟧ │ ·înainte │ .` |
| Pe-acolo. | 3 | ✓ | `⟦^⟧ │ ⟦pe-acolo⟧ │ .` |
| P-aici. | 3 | ✓ | `⟦^⟧ │ ⟦p-aici⟧ │ .` |
| Ca-n povești. | 4 | ✓ | `⟦^⟧ │ ⟦ca-n⟧ │ ·povești │ .` |
| Pân-acum. | 3 | ✓ | `⟦^⟧ │ ⟦pân-acum⟧ │ .` |
| Mi-e foame. | 3 | ✓ | `⟦^⟧⟦mi-e⟧ │ ·foame │ .` |
| Ți-e dor de casă? | 5 | ✓ | `⟦^⟧ │ ⟦ți-e⟧ │ ·dor │ ·de·casă │ ?` |
| Care-i problema? | 4 | ✓ | `⟦^⟧ │ ⟦care-i⟧ │ ·problema │ ?` |
| Ce-i asta? | 3 | ✓ | `⟦^⟧ │ ⟦ce-i⟧ │ ·asta?` |
| Cine-a fost? | 4 | ✓ | `⟦^⟧ │ ⟦cine-a⟧ │ ·fost │ ?` |
| Unde-ai fost? | 4 | ✓ | `⟦^⟧ │ ⟦unde-ai⟧ │ ·fost │ ?` |
| Cum ți-a mers? | 4 | ✓ | `Cum │ ⟦ți-a⟧ │ ·mers │ ?` |
| Când l-ai văzut? | 4 | ✓ | `Când │ ⟦l-ai⟧ │ ·văzut │ ?` |
| Mi-s dragi. | 4 | ✓ | `⟦^⟧ │ ⟦mi-s⟧ │ ·dragi │ .` |
| Nu-i așa? | 3 | ✓ | `⟦^⟧⟦nu-i⟧ │ ·așa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 8 | ✓ | `⟦^^⟧ │ ⟦s-a⟧ │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| ÎNTR-O ZI. | 4 | ✓ | `⟦^^⟧ │ ⟦într-o⟧ │ ·ZI │ .` |
| s-a dus. | 2 | ✓ | `⟦s-a⟧·dus │ .` |
| Sa-mi spui. | 4 | ✓ | `⟦^⟧ │ ⟦~⟧⟦să-mi⟧ │ ·spui │ .` |
| Si-a luat haina. | 5 | ✓ | `⟦^⟧ │ ⟦~⟧⟦și-a⟧ │ ·luat │ ·haina │ .` |
| Intr-o zi. | 2 | ✓ | `⟦^⟧⟦~⟧⟦într-o⟧ │ ·zi.` |
| Da-mi-l! | 4 | ✓ | `Da │ -mi │ -l │ !` |
| Dandu-i-le. | 4 | ✓ | `D │ andu-i │ -le │ .` |
| Sa-si ia haina. | 5 | ✓ | `⟦^⟧ │ ⟦~⟧⟦să-și⟧ │ ·ia │ ·haina │ .` |
| S–a dus. | 4 | ✓ | `⟦^⟧ │ ⟦–⟧ │ ⟦s-a⟧·dus │ .` |
| S‑a dus. | 4 | ✓ | `⟦^⟧ │ ⟦‑⟧ │ ⟦s-a⟧·dus │ .` |
| S - a dus. | 4 | ✓ | `S │ ·-·a │ ·dus │ .` |
| Sa dus acasă. | 4 | ✓ | `Sa │ ·dus │ ·acasă │ .` |
| S'a dus. | 4 | ✓ | `⟦^⟧ │ ⟦'⟧ │ ⟦s-a⟧·dus │ .` |
| Într'o zi. | 4 | ✓ | `⟦^⟧ │ ⟦'⟧ │ ⟦într-o⟧ │ ·zi.` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 6 | ✓ | `Ia │ ·cartea │ .⟦^⟧ │ ⟦i-a⟧·dat │ ·cartea │ .` |
| Casa sa. S-a dus acasă. | 6 | ✓ | `Casa │ ·sa │ .⟦^⟧⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| Merg la mare. L-a văzut. | 6 | ✓ | `Merg │ ·la·mare │ .⟦^⟧ │ ⟦l-a⟧ │ ·văzut │ .` |
| Mama. M-am dus. | 4 | ✓ | `Mama │ .⟦^⟧⟦m-am⟧ │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 6 | ✓ | `Nea │ ·Ion │ .⟦^⟧ │ ⟦ne-a⟧ │ ·sunat │ .` |
| Vă rog. V-a sunat cineva. | 7 | ✓ | `Vă │ ·rog │ .⟦^⟧ │ ⟦v-a⟧ │ ·sunat │ ·cineva │ .` |
| Sau poate. S-au dus. | 5 | ✓ | `Sau │ ·poate │ .⟦^⟧⟦s-au⟧ │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 5 | ✓ | `Ceai │ .⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 6 | ✓ | `Mai │ ·vino │ .⟦^⟧ │ ⟦m-ai⟧ │ ·uitat │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 2 | ✓ | `nord │ -est` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| a II-a oară | 3 | ✓ | `a │ ·II-a │ ·oară` |
| prim-ministru | 2 | ✓ | `prim │ -ministru` |
| după-amiază | 2 | ✓ | `după │ -amiază` |
| bună-dimineața | 3 | ✓ | `bună │ -dim │ ineața` |
| floarea-soarelui | 3 | ✓ | `flo │ area │ -soarelui` |
| e-mail | 2 | ✓ | `e │ -mail` |
| ex-ministru | 2 | ✓ | `ex │ -ministru` |
| Coca-Cola | 2 | ✓ | `Coca │ -Cola` |
| rămas-bun | 3 | ✓ | `ră │ mas │ -bun` |
| câine-lup | 4 | ✓ | `câ │ ine │ -l │ up` |
| sud-vest | 2 | ✓ | `sud │ -vest` |
| anti-COVID | 3 | ✓ | `anti │ -CO │ VID` |
| la-la-la | 3 | ✓ | `la │ -la │ -la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 9 | ✓ | `Nu │ ⟦mi-a⟧·spus │ ·nimeni │ ·că │ ⟦s-a⟧·mutat │ ⟦într-un⟧ │ ·alt │ ·oraș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 11 | ✓ | `Dacă │ ⟦l-aș⟧ │ ·fi │ ·știut │ , │ ⟦i-aș⟧ │ ·fi │ ·spus │ ·să·nu·se │ ·ducă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 11 | ✓ | `⟦^⟧ │ ⟦mi-a⟧·zis │ ⟦c-o⟧ │ ·să │ ⟦mi-l⟧ │ ·aducă │ ·mâine │ ,·dar │ ⟦n-a⟧·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 11 | ✓ | `D │ ându-și │ ·seama │ ·că │ ⟦n-⟧are │ ·timp │ ,⟦s-a⟧ │ ·grăbit │ ⟦să-i⟧ │ ·scrie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 10 | ✓ | `Spune │ -mi │ ⟦ce-ai⟧ │ ·făcut │ ·și │ ⟦nu-ți⟧ │ ·mai │ ·face │ ·griji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 8 | ✓ | `⟦^⟧ │ ⟦de-a⟧·lungul·anilor │ , │ ⟦și-au⟧ │ ·construit │ ·singuri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 10 | ✓ | `⟦^⟧ │ ⟦te-am⟧ │ ·căutat │ ·peste·tot │ ,·dar │ ⟦n-am⟧ │ ·reușit │ ·să·te │ ·găsesc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 11 | ✓ | `Ia │ -l │ ·de·mână │ ·și │ ·du │ -l │ ·acasă │ ,·că │ ⟦s-a⟧·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 11 | ✓ | `Nu │ ·știu │ ·dacă │ ⟦mi-ar⟧ │ ·plăcea │ ·să·mă │ ·mut │ ⟦într-o⟧ │ ·țară │ ·străină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 13 | ✓ | `⟦^⟧ │ ⟦ți-am⟧ │ ·spus │ ·de·o │ ·mie │ ·de·ori │ : │ ⟦nu-l⟧ │ ·mai │ ·lăsa │ ⟦să-și⟧·facă │ ·de·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| Ştiinţa şi ţara | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| Stiinta si tara | 3 | ✓ | `Stiinta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 6 | ✓ | `ȘT │ II │ NȚA │ ·ȘI │ ·Ț │ ARA` |
| fată față | 2 | ✓ | `fată │ ·față` |
| pește peste | 2 | ✓ | `pește │ ·peste` |
| mână mana | 2 | ✓ | `mână │ ·mana` |
| rău rau | 3 | ✓ | `ră │ u │ ·rau` |
| Țepeș | 3 | ✓ | `Ț │ e │ peș` |
| Ţepeş | 3 | ✓ | `Ț │ e │ peș` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 2 | ✓ | `Ștefan │ ·cel·Mare` |
| Mihai Eminescu | 1 | ✓ | `Mihai·Eminescu` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| Bistrița-Năsăud | 6 | ✓ | `B │ istri │ ța │ -N │ ă │ săud` |
| Târgu Mureș | 3 | ✓ | `Târ │ gu │ ·Mureș` |
| Dunărea | 1 | ✓ | `Dunărea` |
| Munții Făgăraș | 2 | ✓ | `Munții │ ·Făgăraș` |
| Iași | 2 | ✓ | `I │ ași` |
| Timișoara | 2 | ✓ | `T │ imișoara` |
| Constanța | 1 | ✓ | `Constanța` |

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
| Art. 5 alin. (2) lit. b) | 7 | ✓ | `Art. │ · │ 5 │ ·alin.·( │ 2 │ )·lit. │ ·b)` |
| OUG nr. 155/2024 | 11 | ✓ | `OUG │ ·nr. │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 5 | ✓ | `Monitorul │ ·Oficial │ ·al·României │ ,·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 7 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile │ ·lucrătoare` |
| Codul de procedură civilă | 3 | ✓ | `Codul │ ·de·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevoca │ bilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| fine-tuning-ul modelului | 5 | ✓ | `fine │ -tun │ ing │ -ul │ ·modelului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| click pe butonul de login | 4 | ✓ | `click │ ·pe·butonul │ ·de │ ·login` |
| upload-ul fișierului | 4 | ✓ | `up │ load │ -ul │ ·fișierului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 4 | ✓ | `rele │ ase │ -ul·de │ ·vineri` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 2 | ✓ | `de │ ·asemenea` |
| în ceea ce privește | 2 | ✓ | `în │ ·ceea·ce·privește` |
| în conformitate cu | 2 | ✓ | `în │ ·conformitate·cu` |
| pe de altă parte | 2 | ✓ | `pe │ ·de·altă·parte` |
| în același timp | 2 | ✓ | `în │ ·același·timp` |
| din ce în ce mai mult | 4 | ✓ | `din │ ·ce │ ·în·ce │ ·mai·mult` |
| cu toate acestea | 2 | ✓ | `cu │ ·toate·acestea` |
| în primul rând | 2 | ✓ | `în │ ·primul·rând` |
| la nivel național | 3 | ✓ | `la │ ·nivel │ ·național` |
| în cazul în care | 2 | ✓ | `în │ ·cazul·în·care` |
| Monitorul Oficial al României | 3 | ✓ | `Monitorul │ ·Oficial │ ·al·României` |
| Uniunea Europeană | 2 | ✓ | `Uniunea │ ·Europeană` |
| Banca Națională a României | 3 | ✓ | `Banca │ ·Națională │ ·a·României` |
| Curtea Constituțională | 2 | ✓ | `Curtea │ ·Constituțională` |
| în termen de 30 de zile | 6 | ✓ | `în │ ·termen·de │ · │ 3 │ 0 │ ·de·zile` |
| potrivit legii | 2 | ✓ | `potrivit │ ·legii` |
| s-a dus într-o zi la București | 3 | ✓ | `⟦s-a⟧·dus │ ⟦într-o⟧·zi │ ·la·București` |
| De asemenea, s-a stabilit că nu e cazul. | 6 | ✓ | `De·asemenea, │ ⟦s-a⟧·stabilit │ ·că │ ·nu·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 8 | ✓ | `În │ ·ceea·ce │ ·mă │ ·privește │ ,⟦n-am⟧ │ ·nimic·de │ ·adăugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 5 | ✓ | `Cu·toate·acestea, │ ⟦l-am⟧ │ ·sunat │ ·a·doua │ ·zi.` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 8 | ✓ | `Banca │ ·Națională │ ·a·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 6 | ✓ | `Copiii │ ·învață │ ·la·școală │ ·despre │ ·istoria │ ·țării.` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 11 | ✓ | `M │ âine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de·la·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 8 | ✓ | `Legea │ ·intră │ ·în·vigoare │ ·la │ ·trei │ ·zile·de·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 13 | ✓ | `Nu │ ·știu │ ·dacă │ ·o·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 3 | ✓ | `interna │ tion │ alization` |
| doesn't | 3 | ✓ | `do │ es │ n't` |
| Tokenization splits text into pieces. | 11 | ✓ | `T │ ok │ eni │ zation │ ·sp │ li │ ts │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 9 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 9 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 15 | ✓ | `def │ ·get │ _ │ user │ _name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 13 | ✓ | `SE │ LECT │ ·* │ ·FROM │ ·users │ ·W │ HERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 12 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ ·}` |
| <div class="container"> | 7 | ✓ | `< │ div │ ·class │ =" │ con │ tainer │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 8 | ✓ | `Anexa │ ·nr. │ · │ 2 │ ············ │ Tabelul │ · │ 3` |
| →Indentat↵→pe două rânduri | 7 | ✓ | `→In │ den │ tat │ ↵ │ →pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 4 | ✓ | `Mulțumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 8 | ✓ | `„ │ citat │ ”·– │ ·« │ gh │ ili │ mele │ »` |
