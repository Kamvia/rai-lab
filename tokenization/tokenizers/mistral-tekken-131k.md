# mistral-tekken-131k

Family: Multilingual · vocabulary `131,072` · **2140** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 2 | ✓ | `pent │ ru` |
| România | 2 | ✓ | `Rom │ ânia` |
| București | 3 | ✓ | `B │ uc │ urești` |
| guvernul | 3 | ✓ | `gu │ vern │ ul` |
| oamenii | 3 | ✓ | `o │ amen │ ii` |
| frumoasă | 3 | ✓ | `fr │ umo │ asă` |
| întotdeauna | 5 | ✓ | `î │ nt │ ot │ dea │ una` |
| calculator | 2 | ✓ | `cal │ culator` |
| dezvoltare | 3 | ✓ | `dez │ volt │ are` |
| învățământ | 4 | ✓ | `în │ v │ ăț │ ământ` |
| sănătate | 4 | ✓ | `s │ ăn │ ăt │ ate` |
| mulțumesc | 4 | ✓ | `mul │ ț │ umes │ c` |
| țară | 2 | ✓ | `ț │ ară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 4 | ✓ | `const │ itu │ țional │ itate` |
| neconstituționalitatea | 5 | ✓ | `ne │ const │ itu │ țional │ itatea` |
| responsabilitatea | 4 | ✓ | `res │ pons │ abil │ itatea` |
| internaționalizare | 5 | ✓ | `inter │ na │ țional │ iz │ are` |
| antiinflaționist | 5 | ✓ | `anti │ infl │ a │ țion │ ist` |
| binecuvântare | 5 | ✓ | `bine │ c │ uv │ ânt │ are` |
| nemaipomenit | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| dezinformare | 4 | ✓ | `de │ zin │ form │ are` |
| autodeterminare | 5 | ✓ | `aut │ od │ eterm │ in │ are` |
| electroalimentare | 5 | ✓ | `elect │ ro │ al │ iment │ are` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·cas │ elor` |
| copil copilul copilului copiilor | 11 | ✓ | `cop │ il │ ·cop │ il │ ul │ ·cop │ il │ ului │ ·cop │ i │ ilor` |
| frumos frumoasă frumoși frumoaselor | 13 | ✓ | `fr │ um │ os │ ·fr │ umo │ asă │ ·fr │ umo │ și │ ·fr │ umo │ as │ elor` |
| lucrez lucrăm lucraserăm lucrând | 11 | ✓ | `lu │ cre │ z │ ·lucr │ ăm │ ·luc │ ras │ er │ ăm │ ·lucr │ ând` |
| știu știm știuserăm știind | 9 | ✓ | `ști │ u │ ·ș │ tim │ ·ști │ user │ ăm │ ·ști │ ind` |
| hotărăsc hotărâm hotărâserăm hotărând | 14 | ✓ | `hot │ ără │ sc │ ·hot │ ăr │ âm │ ·hot │ ăr │ â │ ser │ ăm │ ·hot │ ăr │ ând` |
| țară țara țării țărilor | 8 | ✓ | `ț │ ară │ ·ț │ ara │ ·ță │ rii │ ·ță │ rilor` |
| pădure pădurea pădurii pădurilor | 12 | ✓ | `p │ ăd │ ure │ ·pă │ d │ urea │ ·pă │ dur │ ii │ ·pă │ dur │ ilor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 6 | ✓ | `S │ -a │ ·dus │ ·ac │ asă │ .` |
| L-am văzut ieri. | 8 | ✓ | `L │ -am │ ·v │ ă │ zut │ ·i │ eri │ .` |
| Nu mi-a spus nimic. | 8 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·nim │ ic │ .` |
| Într-o zi de vară. | 8 | ✓ | `În │ tr │ -o │ ·zi │ ·de │ ·var │ ă │ .` |
| N-am timp acum. | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 7 | ✓ | `S │ ă │ -și │ ·ia │ ·h │ aina │ .` |
| Spune-mi-o! | 5 | ✓ | `Sp │ une │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 9 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·ple │ cat │ .` |
| Ce-ai făcut? | 5 | ✓ | `Ce │ - │ ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 6 | ✓ | `Din │ tr │ -un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 8 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·mâ │ ine │ .` |
| I-am dat cartea. | 6 | ✓ | `I │ -am │ ·dat │ ·carte │ a │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 7 | ✓ | `M │ -a │ ·sun │ at │ ·ase │ ară │ .` |
| Te-a căutat cineva. | 7 | ✓ | `Te │ -a │ ·că │ utat │ ·cine │ va │ .` |
| L-au prins pe hoț. | 7 | ✓ | `L │ -au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 7 | ✓ | `I │ -au │ ·scris │ ·o │ ·scris │ oare │ .` |
| Ne-a invitat la masă. | 8 | ✓ | `Ne │ -a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |
| V-a plăcut filmul? | 8 | ✓ | `V │ -a │ ·pl │ ă │ cut │ ·film │ ul │ ?` |
| Le-am spus adevărul. | 9 | ✓ | `Le │ -am │ ·sp │ us │ ·a │ dev │ ăr │ ul │ .` |
| Ți-am adus ceva. | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·ad │ us │ ·ce │ va │ .` |
| Mi-ai promis. | 5 | ✓ | `Mi │ - │ ai │ ·promis │ .` |
| S-au întâlnit la gară. | 10 | ✓ | `S │ -au │ ·înt │ â │ ln │ it │ ·la │ ·gar │ ă │ .` |
| Și-a cumpărat o mașină. | 12 | ✓ | `‹C8› │ ‹98› │ i │ -a │ ·c │ ump │ ărat │ ·o │ ·ma │ ș │ ină │ .` |
| Și-au luat rămas-bun. | 11 | ✓ | `‹C8› │ ‹98› │ i │ -au │ ·lu │ at │ ·ră │ mas │ -b │ un │ .` |
| V-ați gândit bine? | 9 | ✓ | `V │ -a │ ți │ ·g │ ând │ it │ ·b │ ine │ ?` |
| Ne-ați ajutat mult. | 7 | ✓ | `Ne │ -a │ ți │ ·aj │ utat │ ·mult │ .` |
| L-ați văzut? | 7 | ✓ | `L │ -a │ ți │ ·v │ ă │ zut │ ?` |
| M-ați înțeles? | 7 | ✓ | `M │ -a │ ți │ ·în │ ț │ eles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 6 | ✓ | `Mi │ -l │ ·dai │ ·și │ ·mie │ ?` |
| Ți-o dau mâine. | 8 | ✓ | `‹C8› │ ‹9A› │ i │ -o │ ·dau │ ·mâ │ ine │ .` |
| I-l trimit azi. | 7 | ✓ | `I │ -l │ ·tr │ imit │ ·az │ i │ .` |
| Ni-l prezintă directorul. | 7 | ✓ | `Ni │ -l │ ·prez │ intă │ ·director │ ul │ .` |
| Vi-l recomand. | 5 | ✓ | `Vi │ -l │ ·recom │ and │ .` |
| Li-l arăt eu. | 6 | ✓ | `Li │ -l │ ·ar │ ăt │ ·eu │ .` |
| Mi-i aduce fratele. | 7 | ✓ | `Mi │ -i │ ·a │ duce │ ·fr │ atele │ .` |
| Ți-le dau înapoi. | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -le │ ·dau │ ·în │ ap │ oi │ .` |
| Mi l-a dat ieri. | 7 | ✓ | `Mi │ ·l │ -a │ ·dat │ ·i │ eri │ .` |
| Ți l-am trimis. | 8 | ✓ | `‹C8› │ ‹9A› │ i │ ·l │ -am │ ·trim │ is │ .` |
| Nu ți le-am dat. | 7 | ✓ | `Nu │ · │ ți │ ·le │ -am │ ·dat │ .` |
| Și l-a asumat. | 8 | ✓ | `‹C8› │ ‹98› │ i │ ·l │ -a │ ·as │ umat │ .` |
| Să mi-l dai. | 6 | ✓ | `S │ ă │ ·mi │ -l │ ·dai │ .` |
| Nu mi-o mai cere. | 6 | ✓ | `Nu │ ·mi │ -o │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 6 | ✓ | `N │ -am │ ·în │ ț │ eles │ .` |
| N-a venit nimeni. | 7 | ✓ | `N │ -a │ ·ven │ it │ ·nim │ eni │ .` |
| N-au plecat încă. | 6 | ✓ | `N │ -au │ ·ple │ cat │ ·încă │ .` |
| N-ai dreptate. | 6 | ✓ | `N │ - │ ai │ ·drept │ ate │ .` |
| N-ați auzit? | 7 | ✓ | `N │ -a │ ți │ ·au │ z │ it │ ?` |
| N-aș zice asta. | 8 | ✓ | `N │ -a │ ș │ ·z │ ice │ ·a │ sta │ .` |
| N-o cunosc. | 5 | ✓ | `N │ -o │ ·cun │ osc │ .` |
| N-are rost. | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| Nu-i nimic. | 5 | ✓ | `Nu │ -i │ ·nim │ ic │ .` |
| Nu-l mai văd. | 6 | ✓ | `Nu │ -l │ ·mai │ ·v │ ăd │ .` |
| Nu-mi place. | 4 | ✓ | `Nu │ -mi │ ·place │ .` |
| Nu-ți face griji. | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| Nu-s acasă. | 5 | ✓ | `Nu │ -s │ ·ac │ asă │ .` |
| N-o să meargă. | 7 | ✓ | `N │ -o │ ·să │ ·me │ arg │ ă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 6 | ✓ | `M │ -a │ ș │ ·buc │ ura │ .` |
| L-aș întreba. | 6 | ✓ | `L │ -a │ ș │ ·între │ ba │ .` |
| S-ar putea. | 5 | ✓ | `S │ -ar │ ·pute │ a │ .` |
| I-ar plăcea. | 6 | ✓ | `I │ -ar │ ·pl │ ă │ cea │ .` |
| Ne-am duce dacă am putea. | 9 | ✓ | `Ne │ -am │ ·du │ ce │ ·dacă │ ·am │ ·pute │ a │ .` |
| V-ați supăra? | 7 | ✓ | `V │ -a │ ți │ ·sup │ ă │ ra │ ?` |
| Să-mi spui tot. | 7 | ✓ | `S │ ă │ -mi │ ·sp │ ui │ ·tot │ .` |
| Să-ți fie de bine. | 9 | ✓ | `S │ ă │ - │ ți │ ·fie │ ·de │ ·b │ ine │ .` |
| Să-i spunem. | 6 | ✓ | `S │ ă │ -i │ ·spun │ em │ .` |
| Să-l chemăm. | 6 | ✓ | `S │ ă │ -l │ ·chem │ ăm │ .` |
| Să-și facă temele. | 8 | ✓ | `S │ ă │ -și │ ·fac │ ă │ ·tem │ ele │ .` |
| O să-l sun. | 5 | ✓ | `O │ ·să │ -l │ ·sun │ .` |
| Am să-ți scriu. | 7 | ✓ | `Am │ ·să │ - │ ți │ ·scri │ u │ .` |
| Hai s-o facem! | 6 | ✓ | `Hai │ ·s │ -o │ ·fac │ em │ !` |
| Ar fi bine s-o știi. | 9 | ✓ | `Ar │ ·fi │ ·b │ ine │ ·s │ -o │ ·ști │ i │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 5 | ✓ | `În │ tr │ -un │ ·an │ .` |
| Dintr-o dată. | 6 | ✓ | `Din │ tr │ -o │ ·dat │ ă │ .` |
| Printr-un miracol. | 6 | ✓ | `Prin │ tr │ -un │ ·mirac │ ol │ .` |
| Printr-o fereastră. | 8 | ✓ | `Prin │ tr │ -o │ ·f │ ere │ astr │ ă │ .` |
| Dintr-un motiv. | 5 | ✓ | `Din │ tr │ -un │ ·motiv │ .` |
| De-a lungul râului. | 8 | ✓ | `De │ -a │ ·lung │ ul │ ·r │ â │ ului │ .` |
| Pe-a doua zi. | 6 | ✓ | `Pe │ -a │ ·dou │ a │ ·zi │ .` |
| De-a dreptul. | 5 | ✓ | `De │ -a │ ·drept │ ul │ .` |
| De-un an. | 4 | ✓ | `De │ -un │ ·an │ .` |
| Pe-un drum lung. | 5 | ✓ | `Pe │ -un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 6 | ✓ | `C │ âte │ -o │ ·dat │ ă │ .` |
| Într-însul. | 7 | ✓ | `În │ tr │ - │ î │ ns │ ul │ .` |
| La-nceput a fost cuvântul. | 11 | ✓ | `La │ -n │ ce │ put │ ·a │ ·fost │ ·cu │ v │ ânt │ ul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 8 | ✓ | `Sp │ une │ -mi │ ·a │ dev │ ăr │ ul │ !` |
| Dă-mi-l! | 5 | ✓ | `D │ ă │ -mi │ -l │ !` |
| Adu-mi-o aici. | 7 | ✓ | `A │ du │ -mi │ -o │ ·a │ ici │ .` |
| Du-te acasă! | 5 | ✓ | `Du │ -te │ ·ac │ asă │ !` |
| Uită-te la mine. | 6 | ✓ | `U │ ită │ -te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 7 | ✓ | `I │ a │ -l │ ·cu │ ·t │ ine │ .` |
| Lasă-mă în pace. | 7 | ✓ | `Las │ ă │ -m │ ă │ ·în │ ·pace │ .` |
| Fă-o acum. | 5 | ✓ | `F │ ă │ -o │ ·acum │ .` |
| Spuneți-mi! | 5 | ✓ | `Sp │ une │ ți │ -mi │ !` |
| Dați-mi-le! | 5 | ✓ | `Da │ ți │ -mi │ -le │ !` |
| Zi-i ce vrei. | 7 | ✓ | `Z │ i │ -i │ ·ce │ ·v │ rei │ .` |
| Las-o baltă. | 5 | ✓ | `Las │ -o │ ·balt │ ă │ .` |
| Ajută-ne! | 5 | ✓ | `A │ jut │ ă │ -ne │ !` |
| Întoarce-te! | 6 | ✓ | `În │ to │ ar │ ce │ -te │ !` |
| Gândește-te bine. | 8 | ✓ | `G │ ând │ e │ ște │ -te │ ·b │ ine │ .` |
| Spunându-mi asta, a plecat. | 11 | ✓ | `Sp │ un │ ându │ -mi │ ·a │ sta │ , │ ·a │ ·ple │ cat │ .` |
| Făcându-se seară. | 8 | ✓ | `F │ ă │ c │ ându │ -se │ ·se │ ară │ .` |
| Dându-și seama de greșeală. | 12 | ✓ | `D │ ându │ -și │ ·se │ ama │ ·de │ ·gre │ ș │ e │ al │ ă │ .` |
| Fără a-l întreba. | 7 | ✓ | `F │ ără │ ·a │ -l │ ·între │ ba │ .` |
| Înainte de a-și da seama. | 9 | ✓ | `În │ ainte │ ·de │ ·a │ -și │ ·da │ ·se │ ama │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 5 | ✓ | `D │ usu │ -s │ -a │ .` |
| Văzutu-l-am. | 7 | ✓ | `V │ ă │ z │ utu │ -l │ -am │ .` |
| Fost-a odată ca niciodată. | 10 | ✓ | `F │ ost │ -a │ ·od │ ată │ ·ca │ ·nici │ od │ ată │ .` |
| Inima-mi bate. | 5 | ✓ | `In │ ima │ -mi │ ·bate │ .` |
| Mama-ți spune. | 7 | ✓ | `M │ ama │ - │ ți │ ·sp │ une │ .` |
| Casa-i mare. | 4 | ✓ | `Casa │ -i │ ·mare │ .` |
| Uite-l! | 4 | ✓ | `U │ ite │ -l │ !` |
| Iată-l! | 4 | ✓ | `I │ ată │ -l │ !` |
| Iat-o! | 4 | ✓ | `I │ at │ -o │ !` |
| Adu-ți aminte. | 7 | ✓ | `A │ du │ - │ ți │ ·am │ inte │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 6 | ✓ | `C │ -am │ ·z │ is │ ·eu │ .` |
| C-o să plouă. | 7 | ✓ | `C │ -o │ ·să │ ·pl │ ou │ ă │ .` |
| Că-i frig. | 5 | ✓ | `C │ ă │ -i │ ·frig │ .` |
| De-aia am venit. | 7 | ✓ | `De │ -a │ ia │ ·am │ ·ven │ it │ .` |
| D-aia. | 4 | ✓ | `D │ -a │ ia │ .` |
| De-acum înainte. | 5 | ✓ | `De │ -ac │ um │ ·înainte │ .` |
| Pe-acolo. | 4 | ✓ | `Pe │ -ac │ olo │ .` |
| P-aici. | 4 | ✓ | `P │ -a │ ici │ .` |
| Ca-n povești. | 5 | ✓ | `Ca │ -n │ ·pove │ ști │ .` |
| Pân-acum. | 5 | ✓ | `P │ ân │ -ac │ um │ .` |
| Mi-e foame. | 5 | ✓ | `Mi │ -e │ ·fo │ ame │ .` |
| Ți-e dor de casă? | 9 | ✓ | `‹C8› │ ‹9A› │ i │ -e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| Care-i problema? | 4 | ✓ | `Care │ -i │ ·problema │ ?` |
| Ce-i asta? | 5 | ✓ | `Ce │ -i │ ·a │ sta │ ?` |
| Cine-a fost? | 5 | ✓ | `C │ ine │ -a │ ·fost │ ?` |
| Unde-ai fost? | 6 | ✓ | `U │ nde │ - │ ai │ ·fost │ ?` |
| Cum ți-a mers? | 8 | ✓ | `C │ um │ · │ ți │ -a │ ·m │ ers │ ?` |
| Când l-ai văzut? | 9 | ✓ | `C │ ând │ ·l │ - │ ai │ ·v │ ă │ zut │ ?` |
| Mi-s dragi. | 5 | ✓ | `Mi │ -s │ ·drag │ i │ .` |
| Nu-i așa? | 5 | ✓ | `Nu │ -i │ ·aș │ a │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 8 | ✓ | `S │ -A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| ÎNTR-O ZI. | 7 | ✓ | `Î │ N │ TR │ -O │ ·Z │ I │ .` |
| s-a dus. | 4 | ✓ | `s │ -a │ ·dus │ .` |
| Sa-mi spui. | 5 | ✓ | `Sa │ -mi │ ·sp │ ui │ .` |
| Si-a luat haina. | 7 | ✓ | `Si │ -a │ ·lu │ at │ ·h │ aina │ .` |
| Intr-o zi. | 5 | ✓ | `In │ tr │ -o │ ·zi │ .` |
| Da-mi-l! | 4 | ✓ | `Da │ -mi │ -l │ !` |
| Dandu-i-le. | 5 | ✓ | `D │ andu │ -i │ -le │ .` |
| Sa-si ia haina. | 7 | ✓ | `Sa │ -s │ i │ ·ia │ ·h │ aina │ .` |
| S–a dus. | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| S‑a dus. | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| S - a dus. | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| Sa dus acasă. | 5 | ✓ | `Sa │ ·dus │ ·ac │ asă │ .` |
| S'a dus. | 4 | ✓ | `S │ 'a │ ·dus │ .` |
| Într'o zi. | 5 | ✓ | `În │ tr │ 'o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 11 | ✓ | `I │ a │ ·carte │ a │ . │ ·I │ -a │ ·dat │ ·carte │ a │ .` |
| Casa sa. S-a dus acasă. | 9 | ✓ | `Casa │ ·sa │ . │ ·S │ -a │ ·dus │ ·ac │ asă │ .` |
| Merg la mare. L-a văzut. | 11 | ✓ | `M │ erg │ ·la │ ·mare │ . │ ·L │ -a │ ·v │ ă │ zut │ .` |
| Mama. M-am dus. | 7 | ✓ | `M │ ama │ . │ ·M │ -am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 9 | ✓ | `Ne │ a │ ·Ion │ . │ ·Ne │ -a │ ·sun │ at │ .` |
| Vă rog. V-a sunat cineva. | 12 | ✓ | `V │ ă │ ·ro │ g │ . │ ·V │ -a │ ·sun │ at │ ·cine │ va │ .` |
| Sau poate. S-au dus. | 7 | ✓ | `Sau │ ·poate │ . │ ·S │ -au │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 8 | ✓ | `Ce │ ai │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 9 | ✓ | `Mai │ ·vino │ . │ ·M │ - │ ai │ ·uit │ at │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 3 | ✓ | `n │ ord │ -est` |
| Cluj-Napoca | 5 | ✓ | `Cl │ uj │ -N │ ap │ oca` |
| a II-a oară | 5 | ✓ | `a │ ·II │ -a │ ·o │ ară` |
| prim-ministru | 3 | ✓ | `prim │ -minist │ ru` |
| după-amiază | 5 | ✓ | `dup │ ă │ -am │ iaz │ ă` |
| bună-dimineața | 5 | ✓ | `b │ ună │ -dim │ inea │ ța` |
| floarea-soarelui | 6 | ✓ | `f │ lo │ area │ -so │ arel │ ui` |
| e-mail | 2 | ✓ | `e │ -mail` |
| ex-ministru | 3 | ✓ | `ex │ -minist │ ru` |
| Coca-Cola | 3 | ✓ | `C │ oca │ -Cola` |
| rămas-bun | 5 | ✓ | `r │ ă │ mas │ -b │ un` |
| câine-lup | 5 | ✓ | `c │ â │ ine │ -l │ up` |
| sud-vest | 3 | ✓ | `sud │ -v │ est` |
| anti-COVID | 3 | ✓ | `anti │ -CO │ VID` |
| la-la-la | 3 | ✓ | `la │ -la │ -la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 16 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·nim │ eni │ ·că │ ·s │ -a │ ·mutat │ ·într │ -un │ ·alt │ ·oraș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 21 | ✓ | `D │ acă │ ·l │ -a │ ș │ ·fi │ ·ști │ ut │ , │ ·i │ -a │ ș │ ·fi │ ·sp │ us │ ·să │ ·nu │ ·se │ ·duc │ ă │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 22 | ✓ | `Mi │ -a │ ·z │ is │ ·c │ -o │ ·să │ ·mi │ -l │ ·a │ duc │ ă │ ·mâ │ ine │ , │ ·dar │ ·n │ -a │ ·mai │ ·ven │ it │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 21 | ✓ | `D │ ându │ -și │ ·se │ ama │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ -a │ ·gr │ ă │ bit │ ·să │ -i │ ·sc │ rie │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 16 | ✓ | `Sp │ une │ -mi │ ·ce │ - │ ai │ ·făcut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 14 | ✓ | `De │ -a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ -au │ ·construit │ ·sing │ uri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 18 | ✓ | `Te │ -am │ ·că │ utat │ ·peste │ ·tot │ , │ ·dar │ ·n │ -am │ ·reuș │ it │ ·să │ ·te │ ·gă │ s │ esc │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 18 | ✓ | `I │ a │ -l │ ·de │ ·m │ ână │ ·și │ ·du │ -l │ ·ac │ asă │ , │ ·că │ ·s │ -a │ ·făcut │ ·târziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 20 | ✓ | `Nu │ ·ști │ u │ ·dacă │ ·mi │ -ar │ ·pl │ ă │ cea │ ·să │ ·mă │ ·mut │ ·într │ -o │ ·ț │ ară │ ·str │ ă │ ină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 25 | ✓ | `‹C8› │ ‹9A› │ i │ -am │ ·sp │ us │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ -l │ ·mai │ ·l │ ă │ sa │ ·să │ -și │ ·fac │ ă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 8 | ✓ | `‹C8› │ ‹98› │ ti │ in │ ța │ ·și │ ·ț │ ara` |
| Ştiinţa şi ţara | 11 | ✓ | `Ş │ ti │ in │ ‹C5› │ ‹A3› │ a │ ·ş │ i │ ·‹C5› │ ‹A3› │ ara` |
| Stiinta si tara | 5 | ✓ | `St │ i │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 13 | ✓ | `‹C8› │ ‹98› │ T │ II │ N │ ‹C8› │ ‹9A› │ A │ ·Ș │ I │ ·Ț │ AR │ A` |
| fată față | 3 | ✓ | `f │ ată │ ·față` |
| pește peste | 3 | ✓ | `pe │ ște │ ·peste` |
| mână mana | 3 | ✓ | `m │ ână │ ·mana` |
| rău rau | 4 | ✓ | `r │ ă │ u │ ·rau` |
| Țepeș | 5 | ✓ | `‹C8› │ ‹9A› │ e │ pe │ ș` |
| Ţepeş | 5 | ✓ | `‹C5› │ ‹A2› │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 5 | ✓ | `‹C8› │ ‹98› │ tefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 5 | ✓ | `M │ ih │ ai │ ·Emin │ escu` |
| Cluj-Napoca | 5 | ✓ | `Cl │ uj │ -N │ ap │ oca` |
| Bistrița-Năsăud | 8 | ✓ | `B │ ist │ ri │ ța │ -N │ ă │ să │ ud` |
| Târgu Mureș | 6 | ✓ | `T │ âr │ gu │ ·M │ ure │ ș` |
| Dunărea | 3 | ✓ | `D │ ună │ rea` |
| Munții Făgăraș | 9 | ✓ | `M │ un │ ții │ ·F │ ă │ g │ ă │ ra │ ș` |
| Iași | 3 | ✓ | `I │ a │ și` |
| Timișoara | 5 | ✓ | `T │ imi │ ș │ o │ ara` |
| Constanța | 3 | ✓ | `Con │ stan │ ța` |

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
| Anul 2026 | 7 | ✓ | `An │ ul │ · │ 2 │ 0 │ 2 │ 6` |
| tel. 0721 000 000 | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 14 | ✓ | `Art │ . │ · │ 5 │ ·al │ in │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 10 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·Român │ iei │ , │ ·Parte │ a │ ·I` |
| în termen de 30 de zile lucrătoare | 12 | ✓ | `în │ ·term │ en │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucr │ ă │ toare` |
| Codul de procedură civilă | 7 | ✓ | `Cod │ ul │ ·de │ ·proced │ ură │ ·civil │ ă` |
| hotărârea definitivă și irevocabilă | 11 | ✓ | `hot │ ăr │ â │ rea │ ·definit │ ivă │ ·și │ ·ire │ voc │ abil │ ă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| fine-tuning-ul modelului | 6 | ✓ | `fine │ -t │ uning │ -ul │ ·model │ ului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| click pe butonul de login | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| upload-ul fișierului | 6 | ✓ | `upload │ -ul │ ·fi │ ș │ ier │ ului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 6 | ✓ | `release │ -ul │ ·de │ ·v │ iner │ i` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 2 | ✓ | `de │ ·asemenea` |
| în ceea ce privește | 6 | ✓ | `în │ ·ceea │ ·ce │ ·pr │ ive │ ște` |
| în conformitate cu | 4 | ✓ | `în │ ·conform │ itate │ ·cu` |
| pe de altă parte | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |
| în același timp | 4 | ✓ | `în │ ·acela │ și │ ·timp` |
| din ce în ce mai mult | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| cu toate acestea | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| în primul rând | 4 | ✓ | `în │ ·primul │ ·r │ ând` |
| la nivel național | 4 | ✓ | `la │ ·nivel │ ·na │ țional` |
| în cazul în care | 5 | ✓ | `în │ ·caz │ ul │ ·în │ ·care` |
| Monitorul Oficial al României | 6 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·Român │ iei` |
| Uniunea Europeană | 4 | ✓ | `Uni │ unea │ ·European │ ă` |
| Banca Națională a României | 7 | ✓ | `B │ anca │ ·Na │ țională │ ·a │ ·Român │ iei` |
| Curtea Constituțională | 4 | ✓ | `Cur │ tea │ ·Constitu │ țională` |
| în termen de 30 de zile | 9 | ✓ | `în │ ·term │ en │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| potrivit legii | 5 | ✓ | `pot │ riv │ it │ ·leg │ ii` |
| s-a dus într-o zi la București | 8 | ✓ | `s │ -a │ ·dus │ ·într │ -o │ ·zi │ ·la │ ·București` |
| De asemenea, s-a stabilit că nu e cazul. | 13 | ✓ | `De │ ·asemenea │ , │ ·s │ -a │ ·stabil │ it │ ·că │ ·nu │ ·e │ ·caz │ ul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 18 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·pr │ ive │ ște │ , │ ·n │ -am │ ·nim │ ic │ ·de │ ·ad │ ă │ ug │ at │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 13 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ -am │ ·sun │ at │ ·a │ ·dou │ a │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 15 | ✓ | `B │ anca │ ·Na │ țională │ ·a │ ·Român │ iei │ ·a │ ·men │ ținut │ ·rata │ ·dob │ ân │ zii │ .` |
| Copiii învață la școală despre istoria țării. | 15 | ✓ | `Cop │ iii │ ·în │ va │ ță │ ·la │ ·ș │ coal │ ă │ ·despre │ ·ist │ oria │ ·ță │ rii │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 20 | ✓ | `M │ â │ ine │ ·dim │ inea │ ță │ ·ple │ c │ ăm │ ·spre │ ·m │ unte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 16 | ✓ | `Le │ gea │ ·intr │ ă │ ·în │ ·v │ igo │ are │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·public │ are │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 18 | ✓ | `Nu │ ·ști │ u │ ·dacă │ ·o │ ·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiect │ ul │ ·până │ ·v │ iner │ i │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 19 | ✓ | `Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·dim │ ine │ țile │ ·a │ duc │ ·m │ ire │ asma │ ·stu │ ful │ ui │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 3 | ✓ | `intern │ ational │ ization` |
| doesn't | 3 | ✓ | `does │ n │ 't` |
| Tokenization splits text into pieces. | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 11 | ✓ | `Roman │ ian │ ·uses │ ·five │ ·letters │ ·with │ ·di │ ac │ rit │ ics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 5 | ✓ | `<div │ ·class │ =" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 13 | ✓ | `A │ ne │ xa │ ·nr │ . │ · │ 2 │ ··········· │ ·T │ abel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 10 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·două │ ·r │ ând │ uri` |
| Mulțumesc! 😊 | 9 | ✓ | `M │ ul │ ț │ umes │ c │ ! │ ·‹F0›‹9F› │ ‹98› │ ‹8A›` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 11 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ ime │ le │ »` |
