# superbpe-olmo2-200k

Family: SuperBPE-EN · vocabulary `200,005` · **2399** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 2 | ✓ | `pent │ ru` |
| România | 3 | ✓ | `Rom │ â │ nia` |
| București | 4 | ✓ | `Buc │ ure │ ș │ ti` |
| guvernul | 3 | ✓ | `gu │ vern │ ul` |
| oamenii | 3 | ✓ | `o │ amen │ ii` |
| frumoasă | 5 | ✓ | `f │ rum │ o │ as │ ă` |
| întotdeauna | 5 | ✓ | `î │ nt │ ot │ dea │ una` |
| calculator | 1 | ✓ | `calculator` |
| dezvoltare | 3 | ✓ | `dez │ volt │ are` |
| învățământ | 7 | ✓ | `î │ nv │ ă │ ț │ ă │ mâ │ nt` |
| sănătate | 5 | ✓ | `s │ ăn │ ă │ t │ ate` |
| mulțumesc | 4 | ✓ | `mul │ ț │ umes │ c` |
| țară | 3 | ✓ | `ț │ ar │ ă` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 4 | ✓ | `constitu │ ț │ ional │ itate` |
| neconstituționalitatea | 6 | ✓ | `ne │ constitu │ ț │ ional │ itate │ a` |
| responsabilitatea | 4 | ✓ | `respons │ ab │ ilitate │ a` |
| internaționalizare | 6 | ✓ | `intern │ a │ ț │ ional │ iz │ are` |
| antiinflaționist | 6 | ✓ | `anti │ infl │ a │ ț │ ion │ ist` |
| binecuvântare | 6 | ✓ | `bine │ c │ uv │ â │ nt │ are` |
| nemaipomenit | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| dezinformare | 4 | ✓ | `de │ zin │ form │ are` |
| autodeterminare | 5 | ✓ | `aut │ od │ eterm │ in │ are` |
| electroalimentare | 4 | ✓ | `electro │ al │ iment │ are` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·cas │ elor` |
| copil copilul copilului copiilor | 11 | ✓ | `cop │ il │ ·cop │ il │ ul │ ·cop │ il │ ului │ ·cop │ i │ ilor` |
| frumos frumoasă frumoși frumoaselor | 14 | ✓ | `f │ rum │ os │ ·fr │ umo │ as │ ă │ ·fr │ umo │ și │ ·fr │ umo │ asel │ or` |
| lucrez lucrăm lucraserăm lucrând | 15 | ✓ | `luc │ rez │ ·luc │ r │ ă │ m │ ·luc │ r │ aser │ ă │ m │ ·luc │ r │ â │ nd` |
| știu știm știuserăm știind | 15 | ✓ | `ș │ ti │ u │ · │ ș │ tim │ · │ ș │ t │ iuser │ ă │ m· │ ș │ ti │ ind` |
| hotărăsc hotărâm hotărâserăm hotărând | 21 | ✓ | `hot │ ă │ r │ ă │ sc │ ·hot │ ă │ r │ âm │ ·hot │ ă │ r │ â │ ser │ ă │ m │ ·hot │ ă │ r │ â │ nd` |
| țară țara țării țărilor | 15 | ✓ | `ț │ ar │ ă │ · │ ț │ ara │ · │ ț │ ă │ rii │ · │ ț │ ă │ ril │ or` |
| pădure pădurea pădurii pădurilor | 16 | ✓ | `p │ ă │ d │ ure │ ·p │ ă │ d │ urea │ ·p │ ă │ dur │ ii │ ·p │ ă │ dur │ ilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 7 | ✓ | `S │ -a │ ·dus │ ·ac │ as │ ă │ .` |
| L-am văzut ieri. | 10 | ✓ | `L │ - │ am │ ·v │ ă │ z │ ut │ ·i │ eri │ .` |
| Nu mi-a spus nimic. | 8 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·n │ imic │ .` |
| Într-o zi de vară. | 10 | ✓ | `Î │ nt │ r │ - │ o │ ·zi │ ·de │ ·var │ ă │ .` |
| N-am timp acum. | 8 | ✓ | `N │ - │ am │ ·tim │ p │ ·ac │ um │ .` |
| Să-și ia haina. | 8 | ✓ | `S │ ă │ - │ și │ ·ia │ ·ha │ ina │ .` |
| Spune-mi-o! | 7 | ✓ | `Sp │ une │ - │ mi │ - │ o │ !` |
| Dându-i-le, a plecat. | 11 | ✓ | `D │ â │ nd │ u │ - │ i- │ le │ ,·a │ ·ple │ cat │ .` |
| Ce-ai făcut? | 7 | ✓ | `Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| Dintr-un oraș mic. | 8 | ✓ | `D │ intr │ - │ un │ ·ora │ ș │ ·mic │ .` |
| M-aș duce mâine. | 8 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·mâ │ ine │ .` |
| I-am dat cartea. | 7 | ✓ | `I │ - │ am │ ·dat │ ·cart │ ea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 8 | ✓ | `M │ -a │ ·sun │ at │ ·ase │ ar │ ă │ .` |
| Te-a căutat cineva. | 9 | ✓ | `Te │ -a │ ·c │ ă │ ut │ at │ ·cine │ va │ .` |
| L-au prins pe hoț. | 9 | ✓ | `L │ - │ au │ ·pr │ ins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 11 | ✓ | `I │ - │ au │ ·sc │ ris │ ·o │ ·sc │ ris │ o │ are │ .` |
| Ne-a invitat la masă. | 8 | ✓ | `Ne │ -a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |
| V-a plăcut filmul? | 8 | ✓ | `V │ -a │ ·pl │ ă │ cut │ ·film │ ul │ ?` |
| Le-am spus adevărul. | 10 | ✓ | `Le │ - │ am │ ·sp │ us │ ·ad │ ev │ ă │ rul │ .` |
| Ți-am adus ceva. | 9 | ✓ | `‹C8› │ ‹9A› │ i- │ am │ ·ad │ us │ ·c │ eva │ .` |
| Mi-ai promis. | 6 | ✓ | `Mi │ - │ ai │ ·prom │ is │ .` |
| S-au întâlnit la gară. | 12 | ✓ | `S │ - │ au │ ·î │ nt │ â │ ln │ it │ ·la │ ·gar │ ă │ .` |
| Și-a cumpărat o mașină. | 14 | ✓ | `‹C8› │ ‹98› │ i │ -a │ ·c │ ump │ ă │ rat │ ·o │ ·ma │ ș │ in │ ă │ .` |
| Și-au luat rămas-bun. | 12 | ✓ | `‹C8› │ ‹98› │ i- │ au │ ·lu │ at │ ·r │ ă │ mas │ - │ bun │ .` |
| V-ați gândit bine? | 10 | ✓ | `V │ -a │ ți │ ·g │ â │ nd │ it │ ·b │ ine │ ?` |
| Ne-ați ajutat mult. | 8 | ✓ | `Ne │ -a │ ți │ ·aj │ ut │ at │ ·mult │ .` |
| L-ați văzut? | 8 | ✓ | `L │ -a │ ți │ ·v │ ă │ z │ ut │ ?` |
| M-ați înțeles? | 7 | ✓ | `M │ -a │ ți │ ·în │ ț │ eles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| Ți-o dau mâine. | 8 | ✓ | `‹C8› │ ‹9A› │ i- │ o │ ·dau │ ·mâ │ ine │ .` |
| I-l trimit azi. | 7 | ✓ | `I │ -l │ ·trim │ it │ ·a │ zi │ .` |
| Ni-l prezintă directorul. | 8 | ✓ | `Ni │ -l │ ·prez │ int │ ă │ ·director │ ul │ .` |
| Vi-l recomand. | 5 | ✓ | `Vi │ -l │ ·recom │ and │ .` |
| Li-l arăt eu. | 7 | ✓ | `Li │ -l │ ·ar │ ă │ t │ ·eu │ .` |
| Mi-i aduce fratele. | 9 | ✓ | `Mi │ - │ i │ ·ad │ uce │ ·fr │ ate │ le │ .` |
| Ți-le dau înapoi. | 9 | ✓ | `‹C8› │ ‹9A› │ i- │ le │ ·dau │ ·î │ nap │ oi │ .` |
| Mi l-a dat ieri. | 7 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·i │ eri │ .` |
| Ți l-am trimis. | 9 | ✓ | `‹C8› │ ‹9A› │ i │ ·l │ - │ am │ ·trim │ is │ .` |
| Nu ți le-am dat. | 8 | ✓ | `Nu │ · │ ți │ ·le │ - │ am │ ·dat │ .` |
| Și l-a asumat. | 8 | ✓ | `‹C8› │ ‹98› │ i │ ·l │ -a │ ·as │ umat │ .` |
| Să mi-l dai. | 6 | ✓ | `S │ ă │ ·mi │ -l │ ·dai │ .` |
| Nu mi-o mai cere. | 7 | ✓ | `Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 7 | ✓ | `N │ - │ am │ ·în │ ț │ eles │ .` |
| N-a venit nimeni. | 7 | ✓ | `N │ -a │ ·ven │ it │ ·n │ imen │ i.` |
| N-au plecat încă. | 9 | ✓ | `N │ - │ au │ ·ple │ cat │ ·î │ nc │ ă │ .` |
| N-ai dreptate. | 7 | ✓ | `N │ - │ ai │ ·dre │ pt │ ate │ .` |
| N-ați auzit? | 7 | ✓ | `N │ -a │ ți │ ·a │ uz │ it │ ?` |
| N-aș zice asta. | 7 | ✓ | `N │ -a │ ș │ ·z │ ice │ ·ast │ a.` |
| N-o cunosc. | 6 | ✓ | `N │ - │ o │ ·cun │ osc │ .` |
| N-are rost. | 6 | ✓ | `N │ - │ are │ ·ro │ st │ .` |
| Nu-i nimic. | 6 | ✓ | `Nu │ - │ i │ ·n │ imic │ .` |
| Nu-l mai văd. | 6 | ✓ | `Nu │ -l │ ·mai │ ·v │ ă │ d.` |
| Nu-mi place. | 4 | ✓ | `Nu │ - │ mi │ ·place.` |
| Nu-ți face griji. | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| Nu-s acasă. | 6 | ✓ | `Nu │ -s │ ·ac │ as │ ă │ .` |
| N-o să meargă. | 8 | ✓ | `N │ - │ o │ ·să │ ·me │ arg │ ă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 6 | ✓ | `M │ -a │ ș │ ·buc │ ura │ .` |
| L-aș întreba. | 8 | ✓ | `L │ -a │ ș │ ·î │ nt │ re │ ba │ .` |
| S-ar putea. | 6 | ✓ | `S │ - │ ar │ ·p │ ute │ a.` |
| I-ar plăcea. | 7 | ✓ | `I │ - │ ar │ ·pl │ ă │ cea │ .` |
| Ne-am duce dacă am putea. | 11 | ✓ | `Ne │ - │ am │ ·du │ ce │ ·dac │ ă │ ·am │ ·p │ ute │ a.` |
| V-ați supăra? | 7 | ✓ | `V │ -a │ ți │ ·sup │ ă │ ra │ ?` |
| Să-mi spui tot. | 8 | ✓ | `S │ ă │ - │ mi │ ·sp │ ui │ ·tot │ .` |
| Să-ți fie de bine. | 9 | ✓ | `S │ ă │ - │ ți │ ·fie │ ·de │ ·b │ ine │ .` |
| Să-i spunem. | 7 | ✓ | `S │ ă │ - │ i │ ·spun │ em │ .` |
| Să-l chemăm. | 7 | ✓ | `S │ ă │ -l │ ·chem │ ă │ m │ .` |
| Să-și facă temele. | 9 | ✓ | `S │ ă │ - │ și │ ·fac │ ă │ ·tem │ ele │ .` |
| O să-l sun. | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| Am să-ți scriu. | 8 | ✓ | `Am │ ·să │ - │ ți │ ·sc │ ri │ u │ .` |
| Hai s-o facem! | 7 | ✓ | `Hai │ ·s │ - │ o │ ·face │ m │ !` |
| Ar fi bine s-o știi. | 12 | ✓ | `Ar │ ·fi │ ·b │ ine │ ·s │ - │ o │ · │ ș │ t │ ii │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 7 | ✓ | `Î │ nt │ r │ - │ un │ ·an │ .` |
| Dintr-o dată. | 7 | ✓ | `D │ intr │ - │ o │ ·dat │ ă │ .` |
| Printr-un miracol. | 7 | ✓ | `Print │ r │ - │ un │ ·mirac │ ol │ .` |
| Printr-o fereastră. | 10 | ✓ | `Print │ r │ - │ o │ ·fe │ re │ ast │ r │ ă │ .` |
| Dintr-un motiv. | 6 | ✓ | `D │ intr │ - │ un │ ·motiv │ .` |
| De-a lungul râului. | 8 | ✓ | `De │ -a │ ·lung │ ul │ ·r │ â │ ului │ .` |
| Pe-a doua zi. | 6 | ✓ | `Pe │ -a │ ·dou │ a │ ·zi │ .` |
| De-a dreptul. | 6 | ✓ | `De │ -a │ ·dre │ pt │ ul │ .` |
| De-un an. | 5 | ✓ | `De │ - │ un │ ·an │ .` |
| Pe-un drum lung. | 6 | ✓ | `Pe │ - │ un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 7 | ✓ | `C │ âte │ - │ o │ ·dat │ ă │ .` |
| Într-însul. | 8 | ✓ | `Î │ nt │ r │ - │ î │ ns │ ul │ .` |
| La-nceput a fost cuvântul. | 12 | ✓ | `La │ - │ nce │ put │ ·a │ ·fost │ ·c │ uv │ â │ nt │ ul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 9 | ✓ | `Sp │ une │ - │ mi │ ·ad │ ev │ ă │ rul │ !` |
| Dă-mi-l! | 6 | ✓ | `D │ ă │ - │ mi │ -l │ !` |
| Adu-mi-o aici. | 9 | ✓ | `A │ du │ - │ mi │ - │ o │ ·a │ ici │ .` |
| Du-te acasă! | 7 | ✓ | `Du │ - │ te │ ·ac │ as │ ă │ !` |
| Uită-te la mine. | 8 | ✓ | `U │ it │ ă │ - │ te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 5 | ✓ | `Ia │ -l │ ·cu │ ·tine │ .` |
| Lasă-mă în pace. | 7 | ✓ | `Las │ ă │ -m │ ă │ ·în │ ·pace │ .` |
| Fă-o acum. | 7 | ✓ | `F │ ă │ - │ o │ ·ac │ um │ .` |
| Spuneți-mi! | 6 | ✓ | `Sp │ une │ ți │ - │ mi │ !` |
| Dați-mi-le! | 7 | ✓ | `Da │ ți │ - │ mi │ - │ le │ !` |
| Zi-i ce vrei. | 7 | ✓ | `Zi │ - │ i │ ·ce │ ·v │ rei │ .` |
| Las-o baltă. | 6 | ✓ | `Las │ - │ o │ ·balt │ ă │ .` |
| Ajută-ne! | 6 | ✓ | `Aj │ ut │ ă │ - │ ne │ !` |
| Întoarce-te! | 7 | ✓ | `Î │ nto │ ar │ ce │ - │ te │ !` |
| Gândește-te bine. | 10 | ✓ | `G │ â │ nde │ ș │ te │ - │ te │ ·b │ ine │ .` |
| Spunându-mi asta, a plecat. | 13 | ✓ | `Sp │ un │ â │ nd │ u │ - │ mi │ ·ast │ a │ ,·a │ ·ple │ cat │ .` |
| Făcându-se seară. | 11 | ✓ | `F │ ă │ c │ â │ nd │ u │ - │ se │ ·sear │ ă │ .` |
| Dându-și seama de greșeală. | 14 | ✓ | `D │ â │ nd │ u │ - │ și │ ·se │ ama │ ·de │ ·gre │ ș │ eal │ ă │ .` |
| Fără a-l întreba. | 11 | ✓ | `F │ ă │ r │ ă │ ·a │ -l │ ·î │ nt │ re │ ba │ .` |
| Înainte de a-și da seama. | 12 | ✓ | `Î │ n │ ain │ te │ ·de │ ·a │ - │ și │ ·da │ ·se │ ama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 5 | ✓ | `D │ usu │ -s │ - │ a.` |
| Văzutu-l-am. | 8 | ✓ | `V │ ă │ z │ utu │ -l │ - │ am │ .` |
| Fost-a odată ca niciodată. | 12 | ✓ | `F │ ost │ -a │ ·od │ at │ ă │ ·ca │ ·nic │ iod │ at │ ă │ .` |
| Inima-mi bate. | 7 | ✓ | `In │ ima │ - │ mi │ ·b │ ate │ .` |
| Mama-ți spune. | 6 | ✓ | `Mama │ - │ ți │ ·sp │ une │ .` |
| Casa-i mare. | 5 | ✓ | `Casa │ - │ i │ ·mare │ .` |
| Uite-l! | 4 | ✓ | `U │ ite │ -l │ !` |
| Iată-l! | 5 | ✓ | `I │ at │ ă │ -l │ !` |
| Iat-o! | 5 | ✓ | `I │ at │ - │ o │ !` |
| Adu-ți aminte. | 7 | ✓ | `A │ du │ - │ ți │ ·am │ inte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 7 | ✓ | `C │ - │ am │ ·z │ is │ ·eu │ .` |
| C-o să plouă. | 8 | ✓ | `C │ - │ o │ ·să │ ·pl │ ou │ ă │ .` |
| Că-i frig. | 6 | ✓ | `C │ ă │ - │ i │ ·frig │ .` |
| De-aia am venit. | 7 | ✓ | `De │ - │ aia │ ·am │ ·ven │ it │ .` |
| D-aia. | 3 | ✓ | `D- │ aia │ .` |
| De-acum înainte. | 7 | ✓ | `De │ - │ acum │ ·în │ ain │ te │ .` |
| Pe-acolo. | 5 | ✓ | `Pe │ - │ ac │ olo │ .` |
| P-aici. | 4 | ✓ | `P │ -a │ ici │ .` |
| Ca-n povești. | 7 | ✓ | `Ca │ -n │ ·p │ ove │ ș │ ti │ .` |
| Pân-acum. | 5 | ✓ | `P │ ân │ - │ acum │ .` |
| Mi-e foame. | 5 | ✓ | `Mi │ -e │ ·fo │ ame │ .` |
| Ți-e dor de casă? | 9 | ✓ | `‹C8› │ ‹9A› │ i- │ e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| Care-i problema? | 5 | ✓ | `Care │ - │ i │ ·problema │ ?` |
| Ce-i asta? | 6 | ✓ | `Ce │ - │ i │ ·ast │ a │ ?` |
| Cine-a fost? | 4 | ✓ | `Cine │ -a │ ·fost │ ?` |
| Unde-ai fost? | 5 | ✓ | `Und │ e- │ ai │ ·fost │ ?` |
| Cum ți-a mers? | 7 | ✓ | `Cum │ · │ ți │ -a │ ·m │ ers │ ?` |
| Când l-ai văzut? | 11 | ✓ | `C │ â │ nd │ ·l │ - │ ai │ ·v │ ă │ z │ ut │ ?` |
| Mi-s dragi. | 4 | ✓ | `Mi │ -s │ ·drag │ i.` |
| Nu-i așa? | 7 | ✓ | `Nu │ - │ i │ ·a │ ș │ a │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 9 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ ‹C4› │ ‹82› │ .` |
| ÎNTR-O ZI. | 6 | ✓ | `Î │ N │ TR │ -O │ ·Z │ I.` |
| s-a dus. | 4 | ✓ | `s │ -a │ ·dus │ .` |
| Sa-mi spui. | 6 | ✓ | `Sa │ - │ mi │ ·sp │ ui │ .` |
| Si-a luat haina. | 7 | ✓ | `Si │ -a │ ·lu │ at │ ·ha │ ina │ .` |
| Intr-o zi. | 6 | ✓ | `Int │ r │ - │ o │ ·zi │ .` |
| Da-mi-l! | 5 | ✓ | `Da │ - │ mi │ -l │ !` |
| Dandu-i-le. | 6 | ✓ | `D │ andu │ - │ i- │ le │ .` |
| Sa-si ia haina. | 7 | ✓ | `Sa │ - │ si │ ·ia │ ·ha │ ina │ .` |
| S–a dus. | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| S‑a dus. | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| S - a dus. | 4 | ✓ | `S │ ·-·a │ ·dus │ .` |
| Sa dus acasă. | 6 | ✓ | `Sa │ ·dus │ ·ac │ as │ ă │ .` |
| S'a dus. | 5 | ✓ | `S │ ' │ a │ ·dus │ .` |
| Într'o zi. | 7 | ✓ | `Î │ nt │ r │ ' │ o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 9 | ✓ | `Ia │ ·cart │ ea │ .·I │ -a │ ·dat │ ·cart │ ea │ .` |
| Casa sa. S-a dus acasă. | 9 | ✓ | `Casa │ ·sa │ .·S │ -a │ ·dus │ ·ac │ as │ ă │ .` |
| Merg la mare. L-a văzut. | 11 | ✓ | `M │ erg │ ·la │ ·mare │ .·L │ -a │ ·v │ ă │ z │ ut │ .` |
| Mama. M-am dus. | 6 | ✓ | `Mama │ .·M │ - │ am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 9 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sun │ at │ .` |
| Vă rog. V-a sunat cineva. | 10 | ✓ | `V │ ă │ ·rog │ .·V │ -a │ ·sun │ at │ ·cine │ va │ .` |
| Sau poate. S-au dus. | 8 | ✓ | `Sau │ ·po │ ate │ .·S │ - │ au │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 10 | ✓ | `Ce │ ai │ . │ ·Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| Mai vino. M-ai uitat? | 8 | ✓ | `Mai │ ·vino │ .·M │ - │ ai │ ·u │ itat │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 3 | ✓ | `nord │ - │ est` |
| Cluj-Napoca | 5 | ✓ | `Cl │ uj │ - │ Nap │ oca` |
| a II-a oară | 5 | ✓ | `a │ ·II │ -a │ ·oar │ ă` |
| prim-ministru | 4 | ✓ | `prim │ - │ minist │ ru` |
| după-amiază | 6 | ✓ | `dup │ ă │ - │ am │ iaz │ ă` |
| bună-dimineața | 7 | ✓ | `bun │ ă │ - │ dim │ inea │ ț │ a` |
| floarea-soarelui | 5 | ✓ | `flo │ area │ -so │ arel │ ui` |
| e-mail | 2 | ✓ | `e- │ mail` |
| ex-ministru | 4 | ✓ | `ex │ - │ minist │ ru` |
| Coca-Cola | 3 | ✓ | `Coca │ - │ Cola` |
| rămas-bun | 5 | ✓ | `r │ ă │ mas │ - │ bun` |
| câine-lup | 5 | ✓ | `c │ â │ ine │ - │ lup` |
| sud-vest | 3 | ✓ | `sud │ - │ vest` |
| anti-COVID | 2 | ✓ | `anti- │ COVID` |
| la-la-la | 5 | ✓ | `la │ - │ la │ - │ la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 23 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·n │ imen │ i │ ·c │ ă │ ·s │ -a │ ·mut │ at │ ·î │ nt │ r │ - │ un │ ·alt │ ·ora │ ș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 23 | ✓ | `D │ ac │ ă │ ·l │ -a │ ș │ ·fi │ · │ ș │ ti │ ut │ ,·i │ -a │ ș │ ·fi │ ·sp │ us │ ·să │ ·nu │ ·se │ ·duc │ ă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 23 | ✓ | `Mi │ -a │ ·z │ is │ ·c │ - │ o │ ·să │ ·mi │ -l │ ·ad │ uc │ ă │ ·mâ │ ine │ , │ ·dar │ ·n │ -a │ ·mai │ ·ven │ it │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 26 | ✓ | `D │ â │ nd │ u │ - │ și │ ·se │ ama │ ·c │ ă │ ·n │ - │ are │ ·tim │ p │ ,·s │ -a │ ·gr │ ă │ bit │ ·să │ - │ i │ ·sc │ rie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 19 | ✓ | `Sp │ une │ - │ mi │ ·ce │ - │ ai │ ·f │ ă │ cut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 16 | ✓ | `De │ -a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ - │ au │ ·const │ ruit │ ·sing │ uri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 25 | ✓ | `Te │ - │ am │ ·c │ ă │ ut │ at │ ·pest │ e │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·re │ u │ ș │ it │ ·să │ ·te │ ·g │ ă │ ses │ c.` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 24 | ✓ | `Ia │ -l │ ·de │ ·m │ ân │ ă │ ·și │ ·du │ -l │ ·ac │ as │ ă │ ,·c │ ă │ ·s │ -a │ ·f │ ă │ cut │ ·t │ âr │ zi │ u │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 31 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·mi │ - │ ar │ ·pl │ ă │ cea │ ·să │ ·m │ ă │ ·mut │ ·î │ nt │ r │ - │ o │ · │ ț │ ar │ ă │ ·str │ ă │ in │ ă │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 26 | ✓ | `‹C8› │ ‹9A› │ i- │ am │ ·sp │ us │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·l │ ă │ sa │ ·să │ - │ și │ ·fac │ ă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 10 | ✓ | `‹C8› │ ‹98› │ ti │ in │ ț │ a │ ·și │ · │ ț │ ara` |
| Ştiinţa şi ţara | 11 | ✓ | `‹C5› │ ‹9E› │ ti │ in │ ţ │ a │ ·ş │ i │ ·‹C5› │ ‹A3› │ ara` |
| Stiinta si tara | 5 | ✓ | `St │ i │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 14 | ✓ | `‹C8› │ ‹98› │ TI │ IN │ ‹C8› │ ‹9A› │ A· │ ‹C8› │ ‹98› │ I │ · │ ‹C8› │ ‹9A› │ ARA` |
| fată față | 5 | ✓ | `fat │ ă │ ·fa │ ț │ ă` |
| pește peste | 5 | ✓ | `pe │ ș │ te │ ·pest │ e` |
| mână mana | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| rău rau | 5 | ✓ | `r │ ă │ u │ ·ra │ u` |
| Țepeș | 5 | ✓ | `‹C8› │ ‹9A› │ e │ pe │ ș` |
| Ţepeş | 5 | ✓ | `‹C5› │ ‹A2› │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 6 | ✓ | `‹C8› │ ‹98› │ te │ fan │ ·cel │ ·Mare` |
| Mihai Eminescu | 5 | ✓ | `Mih │ ai │ ·Em │ ines │ cu` |
| Cluj-Napoca | 5 | ✓ | `Cl │ uj │ - │ Nap │ oca` |
| Bistrița-Năsăud | 10 | ✓ | `B │ ist │ ri │ ț │ a- │ N │ ă │ s │ ă │ ud` |
| Târgu Mureș | 6 | ✓ | `T │ âr │ gu │ ·M │ ure │ ș` |
| Dunărea | 3 | ✓ | `Dun │ ă │ rea` |
| Munții Făgăraș | 9 | ✓ | `Mun │ ț │ ii │ ·F │ ă │ g │ ă │ ra │ ș` |
| Iași | 2 | ✓ | `Ia │ și` |
| Timișoara | 5 | ✓ | `Tim │ i │ ș │ o │ ara` |
| Constanța | 4 | ✓ | `Con │ stan │ ț │ a` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 6 | ✓ | `12 │ . │ 345 │ , │ 67 │ ·lei` |
| 1 decembrie 1918 | 7 | ✓ | `1 │ ·dece │ mb │ rie │ · │ 1 │ 918` |
| ora 07:42 | 5 | ✓ | `ora │ · │ 07 │ : │ 42` |
| 3,5% | 4 | ✓ | `3 │ , │ 5 │ %` |
| 2026-12-30 | 6 | ✓ | `2 │ 026 │ - │ 12 │ - │ 30` |
| 1.000.000 | 5 | ✓ | `1 │ . │ 000 │ . │ 000` |
| a XX-a | 3 | ✓ | `a │ ·XX │ -a` |
| Anul 2026 | 5 | ✓ | `An │ ul │ · │ 2 │ 026` |
| tel. 0721 000 000 | 8 | ✓ | `tel │ .· │ 0 │ 721 │ · │ 000 │ · │ 000` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 11 | ✓ | `Art │ .· │ 5 │ ·al │ in │ .·( │ 2 │ ) │ ·lit │ . │ ·b)` |
| OUG nr. 155/2024 | 7 | ✓ | `OUG │ ·nr │ .· │ 155 │ / │ 2 │ 024` |
| Monitorul Oficial al României, Partea I | 12 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i, │ ·Part │ ea │ ·I` |
| în termen de 30 de zile lucrătoare | 13 | ✓ | `în │ ·term │ en │ ·de· │ 30 │ ·de │ ·z │ ile │ ·luc │ r │ ă │ to │ are` |
| Codul de procedură civilă | 8 | ✓ | `Cod │ ul │ ·de │ ·proced │ ur │ ă │ ·civil │ ă` |
| hotărârea definitivă și irevocabilă | 13 | ✓ | `hot │ ă │ r │ â │ rea │ ·definit │ iv │ ă │ ·și │ ·ire │ voc │ abil │ ă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 8 | ✓ | `Am │ ·f │ ă │ cut │ ·deploy │ ·pe │ ·staging │ .` |
| fine-tuning-ul modelului | 7 | ✓ | `fine │ - │ tuning │ - │ ul │ ·model │ ului` |
| un meeting cu stakeholderii | 5 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ ii` |
| click pe butonul de login | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| upload-ul fișierului | 7 | ✓ | `upload │ - │ ul │ ·fi │ ș │ ier │ ului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 7 | ✓ | `release │ - │ ul │ ·de │ ·v │ iner │ i` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 5 | ✓ | `de │ ·a │ sem │ ene │ a` |
| în ceea ce privește | 7 | ✓ | `în │ ·c │ eea │ ·ce │ ·prive │ ș │ te` |
| în conformitate cu | 4 | ✓ | `în │ ·conform │ itate │ ·cu` |
| pe de altă parte | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |
| în același timp | 6 | ✓ | `în │ ·ace │ la │ și │ ·tim │ p` |
| din ce în ce mai mult | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| cu toate acestea | 6 | ✓ | `cu │ ·to │ ate │ ·ac │ est │ ea` |
| în primul rând | 6 | ✓ | `în │ ·prim │ ul │ ·r │ â │ nd` |
| la nivel național | 5 | ✓ | `la │ ·nivel │ ·na │ ț │ ional` |
| în cazul în care | 6 | ✓ | `în │ ·c │ az │ ul │ ·în │ ·care` |
| Monitorul Oficial al României | 9 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i` |
| Uniunea Europeană | 5 | ✓ | `Uni │ une │ a │ ·European │ ă` |
| Banca Națională a României | 11 | ✓ | `B │ anca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i` |
| Curtea Constituțională | 6 | ✓ | `Cur │ tea │ ·Constitu │ ț │ ional │ ă` |
| în termen de 30 de zile | 8 | ✓ | `în │ ·term │ en │ ·de· │ 30 │ ·de │ ·z │ ile` |
| potrivit legii | 5 | ✓ | `pot │ riv │ it │ ·leg │ ii` |
| s-a dus într-o zi la București | 14 | ✓ | `s │ -a │ ·dus │ ·î │ nt │ r │ - │ o │ ·zi │ ·la │ ·Buc │ ure │ ș │ ti` |
| De asemenea, s-a stabilit că nu e cazul. | 17 | ✓ | `De │ ·a │ sem │ ene │ a, │ ·s │ -a │ ·stab │ ilit │ ·c │ ă │ ·nu │ ·e │ ·c │ az │ ul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 21 | ✓ | `Î │ n │ ·c │ eea │ ·ce │ ·m │ ă │ ·prive │ ș │ te │ ,·n │ - │ am │ ·n │ imic │ ·de │ ·ad │ ă │ ug │ at │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 16 | ✓ | `Cu │ ·to │ ate │ ·ac │ est │ ea │ ,·l │ - │ am │ ·sun │ at │ ·a │ ·dou │ a │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 22 | ✓ | `B │ anca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i │ ·a │ ·men │ ț │ in │ ut │ ·rata │ ·dob │ ân │ z │ ii │ .` |
| Copiii învață la școală despre istoria țării. | 20 | ✓ | `Cop │ iii │ ·în │ va │ ț │ ă │ ·la │ · │ ș │ coal │ ă │ ·des │ pre │ ·ist │ oria │ · │ ț │ ă │ rii │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 23 | ✓ | `M │ â │ ine │ ·dim │ inea │ ț │ ă │ ·ple │ c │ ă │ m │ ·sp │ re │ ·m │ unt │ e │ ·cu │ ·tren │ ul │ ·de·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 18 | ✓ | `Le │ ge │ a │ ·intr │ ă │ ·în │ ·vig │ o │ are │ ·la │ ·tre │ i │ ·z │ ile │ ·de·la │ ·public │ are │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 26 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·o │ ·să │ ·re │ u │ ș │ im │ ·să │ ·termin │ ă │ m │ ·pro │ iect │ ul │ ·p │ ân │ ă │ ·v │ iner │ i.` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 21 | ✓ | `Pe │ ·mal │ ur │ ile │ ·Dun │ ă │ rii │ , │ ·dim │ ine │ ț │ ile │ ·ad │ uc │ ·mire │ asma │ ·stu │ ful │ ui │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 2 | ✓ | `international │ ization` |
| doesn't | 2 | ✓ | `doesn │ 't` |
| Tokenization splits text into pieces. | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 9 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 7 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacritics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 12 | ✓ | `def │ ·get_ │ user │ _name │ ( │ user │ _id │ : │ ·int │ )·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 11 | ✓ | `for │ ·( │ let │ ·i·=· │ 0 │ ;·i │ ·< │ ·n │ ;·i │ ++) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 9 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·=· │ 42 │ ;` |
| if err != nil { return err } | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 4 | ✓ | `< │ div·class=" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 12 | ✓ | `A │ nex │ a │ ·nr │ .· │ 2 │ ············ │ T │ abel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 12 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·dou │ ă │ ·r │ â │ nd │ uri` |
| Mulțumesc! 😊 | 6 | ✓ | `Mul │ ț │ umes │ c │ ! │ ·😊` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 10 | ✓ | `„ │ cit │ at │ ”·– │ ·« │ gh │ il │ ime │ le │ »` |
