# roen-uni-64k

Family: Unigram-byte · vocabulary `64,000` · **1853** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `şi` |
| pentru | 1 | ✓ | `pentru` |
| România | 2 | ✓ | `Români │ a` |
| București | 1 | ✓ | `Bucureşti` |
| guvernul | 2 | ✓ | `guvern │ ul` |
| oamenii | 2 | ✓ | `oameni │ i` |
| frumoasă | 2 | ✓ | `frumoas │ ă` |
| întotdeauna | 3 | ✓ | `în │ totdeaun │ a` |
| calculator | 1 | ✓ | `calculator` |
| dezvoltare | 1 | ✓ | `dezvoltare` |
| învățământ | 3 | ✓ | `în │ văţ │ ământ` |
| sănătate | 3 | ✓ | `s │ ănă │ tate` |
| mulțumesc | 4 | ✓ | `mul │ ţu │ m │ esc` |
| țară | 2 | ✓ | `ţar │ ă` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 1 | ✓ | `constituţionalitate` |
| neconstituționalitatea | 3 | ✓ | `ne │ constituţionalitate │ a` |
| responsabilitatea | 2 | ✓ | `responsabil │ itatea` |
| internaționalizare | 3 | ✓ | `inter │ naţional │ izare` |
| antiinflaționist | 6 | ✓ | `anti │ in │ f │ l │ aţi │ onist` |
| binecuvântare | 3 | ✓ | `bine │ cuvânt │ are` |
| nemaipomenit | 4 | ✓ | `ne │ mai │ po │ menit` |
| dezinformare | 3 | ✓ | `dez │ in │ formare` |
| autodeterminare | 2 | ✓ | `auto │ determinare` |
| electroalimentare | 2 | ✓ | `electro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 5 | ✓ | `casă │ ·casa │ ·casei │ ·case │ lor` |
| copil copilul copilului copiilor | 6 | ✓ | `copil │ ·copilul │ ·copilulu │ i │ ·copii │ lor` |
| frumos frumoasă frumoși frumoaselor | 6 | ✓ | `frumos │ ·frumoas │ ă │ ·frumoşi │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 8 | ✓ | `luc │ rez │ ·lucră │ m │ ·lucra │ seră │ m │ ·lucrând` |
| știu știm știuserăm știind | 8 | ✓ | `şti │ u │ ·şti │ m │ ·ştiu │ seră │ m │ ·ştiind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `hot │ ă │ răsc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotărâ │ nd` |
| țară țara țării țărilor | 6 | ✓ | `ţar │ ă │ ·ţara │ ·ţării │ ·ţări │ lor` |
| pădure pădurea pădurii pădurilor | 8 | ✓ | `pă │ dur │ e │ ·pădure │ a │ ·pădurii │ ·păduri │ lor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 6 | ✓ | `S │ -a │ ·dus │ ·acas │ ă │ .` |
| L-am văzut ieri. | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 7 | ✓ | `Într │ -o │ ·zi │ ·de │ · │ vară │ .` |
| N-am timp acum. | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 8 | ✓ | `Să │ -şi │ · │ i │ a │ ·hain │ a │ .` |
| Spune-mi-o! | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 11 | ✓ | `D │ ându │ - │ i │ - │ le │ , │ · │ a │ ·plecat │ .` |
| Ce-ai făcut? | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| M-aș duce mâine. | 6 | ✓ | `M │ -aş │ ·duce │ ·mâin │ e │ .` |
| I-am dat cartea. | 6 | ✓ | `I │ -am │ ·dat │ ·carte │ a │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 6 | ✓ | `M │ -a │ ·sunat │ ·asear │ ă │ .` |
| Te-a căutat cineva. | 5 | ✓ | `Te │ -a │ ·căutat │ ·cineva │ .` |
| L-au prins pe hoț. | 7 | ✓ | `L │ -au │ ·prin │ s │ ·pe │ ·hoţ │ .` |
| I-au scris o scrisoare. | 7 | ✓ | `I │ -au │ ·scris │ · │ o │ ·scrisoare │ .` |
| Ne-a invitat la masă. | 7 | ✓ | `Ne │ -a │ ·invitat │ ·la │ ·mas │ ă │ .` |
| V-a plăcut filmul? | 5 | ✓ | `V │ -a │ ·plăcut │ ·filmul │ ?` |
| Le-am spus adevărul. | 5 | ✓ | `Le │ -am │ ·spus │ ·adevărul │ .` |
| Ți-am adus ceva. | 5 | ✓ | `Ţi │ -am │ ·adus │ ·ceva │ .` |
| Mi-ai promis. | 4 | ✓ | `Mi │ -ai │ ·promis │ .` |
| S-au întâlnit la gară. | 7 | ✓ | `S │ -au │ ·întâlnit │ ·la │ ·gar │ ă │ .` |
| Și-a cumpărat o mașină. | 7 | ✓ | `Şi │ -a │ ·cumpărat │ · │ o │ ·maşină │ .` |
| Și-au luat rămas-bun. | 7 | ✓ | `Şi │ -au │ ·luat │ ·rămas │ - │ bun │ .` |
| V-ați gândit bine? | 5 | ✓ | `V │ -aţi │ ·gândit │ ·bine │ ?` |
| Ne-ați ajutat mult. | 5 | ✓ | `Ne │ -aţi │ ·ajutat │ ·mult │ .` |
| L-ați văzut? | 4 | ✓ | `L │ -aţi │ ·văzut │ ?` |
| M-ați înțeles? | 4 | ✓ | `M │ -aţi │ ·înţeles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 6 | ✓ | `Mi │ -l │ ·dai │ ·şi │ ·mie │ ?` |
| Ți-o dau mâine. | 6 | ✓ | `Ţi │ -o │ ·dau │ ·mâin │ e │ .` |
| I-l trimit azi. | 5 | ✓ | `I │ -l │ ·trimit │ ·azi │ .` |
| Ni-l prezintă directorul. | 6 | ✓ | `N │ i │ -l │ ·prezintă │ ·directorul │ .` |
| Vi-l recomand. | 4 | ✓ | `Vi │ -l │ ·recomand │ .` |
| Li-l arăt eu. | 6 | ✓ | `L │ i │ -l │ ·arăt │ ·eu │ .` |
| Mi-i aduce fratele. | 7 | ✓ | `Mi │ - │ i │ ·aduce │ ·frate │ le │ .` |
| Ți-le dau înapoi. | 6 | ✓ | `Ţi │ - │ le │ ·dau │ ·înapoi │ .` |
| Mi l-a dat ieri. | 7 | ✓ | `Mi │ · │ l │ -a │ ·dat │ ·ieri │ .` |
| Ți l-am trimis. | 6 | ✓ | `Ţi │ · │ l │ -am │ ·trimis │ .` |
| Nu ți le-am dat. | 8 | ✓ | `Nu │ · │ ţi │ · │ le │ -am │ ·dat │ .` |
| Și l-a asumat. | 6 | ✓ | `Şi │ · │ l │ -a │ ·asumat │ .` |
| Să mi-l dai. | 5 | ✓ | `Să │ ·mi │ -l │ ·dai │ .` |
| Nu mi-o mai cere. | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 4 | ✓ | `N │ -am │ ·înţeles │ .` |
| N-a venit nimeni. | 5 | ✓ | `N │ -a │ ·venit │ ·nimeni │ .` |
| N-au plecat încă. | 5 | ✓ | `N │ -au │ ·plecat │ ·încă │ .` |
| N-ai dreptate. | 4 | ✓ | `N │ -ai │ ·dreptate │ .` |
| N-ați auzit? | 4 | ✓ | `N │ -aţi │ ·auzit │ ?` |
| N-aș zice asta. | 5 | ✓ | `N │ -aş │ ·zice │ ·asta │ .` |
| N-o cunosc. | 4 | ✓ | `N │ -o │ ·cunosc │ .` |
| N-are rost. | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| Nu-i nimic. | 5 | ✓ | `Nu │ - │ i │ ·nimic │ .` |
| Nu-l mai văd. | 5 | ✓ | `Nu │ -l │ ·mai │ ·văd │ .` |
| Nu-mi place. | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| Nu-ți face griji. | 5 | ✓ | `Nu │ -ţi │ ·face │ ·griji │ .` |
| Nu-s acasă. | 6 | ✓ | `Nu │ - │ s │ ·acas │ ă │ .` |
| N-o să meargă. | 6 | ✓ | `N │ -o │ ·să │ ·mearg │ ă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 4 | ✓ | `M │ -aş │ ·bucura │ .` |
| L-aș întreba. | 4 | ✓ | `L │ -aş │ ·întreba │ .` |
| S-ar putea. | 4 | ✓ | `S │ -ar │ ·putea │ .` |
| I-ar plăcea. | 4 | ✓ | `I │ -ar │ ·plăcea │ .` |
| Ne-am duce dacă am putea. | 7 | ✓ | `Ne │ -am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| V-ați supăra? | 4 | ✓ | `V │ -aţi │ ·supăra │ ?` |
| Să-mi spui tot. | 5 | ✓ | `Să │ -mi │ ·spui │ ·tot │ .` |
| Să-ți fie de bine. | 6 | ✓ | `Să │ -ţi │ ·fie │ ·de │ ·bine │ .` |
| Să-i spunem. | 5 | ✓ | `Să │ - │ i │ ·spunem │ .` |
| Să-l chemăm. | 6 | ✓ | `Să │ -l │ ·chem │ ă │ m │ .` |
| Să-și facă temele. | 7 | ✓ | `Să │ -şi │ ·fac │ ă │ ·teme │ le │ .` |
| O să-l sun. | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| Am să-ți scriu. | 6 | ✓ | `Am │ ·să │ -ţi │ ·scri │ u │ .` |
| Hai s-o facem! | 6 | ✓ | `Hai │ · │ s │ -o │ ·facem │ !` |
| Ar fi bine s-o știi. | 8 | ✓ | `Ar │ ·fi │ ·bine │ · │ s │ -o │ ·ştii │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 4 | ✓ | `Într │ -un │ ·an │ .` |
| Dintr-o dată. | 4 | ✓ | `Dintr │ -o │ ·dată │ .` |
| Printr-un miracol. | 4 | ✓ | `Printr │ -un │ ·miracol │ .` |
| Printr-o fereastră. | 5 | ✓ | `Printr │ -o │ ·fereastr │ ă │ .` |
| Dintr-un motiv. | 4 | ✓ | `Dintr │ -un │ ·motiv │ .` |
| De-a lungul râului. | 6 | ✓ | `De │ -a │ ·lungul │ ·râ │ ului │ .` |
| Pe-a doua zi. | 5 | ✓ | `Pe │ -a │ ·doua │ ·zi │ .` |
| De-a dreptul. | 4 | ✓ | `De │ -a │ ·dreptul │ .` |
| De-un an. | 4 | ✓ | `De │ -un │ ·an │ .` |
| Pe-un drum lung. | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 5 | ✓ | `Cât │ e │ -o │ ·dată │ .` |
| Într-însul. | 6 | ✓ | `Într │ - │ în │ s │ ul │ .` |
| La-nceput a fost cuvântul. | 8 | ✓ | `La │ - │ nceput │ · │ a │ ·fost │ ·cuvântul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 4 | ✓ | `Spune │ -mi │ ·adevărul │ !` |
| Dă-mi-l! | 5 | ✓ | `D │ ă │ -mi │ -l │ !` |
| Adu-mi-o aici. | 7 | ✓ | `A │ d │ u │ -mi │ -o │ ·aici │ .` |
| Du-te acasă! | 5 | ✓ | `Du │ -te │ ·acas │ ă │ !` |
| Uită-te la mine. | 6 | ✓ | `Uit │ ă │ -te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 6 | ✓ | `I │ a │ -l │ ·cu │ ·tine │ .` |
| Lasă-mă în pace. | 7 | ✓ | `La │ s │ ă │ -mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 5 | ✓ | `F │ ă │ -o │ ·acum │ .` |
| Spuneți-mi! | 4 | ✓ | `Spune │ ţi │ -mi │ !` |
| Dați-mi-le! | 6 | ✓ | `D │ aţi │ -mi │ - │ le │ !` |
| Zi-i ce vrei. | 7 | ✓ | `Zi │ - │ i │ ·ce │ · │ vrei │ .` |
| Las-o baltă. | 6 | ✓ | `La │ s │ -o │ ·bal │ tă │ .` |
| Ajută-ne! | 4 | ✓ | `Ajut │ ă │ -ne │ !` |
| Întoarce-te! | 4 | ✓ | `În │ toarce │ -te │ !` |
| Gândește-te bine. | 6 | ✓ | `G │ ând │ eşte │ -te │ ·bine │ .` |
| Spunându-mi asta, a plecat. | 10 | ✓ | `S │ pun │ ându │ -mi │ ·asta │ , │ · │ a │ ·plecat │ .` |
| Făcându-se seară. | 6 | ✓ | `Făcând │ u │ -se │ ·sear │ ă │ .` |
| Dându-și seama de greșeală. | 8 | ✓ | `D │ ându │ -şi │ ·seama │ ·de │ ·greşeal │ ă │ .` |
| Fără a-l întreba. | 7 | ✓ | `Făr │ ă │ · │ a │ -l │ ·întreba │ .` |
| Înainte de a-și da seama. | 8 | ✓ | `Înainte │ ·de │ · │ a │ -şi │ ·da │ ·seama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 7 | ✓ | `Du │ s │ u │ - │ s │ -a │ .` |
| Văzutu-l-am. | 6 | ✓ | `Vă │ zut │ u │ -l │ -am │ .` |
| Fost-a odată ca niciodată. | 8 | ✓ | `Fost │ -a │ ·odat │ ă │ ·ca │ ·niciodat │ ă │ .` |
| Inima-mi bate. | 5 | ✓ | `Inim │ a │ -mi │ ·bate │ .` |
| Mama-ți spune. | 4 | ✓ | `Mama │ -ţi │ ·spune │ .` |
| Casa-i mare. | 5 | ✓ | `Casa │ - │ i │ ·mare │ .` |
| Uite-l! | 4 | ✓ | `Uit │ e │ -l │ !` |
| Iată-l! | 4 | ✓ | `I │ ată │ -l │ !` |
| Iat-o! | 4 | ✓ | `I │ at │ -o │ !` |
| Adu-ți aminte. | 6 | ✓ | `A │ d │ u │ -ţi │ ·aminte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 5 | ✓ | `C │ -am │ ·zis │ ·eu │ .` |
| C-o să plouă. | 6 | ✓ | `C │ -o │ ·să │ ·plou │ ă │ .` |
| Că-i frig. | 6 | ✓ | `C │ ă │ - │ i │ ·frig │ .` |
| De-aia am venit. | 6 | ✓ | `De │ -ai │ a │ ·am │ ·venit │ .` |
| D-aia. | 4 | ✓ | `D │ -ai │ a │ .` |
| De-acum înainte. | 4 | ✓ | `De │ -acum │ ·înainte │ .` |
| Pe-acolo. | 4 | ✓ | `Pe │ - │ acolo │ .` |
| P-aici. | 4 | ✓ | `P │ -a │ ici │ .` |
| Ca-n povești. | 5 | ✓ | `Ca │ - │ n │ ·poveşti │ .` |
| Pân-acum. | 3 | ✓ | `Pân │ -acum │ .` |
| Mi-e foame. | 5 | ✓ | `Mi │ - │ e │ ·foame │ .` |
| Ți-e dor de casă? | 7 | ✓ | `Ţi │ - │ e │ ·dor │ ·de │ ·casă │ ?` |
| Care-i problema? | 5 | ✓ | `Care │ - │ i │ ·problema │ ?` |
| Ce-i asta? | 5 | ✓ | `Ce │ - │ i │ ·asta │ ?` |
| Cine-a fost? | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| Unde-ai fost? | 4 | ✓ | `Unde │ -ai │ ·fost │ ?` |
| Cum ți-a mers? | 6 | ✓ | `Cum │ · │ ţi │ -a │ ·mers │ ?` |
| Când l-ai văzut? | 6 | ✓ | `Când │ · │ l │ -ai │ ·văzut │ ?` |
| Mi-s dragi. | 5 | ✓ | `Mi │ - │ s │ ·dragi │ .` |
| Nu-i așa? | 5 | ✓ | `Nu │ - │ i │ ·aşa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 9 | ✓ | `S │ - │ A │ ·D │ US │ ·A │ CAS │ Ă │ .` |
| ÎNTR-O ZI. | 6 | ✓ | `ÎN │ TR │ -O │ · │ ZI │ .` |
| s-a dus. | 4 | ✓ | `s │ -a │ ·dus │ .` |
| Sa-mi spui. | 5 | ✓ | `S │ a │ -mi │ ·spui │ .` |
| Si-a luat haina. | 6 | ✓ | `Si │ -a │ ·luat │ ·hain │ a │ .` |
| Intr-o zi. | 4 | ✓ | `Intr │ -o │ ·zi │ .` |
| Da-mi-l! | 4 | ✓ | `Da │ -mi │ -l │ !` |
| Dandu-i-le. | 7 | ✓ | `Da │ ndu │ - │ i │ - │ le │ .` |
| Sa-si ia haina. | 9 | ✓ | `S │ a │ -si │ · │ i │ a │ ·hain │ a │ .` |
| S–a dus. | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| S‑a dus. | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| S - a dus. | 7 | ✓ | `S │ · │ - │ · │ a │ ·dus │ .` |
| Sa dus acasă. | 6 | ✓ | `S │ a │ ·dus │ ·acas │ ă │ .` |
| S'a dus. | 5 | ✓ | `S │ ' │ a │ ·dus │ .` |
| Într'o zi. | 5 | ✓ | `Într │ ' │ o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 11 | ✓ | `I │ a │ ·carte │ a │ . │ ·I │ -a │ ·dat │ ·carte │ a │ .` |
| Casa sa. S-a dus acasă. | 9 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·acas │ ă │ .` |
| Merg la mare. L-a văzut. | 8 | ✓ | `Merg │ ·la │ ·mare │ . │ ·L │ -a │ ·văzut │ .` |
| Mama. M-am dus. | 6 | ✓ | `Mama │ . │ ·M │ -am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 8 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sunat │ .` |
| Vă rog. V-a sunat cineva. | 8 | ✓ | `Vă │ ·rog │ . │ ·V │ -a │ ·sunat │ ·cineva │ .` |
| Sau poate. S-au dus. | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 7 | ✓ | `Cea │ i │ . │ ·Ce │ -ai │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 7 | ✓ | `Mai │ ·vino │ . │ ·M │ -ai │ ·uitat │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 2 | ✓ | `nord │ -est` |
| Cluj-Napoca | 4 | ✓ | `Cluj │ - │ Napoc │ a` |
| a II-a oară | 5 | ✓ | `a │ ·II │ -a │ · │ oară` |
| prim-ministru | 2 | ✓ | `prim │ -ministru` |
| după-amiază | 4 | ✓ | `d │ upă │ -amiaz │ ă` |
| bună-dimineața | 6 | ✓ | `bun │ ă │ - │ d │ imineaţ │ a` |
| floarea-soarelui | 4 | ✓ | `flo │ area │ -soare │ lui` |
| e-mail | 2 | ✓ | `e │ -mail` |
| ex-ministru | 2 | ✓ | `ex │ -ministru` |
| Coca-Cola | 3 | ✓ | `Co │ ca │ -Cola` |
| rămas-bun | 5 | ✓ | `răm │ a │ s │ - │ bun` |
| câine-lup | 6 | ✓ | `c │ â │ in │ e │ -l │ up` |
| sud-vest | 4 | ✓ | `s │ u │ d │ -vest` |
| anti-COVID | 3 | ✓ | `anti │ -C │ OVID` |
| la-la-la | 5 | ✓ | `la │ -l │ a │ -l │ a` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 15 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimeni │ ·că │ · │ s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraş │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 19 | ✓ | `Dac │ ă │ · │ l │ -aş │ ·fi │ ·ştiut │ , │ · │ i │ -aş │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·duc │ ă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 19 | ✓ | `Mi │ -a │ ·zis │ ·c │ -o │ ·să │ ·mi │ -l │ ·aducă │ ·mâin │ e │ , │ ·dar │ · │ n │ -a │ ·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 20 | ✓ | `D │ ându │ -şi │ ·seama │ ·că │ · │ n │ - │ are │ ·timp │ , │ · │ s │ -a │ ·grăbit │ ·să │ - │ i │ ·scrie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 12 | ✓ | `Spune │ -mi │ ·ce │ -ai │ ·făcut │ ·şi │ ·nu │ -ţi │ ·mai │ ·face │ ·griji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 12 | ✓ | `De │ -a │ ·lungul │ ·ani │ lor │ , │ ·şi │ -au │ ·construit │ ·singuri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 15 | ✓ | `Te │ -am │ ·căutat │ ·peste │ ·tot │ , │ ·dar │ · │ n │ -am │ ·reuşit │ ·să │ ·te │ ·găsesc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 18 | ✓ | `I │ a │ -l │ ·de │ ·mână │ ·şi │ ·du │ -l │ ·acas │ ă │ , │ ·că │ · │ s │ -a │ ·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·mi │ -ar │ ·plăcea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ţară │ ·străină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 21 | ✓ | `Ţi │ -am │ ·spus │ ·de │ · │ o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·lăsa │ ·să │ -şi │ ·fac │ ă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 4 | ✓ | `Ştiinţ │ a │ ·şi │ ·ţara` |
| Ştiinţa şi ţara | 4 | ✓ | `Ştiinţ │ a │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `Stiint │ a │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 5 | ✓ | `ŞTIINŢ │ A │ ·ŞI │ ·Ţ │ ARA` |
| fată față | 4 | ✓ | `fat │ ă │ ·faţ │ ă` |
| pește peste | 3 | ✓ | `p │ eşte │ ·peste` |
| mână mana | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| rău rau | 3 | ✓ | `ră │ u │ ·rau` |
| Țepeș | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| Ţepeş | 4 | ✓ | `Ţ │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 3 | ✓ | `Mihai │ ·Eminesc │ u` |
| Cluj-Napoca | 4 | ✓ | `Cluj │ - │ Napoc │ a` |
| Bistrița-Năsăud | 6 | ✓ | `B │ i │ str │ iţa │ -N │ ăsăud` |
| Târgu Mureș | 2 | ✓ | `Târgu │ ·Mureş` |
| Dunărea | 1 | ✓ | `Dunărea` |
| Munții Făgăraș | 3 | ✓ | `Munţi │ i │ ·Făgăraş` |
| Iași | 3 | ✓ | `I │ a │ şi` |
| Timișoara | 2 | ✓ | `Timişoar │ a` |
| Constanța | 2 | ✓ | `Constanţ │ a` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| 1 decembrie 1918 | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| ora 07:42 | 8 | ✓ | `or │ a │ · │ 0 │ 7 │ : │ 4 │ 2` |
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
| OUG nr. 155/2024 | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 10 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·Românie │ i │ , │ ·Parte │ a │ ·I` |
| în termen de 30 de zile lucrătoare | 10 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrăto │ are` |
| Codul de procedură civilă | 6 | ✓ | `Codul │ ·de │ ·procedur │ ă │ ·civil │ ă` |
| hotărârea definitivă și irevocabilă | 9 | ✓ | `hot │ ă │ r │ â │ rea │ ·definitivă │ ·şi │ ·irevocabil │ ă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 8 | ✓ | `fine │ - │ t │ un │ ing │ -ul │ ·model │ ului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ i │ i` |
| click pe butonul de login | 6 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·log │ in` |
| upload-ul fișierului | 5 | ✓ | `up │ load │ -ul │ ·fişier │ ului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 5 | ✓ | `release │ -ul │ ·de │ ·viner │ i` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 2 | ✓ | `de │ ·asemenea` |
| în ceea ce privește | 4 | ✓ | `în │ ·ceea │ ·ce │ ·priveşte` |
| în conformitate cu | 3 | ✓ | `în │ ·conformitate │ ·cu` |
| pe de altă parte | 4 | ✓ | `pe │ ·de │ ·altă │ ·parte` |
| în același timp | 4 | ✓ | `în │ ·acelaş │ i │ ·timp` |
| din ce în ce mai mult | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| cu toate acestea | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| în primul rând | 3 | ✓ | `în │ ·primul │ ·rând` |
| la nivel național | 3 | ✓ | `la │ ·nivel │ ·naţional` |
| în cazul în care | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| Monitorul Oficial al României | 6 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·Românie │ i` |
| Uniunea Europeană | 3 | ✓ | `Uniune │ a │ ·Europeană` |
| Banca Națională a României | 7 | ✓ | `Banca │ ·Naţional │ ă │ · │ a │ ·Românie │ i` |
| Curtea Constituțională | 3 | ✓ | `Curtea │ ·Constituţional │ ă` |
| în termen de 30 de zile | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| potrivit legii | 3 | ✓ | `potrivit │ · │ legii` |
| s-a dus într-o zi la București | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·Bucureşti` |
| De asemenea, s-a stabilit că nu e cazul. | 13 | ✓ | `De │ ·asemenea │ , │ · │ s │ -a │ ·stabilit │ ·că │ ·nu │ · │ e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 13 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·priveşte │ , │ · │ n │ -am │ ·nimic │ ·de │ ·adăugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 13 | ✓ | `Cu │ ·toate │ ·acestea │ , │ · │ l │ -am │ ·sunat │ · │ a │ ·doua │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 14 | ✓ | `Banca │ ·Naţional │ ă │ · │ a │ ·Românie │ i │ · │ a │ ·menţinut │ ·rata │ ·dobânzi │ i │ .` |
| Copiii învață la școală despre istoria țării. | 10 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoal │ ă │ ·despre │ · │ istoria │ ·ţării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 15 | ✓ | `Mâin │ e │ ·dimineaţă │ ·plec │ ă │ m │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 16 | ✓ | `Nu │ ·ştiu │ ·dacă │ · │ o │ ·să │ ·reuşi │ m │ ·să │ ·termină │ m │ ·proiectul │ ·până │ ·viner │ i │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 18 | ✓ | `Pe │ ·maluri │ le │ ·Dunăr │ i │ i │ , │ ·dimineţi │ le │ ·aduc │ ·mireasm │ a │ ·stuf │ ului │ · │ u │ d │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 2 | ✓ | `international │ ization` |
| doesn't | 6 | ✓ | `d │ o │ e │ s │ n │ 't` |
| Tokenization splits text into pieces. | 10 | ✓ | `To │ ken │ ization │ ·split │ s │ ·text │ ·into │ ·piece │ s │ .` |
| The quick brown fox jumps over the lazy dog. | 13 | ✓ | `The │ ·quick │ ·brown │ · │ fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 13 | ✓ | `Romania │ n │ ·use │ s │ ·five │ ·letter │ s │ ·with │ ·di │ a │ critic │ s │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 19 | ✓ | `de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ i │ d │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 22 | ✓ | `for │ ·( │ le │ t │ · │ i │ ·= │ · │ 0 │ ; │ · │ i │ ·< │ · │ n │ ; │ · │ i │ ++ │ ) │ · │ {` |
| SELECT * FROM users WHERE id = 42; | 18 | ✓ | `SEL │ ECT │ · │ * │ · │ FROM │ ·user │ s │ · │ WHERE │ · │ i │ d │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 19 | ✓ | `if │ · │ er │ r │ · │ ! │ = │ · │ n │ i │ l │ · │ { │ ·return │ · │ er │ r │ · │ }` |
| <div class="container"> | 9 | ✓ | `< │ div │ ·class │ =" │ con │ tain │ er │ " │ >` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 10 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 8 | ✓ | `→ │ In │ dent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 6 | ✓ | `Mulţum │ esc │ ! │ · │ ‹F0›‹9F›‹98› │ ‹8A›` |
| CO₂ și H₂O | 8 | ✓ | `CO │ ‹E2›‹82› │ ‹82› │ ·şi │ ·H │ ‹E2›‹82› │ ‹82› │ O` |
| x² + y² = z² | 13 | ✓ | `x │ ‹C2› │ ‹B2› │ ·+ │ · │ y │ ‹C2› │ ‹B2› │ ·= │ · │ z │ ‹C2› │ ‹B2›` |
| „citat” – «ghilimele» | 11 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ gh │ i │ l │ i │ mele │ »` |
