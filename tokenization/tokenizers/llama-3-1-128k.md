# llama-3.1-128k

Family: Multilingual · vocabulary `128,256` · **2373** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 2 | ✓ | `pent │ ru` |
| România | 3 | ✓ | `Rom │ â │ nia` |
| București | 5 | ✓ | `B │ uc │ ure │ ș │ ti` |
| guvernul | 3 | ✓ | `gu │ vern │ ul` |
| oamenii | 3 | ✓ | `o │ amen │ ii` |
| frumoasă | 4 | ✓ | `fr │ umo │ as │ ă` |
| întotdeauna | 5 | ✓ | `î │ nt │ ot │ dea │ una` |
| calculator | 1 | ✓ | `calculator` |
| dezvoltare | 3 | ✓ | `dez │ volt │ are` |
| învățământ | 7 | ✓ | `î │ nv │ ă │ ț │ ăm │ â │ nt` |
| sănătate | 5 | ✓ | `s │ ăn │ ă │ t │ ate` |
| mulțumesc | 4 | ✓ | `mul │ ț │ um │ esc` |
| țară | 3 | ✓ | `ț │ ar │ ă` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 5 | ✓ | `const │ itu │ ț │ ional │ itate` |
| neconstituționalitatea | 7 | ✓ | `ne │ const │ itu │ ț │ ional │ itate │ a` |
| responsabilitatea | 4 | ✓ | `respons │ abilit │ ate │ a` |
| internaționalizare | 6 | ✓ | `int │ erna │ ț │ ional │ iz │ are` |
| antiinflaționist | 7 | ✓ | `anti │ in │ fl │ a │ ț │ ion │ ist` |
| binecuvântare | 6 | ✓ | `bine │ c │ uv │ â │ nt │ are` |
| nemaipomenit | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| dezinformare | 3 | ✓ | `dez │ inform │ are` |
| autodeterminare | 4 | ✓ | `aut │ od │ etermin │ are` |
| electroalimentare | 5 | ✓ | `elect │ ro │ al │ iment │ are` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·cas │ elor` |
| copil copilul copilului copiilor | 11 | ✓ | `cop │ il │ ·cop │ il │ ul │ ·cop │ il │ ului │ ·cop │ i │ ilor` |
| frumos frumoasă frumoși frumoaselor | 14 | ✓ | `fr │ um │ os │ ·fr │ umo │ as │ ă │ ·fr │ umo │ și │ ·fr │ umo │ as │ elor` |
| lucrez lucrăm lucraserăm lucrând | 10 | ✓ | `lu │ cre │ z │ ·lucr │ ăm │ ·lucr │ aser │ ăm │ ·lucr │ ând` |
| știu știm știuserăm știind | 15 | ✓ | `ș │ ti │ u │ · │ ș │ tim │ · │ ș │ ti │ user │ ăm │ · │ ș │ ti │ ind` |
| hotărăsc hotărâm hotărâserăm hotărând | 15 | ✓ | `hot │ ăr │ ă │ sc │ ·hot │ ăr │ âm │ ·hot │ ăr │ â │ ser │ ăm │ ·hot │ ăr │ ând` |
| țară țara țării țărilor | 16 | ✓ | `ț │ ar │ ă │ · │ ț │ ara │ · │ ț │ ă │ ri │ i │ · │ ț │ ă │ ril │ or` |
| pădure pădurea pădurii pădurilor | 17 | ✓ | `p │ ă │ d │ ure │ ·p │ ă │ d │ ure │ a │ ·p │ ă │ dur │ ii │ ·p │ ă │ dur │ ilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 7 | ✓ | `S │ -a │ ·dus │ ·ac │ as │ ă │ .` |
| L-am văzut ieri. | 9 | ✓ | `L │ -am │ ·v │ ă │ z │ ut │ ·i │ eri │ .` |
| Nu mi-a spus nimic. | 8 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·nim │ ic │ .` |
| Într-o zi de vară. | 9 | ✓ | `Î │ n │ tr │ -o │ ·zi │ ·de │ ·var │ ă │ .` |
| N-am timp acum. | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 8 | ✓ | `S │ ă │ - │ și │ ·ia │ ·h │ aina │ .` |
| Spune-mi-o! | 6 | ✓ | `Sp │ une │ -m │ i │ -o │ !` |
| Dându-i-le, a plecat. | 10 | ✓ | `D │ ând │ u │ -i │ -le │ , │ ·a │ ·ple │ cat │ .` |
| Ce-ai făcut? | 7 | ✓ | `Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| Dintr-un oraș mic. | 7 | ✓ | `D │ intr │ -un │ ·ora │ ș │ ·mic │ .` |
| M-aș duce mâine. | 9 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·m │ â │ ine │ .` |
| I-am dat cartea. | 6 | ✓ | `I │ -am │ ·dat │ ·cart │ ea │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 9 | ✓ | `M │ -a │ ·sun │ at │ ·a │ se │ ar │ ă │ .` |
| Te-a căutat cineva. | 8 | ✓ | `Te │ -a │ ·că │ ut │ at │ ·cine │ va │ .` |
| L-au prins pe hoț. | 8 | ✓ | `L │ -au │ ·pr │ ins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 10 | ✓ | `I │ -au │ ·sc │ ris │ ·o │ ·sc │ ris │ o │ are │ .` |
| Ne-a invitat la masă. | 8 | ✓ | `Ne │ -a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |
| V-a plăcut filmul? | 8 | ✓ | `V │ -a │ ·pl │ ă │ cut │ ·film │ ul │ ?` |
| Le-am spus adevărul. | 9 | ✓ | `Le │ -am │ ·sp │ us │ ·a │ dev │ ăr │ ul │ .` |
| Ți-am adus ceva. | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·ad │ us │ ·ce │ va │ .` |
| Mi-ai promis. | 6 | ✓ | `Mi │ - │ ai │ ·prom │ is │ .` |
| S-au întâlnit la gară. | 10 | ✓ | `S │ -au │ ·înt │ â │ ln │ it │ ·la │ ·gar │ ă │ .` |
| Și-a cumpărat o mașină. | 14 | ✓ | `‹C8› │ ‹98› │ i │ -a │ ·c │ ump │ ă │ rat │ ·o │ ·ma │ ș │ in │ ă │ .` |
| Și-au luat rămas-bun. | 12 | ✓ | `‹C8› │ ‹98› │ i │ -au │ ·lu │ at │ ·r │ ă │ mas │ -b │ un │ .` |
| V-ați gândit bine? | 9 | ✓ | `V │ -a │ ți │ ·g │ ând │ it │ ·b │ ine │ ?` |
| Ne-ați ajutat mult. | 8 | ✓ | `Ne │ -a │ ți │ ·aj │ ut │ at │ ·mult │ .` |
| L-ați văzut? | 8 | ✓ | `L │ -a │ ți │ ·v │ ă │ z │ ut │ ?` |
| M-ați înțeles? | 8 | ✓ | `M │ -a │ ți │ ·în │ ț │ e │ les │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| Ți-o dau mâine. | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -o │ ·dau │ ·m │ â │ ine │ .` |
| I-l trimit azi. | 6 | ✓ | `I │ -l │ ·tr │ imit │ ·azi │ .` |
| Ni-l prezintă directorul. | 8 | ✓ | `Ni │ -l │ ·prez │ int │ ă │ ·director │ ul │ .` |
| Vi-l recomand. | 5 | ✓ | `Vi │ -l │ ·recom │ and │ .` |
| Li-l arăt eu. | 7 | ✓ | `Li │ -l │ ·ar │ ă │ t │ ·eu │ .` |
| Mi-i aduce fratele. | 8 | ✓ | `Mi │ -i │ ·ad │ uce │ ·fr │ ate │ le │ .` |
| Ți-le dau înapoi. | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -le │ ·dau │ ·î │ nap │ oi │ .` |
| Mi l-a dat ieri. | 7 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·i │ eri │ .` |
| Ți l-am trimis. | 8 | ✓ | `‹C8› │ ‹9A› │ i │ ·l │ -am │ ·trim │ is │ .` |
| Nu ți le-am dat. | 7 | ✓ | `Nu │ · │ ți │ ·le │ -am │ ·dat │ .` |
| Și l-a asumat. | 8 | ✓ | `‹C8› │ ‹98› │ i │ ·l │ -a │ ·as │ umat │ .` |
| Să mi-l dai. | 6 | ✓ | `S │ ă │ ·mi │ -l │ ·dai │ .` |
| Nu mi-o mai cere. | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 7 | ✓ | `N │ -am │ ·în │ ț │ e │ les │ .` |
| N-a venit nimeni. | 8 | ✓ | `N │ -a │ ·ven │ it │ ·n │ imen │ i │ .` |
| N-au plecat încă. | 8 | ✓ | `N │ -au │ ·ple │ cat │ ·î │ nc │ ă │ .` |
| N-ai dreptate. | 7 | ✓ | `N │ - │ ai │ ·dre │ pt │ ate │ .` |
| N-ați auzit? | 7 | ✓ | `N │ -a │ ți │ ·a │ uz │ it │ ?` |
| N-aș zice asta. | 8 | ✓ | `N │ -a │ ș │ ·z │ ice │ ·ast │ a │ .` |
| N-o cunosc. | 6 | ✓ | `N │ -o │ ·c │ un │ osc │ .` |
| N-are rost. | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| Nu-i nimic. | 5 | ✓ | `Nu │ -i │ ·nim │ ic │ .` |
| Nu-l mai văd. | 7 | ✓ | `Nu │ -l │ ·mai │ ·v │ ă │ d │ .` |
| Nu-mi place. | 5 | ✓ | `Nu │ -m │ i │ ·place │ .` |
| Nu-ți face griji. | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| Nu-s acasă. | 6 | ✓ | `Nu │ -s │ ·ac │ as │ ă │ .` |
| N-o să meargă. | 8 | ✓ | `N │ -o │ ·să │ ·m │ ear │ g │ ă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 6 | ✓ | `M │ -a │ ș │ ·bu │ cura │ .` |
| L-aș întreba. | 7 | ✓ | `L │ -a │ ș │ ·înt │ re │ ba │ .` |
| S-ar putea. | 5 | ✓ | `S │ -ar │ ·pute │ a │ .` |
| I-ar plăcea. | 6 | ✓ | `I │ -ar │ ·pl │ ă │ cea │ .` |
| Ne-am duce dacă am putea. | 10 | ✓ | `Ne │ -am │ ·du │ ce │ ·dac │ ă │ ·am │ ·pute │ a │ .` |
| V-ați supăra? | 7 | ✓ | `V │ -a │ ți │ ·sup │ ă │ ra │ ?` |
| Să-mi spui tot. | 8 | ✓ | `S │ ă │ -m │ i │ ·sp │ ui │ ·tot │ .` |
| Să-ți fie de bine. | 9 | ✓ | `S │ ă │ - │ ți │ ·fie │ ·de │ ·b │ ine │ .` |
| Să-i spunem. | 6 | ✓ | `S │ ă │ -i │ ·spun │ em │ .` |
| Să-l chemăm. | 6 | ✓ | `S │ ă │ -l │ ·chem │ ăm │ .` |
| Să-și facă temele. | 9 | ✓ | `S │ ă │ - │ și │ ·fac │ ă │ ·tem │ ele │ .` |
| O să-l sun. | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| Am să-ți scriu. | 7 | ✓ | `Am │ ·să │ - │ ți │ ·scri │ u │ .` |
| Hai s-o facem! | 7 | ✓ | `H │ ai │ ·s │ -o │ ·fac │ em │ !` |
| Ar fi bine s-o știi. | 11 | ✓ | `Ar │ ·fi │ ·b │ ine │ ·s │ -o │ · │ ș │ t │ ii │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 6 | ✓ | `Î │ n │ tr │ -un │ ·an │ .` |
| Dintr-o dată. | 6 | ✓ | `D │ intr │ -o │ ·dat │ ă │ .` |
| Printr-un miracol. | 6 | ✓ | `Pr │ intr │ -un │ ·mirac │ ol │ .` |
| Printr-o fereastră. | 8 | ✓ | `Pr │ intr │ -o │ ·f │ ere │ astr │ ă │ .` |
| Dintr-un motiv. | 5 | ✓ | `D │ intr │ -un │ ·motiv │ .` |
| De-a lungul râului. | 8 | ✓ | `De │ -a │ ·lung │ ul │ ·r │ â │ ului │ .` |
| Pe-a doua zi. | 6 | ✓ | `Pe │ -a │ ·dou │ a │ ·zi │ .` |
| De-a dreptul. | 6 | ✓ | `De │ -a │ ·dre │ pt │ ul │ .` |
| De-un an. | 4 | ✓ | `De │ -un │ ·an │ .` |
| Pe-un drum lung. | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 6 | ✓ | `C │ âte │ -o │ ·dat │ ă │ .` |
| Într-însul. | 8 | ✓ | `Î │ n │ tr │ - │ î │ ns │ ul │ .` |
| La-nceput a fost cuvântul. | 12 | ✓ | `La │ -n │ ce │ put │ ·a │ ·fost │ ·cu │ v │ â │ nt │ ul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 9 | ✓ | `Sp │ une │ -m │ i │ ·a │ dev │ ăr │ ul │ !` |
| Dă-mi-l! | 6 | ✓ | `D │ ă │ -m │ i │ -l │ !` |
| Adu-mi-o aici. | 8 | ✓ | `A │ du │ -m │ i │ -o │ ·a │ ici │ .` |
| Du-te acasă! | 6 | ✓ | `Du │ -te │ ·ac │ as │ ă │ !` |
| Uită-te la mine. | 7 | ✓ | `U │ it │ ă │ -te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 7 | ✓ | `I │ a │ -l │ ·cu │ ·t │ ine │ .` |
| Lasă-mă în pace. | 7 | ✓ | `Las │ ă │ -m │ ă │ ·în │ ·pace │ .` |
| Fă-o acum. | 5 | ✓ | `F │ ă │ -o │ ·acum │ .` |
| Spuneți-mi! | 6 | ✓ | `Sp │ une │ ți │ -m │ i │ !` |
| Dați-mi-le! | 6 | ✓ | `Da │ ți │ -m │ i │ -le │ !` |
| Zi-i ce vrei. | 7 | ✓ | `Z │ i │ -i │ ·ce │ ·v │ rei │ .` |
| Las-o baltă. | 6 | ✓ | `Las │ -o │ ·b │ alt │ ă │ .` |
| Ajută-ne! | 5 | ✓ | `Aj │ ut │ ă │ -ne │ !` |
| Întoarce-te! | 7 | ✓ | `Î │ nt │ o │ ar │ ce │ -te │ !` |
| Gândește-te bine. | 9 | ✓ | `G │ â │ nde │ ș │ te │ -te │ ·b │ ine │ .` |
| Spunându-mi asta, a plecat. | 13 | ✓ | `Sp │ un │ ând │ u │ -m │ i │ ·ast │ a │ , │ ·a │ ·ple │ cat │ .` |
| Făcându-se seară. | 10 | ✓ | `F │ ă │ c │ ând │ u │ -se │ ·se │ ar │ ă │ .` |
| Dându-și seama de greșeală. | 14 | ✓ | `D │ ând │ u │ - │ și │ ·se │ ama │ ·de │ ·gre │ ș │ e │ al │ ă │ .` |
| Fără a-l întreba. | 9 | ✓ | `F │ ăr │ ă │ ·a │ -l │ ·înt │ re │ ba │ .` |
| Înainte de a-și da seama. | 12 | ✓ | `Î │ n │ aint │ e │ ·de │ ·a │ - │ și │ ·da │ ·se │ ama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| Văzutu-l-am. | 8 | ✓ | `V │ ă │ z │ ut │ u │ -l │ -am │ .` |
| Fost-a odată ca niciodată. | 11 | ✓ | `F │ ost │ -a │ ·o │ dat │ ă │ ·ca │ ·nic │ iod │ ată │ .` |
| Inima-mi bate. | 7 | ✓ | `In │ ima │ -m │ i │ ·b │ ate │ .` |
| Mama-ți spune. | 7 | ✓ | `M │ ama │ - │ ți │ ·sp │ une │ .` |
| Casa-i mare. | 5 | ✓ | `C │ asa │ -i │ ·mare │ .` |
| Uite-l! | 4 | ✓ | `U │ ite │ -l │ !` |
| Iată-l! | 4 | ✓ | `I │ ată │ -l │ !` |
| Iat-o! | 4 | ✓ | `I │ at │ -o │ !` |
| Adu-ți aminte. | 7 | ✓ | `A │ du │ - │ ți │ ·am │ inte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 6 | ✓ | `C │ -am │ ·z │ is │ ·eu │ .` |
| C-o să plouă. | 7 | ✓ | `C │ -o │ ·să │ ·pl │ ou │ ă │ .` |
| Că-i frig. | 6 | ✓ | `C │ ă │ -i │ ·fr │ ig │ .` |
| De-aia am venit. | 7 | ✓ | `De │ -a │ ia │ ·am │ ·ven │ it │ .` |
| D-aia. | 4 | ✓ | `D │ -a │ ia │ .` |
| De-acum înainte. | 7 | ✓ | `De │ -ac │ um │ ·în │ aint │ e │ .` |
| Pe-acolo. | 4 | ✓ | `Pe │ -ac │ olo │ .` |
| P-aici. | 4 | ✓ | `P │ -a │ ici │ .` |
| Ca-n povești. | 7 | ✓ | `Ca │ -n │ ·p │ ove │ ș │ ti │ .` |
| Pân-acum. | 5 | ✓ | `P │ ân │ -ac │ um │ .` |
| Mi-e foame. | 5 | ✓ | `Mi │ -e │ ·fo │ ame │ .` |
| Ți-e dor de casă? | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| Care-i problema? | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| Ce-i asta? | 5 | ✓ | `Ce │ -i │ ·ast │ a │ ?` |
| Cine-a fost? | 5 | ✓ | `C │ ine │ -a │ ·fost │ ?` |
| Unde-ai fost? | 6 | ✓ | `Und │ e │ - │ ai │ ·fost │ ?` |
| Cum ți-a mers? | 7 | ✓ | `Cum │ · │ ți │ -a │ ·m │ ers │ ?` |
| Când l-ai văzut? | 10 | ✓ | `C │ ând │ ·l │ - │ ai │ ·v │ ă │ z │ ut │ ?` |
| Mi-s dragi. | 5 | ✓ | `Mi │ -s │ ·drag │ i │ .` |
| Nu-i așa? | 6 | ✓ | `Nu │ -i │ ·a │ ș │ a │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| ÎNTR-O ZI. | 7 | ✓ | `Î │ N │ TR │ -O │ ·Z │ I │ .` |
| s-a dus. | 4 | ✓ | `s │ -a │ ·dus │ .` |
| Sa-mi spui. | 6 | ✓ | `Sa │ -m │ i │ ·sp │ ui │ .` |
| Si-a luat haina. | 7 | ✓ | `Si │ -a │ ·lu │ at │ ·h │ aina │ .` |
| Intr-o zi. | 5 | ✓ | `In │ tr │ -o │ ·zi │ .` |
| Da-mi-l! | 5 | ✓ | `Da │ -m │ i │ -l │ !` |
| Dandu-i-le. | 6 | ✓ | `D │ and │ u │ -i │ -le │ .` |
| Sa-si ia haina. | 7 | ✓ | `Sa │ -s │ i │ ·ia │ ·h │ aina │ .` |
| S–a dus. | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| S‑a dus. | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| S - a dus. | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| Sa dus acasă. | 6 | ✓ | `Sa │ ·dus │ ·ac │ as │ ă │ .` |
| S'a dus. | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| Într'o zi. | 6 | ✓ | `Î │ n │ tr │ 'o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 11 | ✓ | `I │ a │ ·cart │ ea │ . │ ·I │ -a │ ·dat │ ·cart │ ea │ .` |
| Casa sa. S-a dus acasă. | 11 | ✓ | `C │ asa │ ·sa │ . │ ·S │ -a │ ·dus │ ·ac │ as │ ă │ .` |
| Merg la mare. L-a văzut. | 12 | ✓ | `M │ erg │ ·la │ ·mare │ . │ ·L │ -a │ ·v │ ă │ z │ ut │ .` |
| Mama. M-am dus. | 7 | ✓ | `M │ ama │ . │ ·M │ -am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 9 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sun │ at │ .` |
| Vă rog. V-a sunat cineva. | 11 | ✓ | `V │ ă │ ·rog │ . │ ·V │ -a │ ·sun │ at │ ·cine │ va │ .` |
| Sau poate. S-au dus. | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 10 | ✓ | `Ce │ ai │ . │ ·Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| Mai vino. M-ai uitat? | 11 | ✓ | `M │ ai │ ·v │ ino │ . │ ·M │ - │ ai │ ·uit │ at │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 4 | ✓ | `n │ ord │ - │ est` |
| Cluj-Napoca | 5 | ✓ | `Cl │ uj │ -N │ ap │ oca` |
| a II-a oară | 6 | ✓ | `a │ ·II │ -a │ ·o │ ar │ ă` |
| prim-ministru | 4 | ✓ | `prim │ -min │ ist │ ru` |
| după-amiază | 5 | ✓ | `dup │ ă │ -am │ iaz │ ă` |
| bună-dimineața | 8 | ✓ | `b │ un │ ă │ -d │ im │ inea │ ț │ a` |
| floarea-soarelui | 5 | ✓ | `flo │ area │ -so │ arel │ ui` |
| e-mail | 2 | ✓ | `e │ -mail` |
| ex-ministru | 4 | ✓ | `ex │ -min │ ist │ ru` |
| Coca-Cola | 3 | ✓ | `C │ oca │ -Cola` |
| rămas-bun | 5 | ✓ | `r │ ă │ mas │ -b │ un` |
| câine-lup | 5 | ✓ | `c │ â │ ine │ -l │ up` |
| sud-vest | 4 | ✓ | `s │ ud │ - │ vest` |
| anti-COVID | 3 | ✓ | `anti │ -C │ OVID` |
| la-la-la | 3 | ✓ | `la │ -la │ -la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 20 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·n │ imen │ i │ ·că │ ·s │ -a │ ·mut │ at │ ·în │ tr │ -un │ ·alt │ ·ora │ ș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 25 | ✓ | `D │ ac │ ă │ ·l │ -a │ ș │ ·fi │ · │ ș │ ti │ ut │ , │ ·i │ -a │ ș │ ·fi │ ·sp │ us │ ·să │ ·nu │ ·se │ ·d │ uc │ ă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 23 | ✓ | `Mi │ -a │ ·z │ is │ ·c │ -o │ ·să │ ·mi │ -l │ ·ad │ uc │ ă │ ·m │ â │ ine │ , │ ·dar │ ·n │ -a │ ·mai │ ·ven │ it │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 23 | ✓ | `D │ ând │ u │ - │ și │ ·se │ ama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ -a │ ·gr │ ă │ bit │ ·să │ -i │ ·scri │ e │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 19 | ✓ | `Sp │ une │ -m │ i │ ·ce │ - │ ai │ ·f │ ă │ cut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 15 | ✓ | `De │ -a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ -au │ ·constr │ uit │ ·sing │ uri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 23 | ✓ | `Te │ -am │ ·că │ ut │ at │ ·p │ este │ ·tot │ , │ ·dar │ ·n │ -am │ ·re │ u │ ș │ it │ ·să │ ·te │ ·g │ ă │ s │ esc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 25 | ✓ | `I │ a │ -l │ ·de │ ·m │ ân │ ă │ ·și │ ·du │ -l │ ·ac │ as │ ă │ , │ ·că │ ·s │ -a │ ·f │ ă │ cut │ ·t │ âr │ zi │ u │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 28 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·mi │ -ar │ ·pl │ ă │ cea │ ·să │ ·m │ ă │ ·mut │ ·în │ tr │ -o │ · │ ț │ ar │ ă │ ·str │ ă │ in │ ă │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 26 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·sp │ us │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·l │ ă │ sa │ ·să │ - │ și │ ·fac │ ă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 10 | ✓ | `‹C8› │ ‹98› │ ti │ in │ ț │ a │ ·și │ · │ ț │ ara` |
| Ştiinţa şi ţara | 9 | ✓ | `Ş │ ti │ in │ ţ │ a │ ·şi │ ·‹C5› │ ‹A3› │ ara` |
| Stiinta si tara | 6 | ✓ | `St │ i │ inta │ ·si │ ·t │ ara` |
| ȘTIINȚA ȘI ȚARA | 15 | ✓ | `‹C8› │ ‹98› │ TI │ IN │ ‹C8› │ ‹9A› │ A │ · │ ‹C8› │ ‹98› │ I │ · │ ‹C8› │ ‹9A› │ ARA` |
| fată față | 5 | ✓ | `fat │ ă │ ·fa │ ț │ ă` |
| pește peste | 5 | ✓ | `pe │ ș │ te │ ·p │ este` |
| mână mana | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| rău rau | 4 | ✓ | `r │ ă │ u │ ·rau` |
| Țepeș | 5 | ✓ | `‹C8› │ ‹9A› │ e │ pe │ ș` |
| Ţepeş | 5 | ✓ | `‹C5› │ ‹A2› │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 6 | ✓ | `‹C8› │ ‹98› │ te │ fan │ ·cel │ ·Mare` |
| Mihai Eminescu | 6 | ✓ | `M │ ih │ ai │ ·Emin │ esc │ u` |
| Cluj-Napoca | 5 | ✓ | `Cl │ uj │ -N │ ap │ oca` |
| Bistrița-Năsăud | 10 | ✓ | `B │ ist │ ri │ ț │ a │ -N │ ă │ s │ ă │ ud` |
| Târgu Mureș | 7 | ✓ | `T │ â │ rg │ u │ ·M │ ure │ ș` |
| Dunărea | 4 | ✓ | `D │ un │ ă │ rea` |
| Munții Făgăraș | 10 | ✓ | `M │ un │ ț │ ii │ ·F │ ă │ g │ ă │ ra │ ș` |
| Iași | 3 | ✓ | `I │ a │ și` |
| Timișoara | 5 | ✓ | `Tim │ i │ ș │ o │ ara` |
| Constanța | 4 | ✓ | `Const │ an │ ț │ a` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 6 | ✓ | `12 │ . │ 345 │ , │ 67 │ ·lei` |
| 1 decembrie 1918 | 7 | ✓ | `1 │ ·dec │ emb │ rie │ · │ 191 │ 8` |
| ora 07:42 | 5 | ✓ | `ora │ · │ 07 │ : │ 42` |
| 3,5% | 4 | ✓ | `3 │ , │ 5 │ %` |
| 2026-12-30 | 6 | ✓ | `202 │ 6 │ - │ 12 │ - │ 30` |
| 1.000.000 | 5 | ✓ | `1 │ . │ 000 │ . │ 000` |
| a XX-a | 3 | ✓ | `a │ ·XX │ -a` |
| Anul 2026 | 5 | ✓ | `An │ ul │ · │ 202 │ 6` |
| tel. 0721 000 000 | 9 | ✓ | `tel │ . │ · │ 072 │ 1 │ · │ 000 │ · │ 000` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 14 | ✓ | `Art │ . │ · │ 5 │ ·al │ in │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 9 | ✓ | `O │ UG │ ·nr │ . │ · │ 155 │ / │ 202 │ 4` |
| Monitorul Oficial al României, Partea I | 13 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i │ , │ ·Part │ ea │ ·I` |
| în termen de 30 de zile lucrătoare | 14 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 30 │ ·de │ ·z │ ile │ ·lucr │ ă │ to │ are` |
| Codul de procedură civilă | 8 | ✓ | `Cod │ ul │ ·de │ ·proced │ ur │ ă │ ·civil │ ă` |
| hotărârea definitivă și irevocabilă | 13 | ✓ | `hot │ ăr │ â │ rea │ ·definit │ iv │ ă │ ·și │ ·ire │ v │ oc │ abil │ ă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 8 | ✓ | `Am │ ·f │ ă │ cut │ ·deploy │ ·pe │ ·staging │ .` |
| fine-tuning-ul modelului | 6 | ✓ | `fine │ -t │ uning │ -ul │ ·model │ ului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| click pe butonul de login | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| upload-ul fișierului | 6 | ✓ | `upload │ -ul │ ·fi │ ș │ ier │ ului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 6 | ✓ | `release │ -ul │ ·de │ ·v │ iner │ i` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 5 | ✓ | `de │ ·a │ sem │ ene │ a` |
| în ceea ce privește | 8 | ✓ | `î │ n │ ·c │ eea │ ·ce │ ·prive │ ș │ te` |
| în conformitate cu | 5 | ✓ | `î │ n │ ·conform │ itate │ ·cu` |
| pe de altă parte | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |
| în același timp | 6 | ✓ | `î │ n │ ·ac │ ela │ și │ ·timp` |
| din ce în ce mai mult | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| cu toate acestea | 6 | ✓ | `cu │ ·to │ ate │ ·ace │ ste │ a` |
| în primul rând | 6 | ✓ | `î │ n │ ·prim │ ul │ ·r │ ând` |
| la nivel național | 5 | ✓ | `la │ ·nivel │ ·na │ ț │ ional` |
| în cazul în care | 6 | ✓ | `î │ n │ ·caz │ ul │ ·în │ ·care` |
| Monitorul Oficial al României | 9 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i` |
| Uniunea Europeană | 5 | ✓ | `Uni │ une │ a │ ·European │ ă` |
| Banca Națională a României | 11 | ✓ | `Ban │ ca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i` |
| Curtea Constituțională | 7 | ✓ | `Cur │ tea │ ·Constit │ u │ ț │ ional │ ă` |
| în termen de 30 de zile | 10 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 30 │ ·de │ ·z │ ile` |
| potrivit legii | 5 | ✓ | `pot │ riv │ it │ ·leg │ ii` |
| s-a dus într-o zi la București | 13 | ✓ | `s │ -a │ ·dus │ ·în │ tr │ -o │ ·zi │ ·la │ ·B │ uc │ ure │ ș │ ti` |
| De asemenea, s-a stabilit că nu e cazul. | 16 | ✓ | `De │ ·a │ sem │ ene │ a │ , │ ·s │ -a │ ·stab │ ilit │ ·că │ ·nu │ ·e │ ·caz │ ul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 21 | ✓ | `Î │ n │ ·c │ eea │ ·ce │ ·m │ ă │ ·prive │ ș │ te │ , │ ·n │ -am │ ·nim │ ic │ ·de │ ·ad │ ă │ ug │ at │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 16 | ✓ | `Cu │ ·to │ ate │ ·ace │ ste │ a │ , │ ·l │ -am │ ·sun │ at │ ·a │ ·dou │ a │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 23 | ✓ | `Ban │ ca │ ·Na │ ț │ ional │ ă │ ·a │ ·Rom │ â │ nie │ i │ ·a │ ·men │ ț │ in │ ut │ ·r │ ata │ ·dob │ ân │ z │ ii │ .` |
| Copiii învață la școală despre istoria țării. | 21 | ✓ | `Cop │ iii │ ·în │ va │ ț │ ă │ ·la │ · │ ș │ coal │ ă │ ·despre │ · │ istor │ ia │ · │ ț │ ă │ ri │ i │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 21 | ✓ | `M │ â │ ine │ ·dim │ inea │ ț │ ă │ ·ple │ c │ ăm │ ·spre │ ·m │ unte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 19 | ✓ | `Le │ ge │ a │ ·intr │ ă │ ·în │ ·v │ igo │ are │ ·la │ ·tre │ i │ ·z │ ile │ ·de │ ·la │ ·public │ are │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 26 | ✓ | `Nu │ · │ ș │ ti │ u │ ·dac │ ă │ ·o │ ·să │ ·re │ u │ ș │ im │ ·să │ ·termin │ ăm │ ·pro │ iect │ ul │ ·p │ ân │ ă │ ·v │ iner │ i │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 22 | ✓ | `Pe │ ·mal │ urile │ ·Dun │ ă │ ri │ i │ , │ ·dim │ ine │ ț │ ile │ ·ad │ uc │ ·m │ ire │ asma │ ·stu │ ful │ ui │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 2 | ✓ | `international │ ization` |
| doesn't | 2 | ✓ | `doesn │ 't` |
| Tokenization splits text into pieces. | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 11 | ✓ | `Roman │ ian │ ·uses │ ·five │ ·letters │ ·with │ ·di │ ac │ rit │ ics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 10 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 42 │ ;` |
| if err != nil { return err } | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 5 | ✓ | `<div │ ·class │ =" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 13 | ✓ | `An │ ex │ a │ ·nr │ . │ · │ 2 │ ··········· │ ·T │ abel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 11 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·dou │ ă │ ·r │ ând │ uri` |
| Mulțumesc! 😊 | 7 | ✓ | `Mul │ ț │ um │ esc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 11 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ ime │ le │ »` |
