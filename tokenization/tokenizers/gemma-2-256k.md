# gemma-2-256k

Family: Multilingual · vocabulary `256,000` · **2166** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 1 | ✓ | `pentru` |
| România | 2 | ✓ | `Rom │ ânia` |
| București | 3 | ✓ | `Buc │ ure │ ști` |
| guvernul | 3 | ✓ | `gu │ vern │ ul` |
| oamenii | 3 | ✓ | `o │ amen │ ii` |
| frumoasă | 3 | ✓ | `fr │ umo │ asă` |
| întotdeauna | 3 | ✓ | `înt │ ot │ deauna` |
| calculator | 1 | ✓ | `calculator` |
| dezvoltare | 3 | ✓ | `dez │ vol │ tare` |
| învățământ | 4 | ✓ | `î │ nv │ ăț │ ământ` |
| sănătate | 3 | ✓ | `s │ ăn │ ătate` |
| mulțumesc | 3 | ✓ | `mul │ ț │ umesc` |
| țară | 2 | ✓ | `ț │ ară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `constitu │ țional │ itate` |
| neconstituționalitatea | 4 | ✓ | `ne │ constitu │ țional │ itatea` |
| responsabilitatea | 3 | ✓ | `respons │ abilit │ atea` |
| internaționalizare | 3 | ✓ | `interna │ țional │ izare` |
| antiinflaționist | 4 | ✓ | `anti │ infla │ țion │ ist` |
| binecuvântare | 4 | ✓ | `bin │ ecu │ vânt │ are` |
| nemaipomenit | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| dezinformare | 4 | ✓ | `de │ zin │ forma │ re` |
| autodeterminare | 3 | ✓ | `auto │ determin │ are` |
| electroalimentare | 3 | ✓ | `electro │ alimenta │ re` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 7 | ✓ | `cas │ ă │ ·casa │ ·case │ i │ ·case │ lor` |
| copil copilul copilului copiilor | 8 | ✓ | `cop │ il │ ·copil │ ul │ ·copil │ ului │ ·copi │ ilor` |
| frumos frumoasă frumoși frumoaselor | 9 | ✓ | `fr │ umos │ ·frumo │ asă │ ·frumo │ și │ ·frumo │ ase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 11 | ✓ | `lu │ cre │ z │ ·lucr │ ăm │ ·luc │ ra │ ser │ ăm │ ·lucr │ ând` |
| știu știm știuserăm știind | 9 | ✓ | `ști │ u │ ·ș │ tim │ ·ști │ user │ ăm │ ·ști │ ind` |
| hotărăsc hotărâm hotărâserăm hotărând | 14 | ✓ | `hot │ ără │ sc │ ·hot │ ăr │ âm │ ·hot │ ăr │ â │ ser │ ăm │ ·hot │ ăr │ ând` |
| țară țara țării țărilor | 8 | ✓ | `ț │ ară │ ·ț │ ara │ ·ț │ ării │ ·ț │ ărilor` |
| pădure pădurea pădurii pădurilor | 12 | ✓ | `pă │ dure │ ·pă │ dure │ a │ ·pă │ du │ rii │ ·pă │ du │ ri │ lor` |

## Clitics: basics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 7 | ✓ | `S │ - │ a │ ·dus │ ·ac │ asă │ .` |
| L-am văzut ieri. | 7 | ✓ | `L │ - │ am │ ·vă │ zut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 7 | ✓ | `Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 9 | ✓ | `Î │ ntr │ - │ o │ ·zi │ ·de │ ·var │ ă │ .` |
| N-am timp acum. | 6 | ✓ | `N │ - │ am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 7 | ✓ | `Să │ - │ și │ ·ia │ ·ha │ ina │ .` |
| Spune-mi-o! | 7 | ✓ | `Sp │ une │ - │ mi │ - │ o │ !` |
| Dându-i-le, a plecat. | 11 | ✓ | `D │ ându │ - │ i │ - │ le │ , │ ·a │ ·ple │ cat │ .` |
| Ce-ai făcut? | 5 | ✓ | `Ce │ - │ ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 7 | ✓ | `Din │ tr │ - │ un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 8 | ✓ | `M │ - │ a │ ș │ ·duce │ ·mâ │ ine │ .` |
| I-am dat cartea. | 7 | ✓ | `I │ - │ am │ ·dat │ ·carte │ a │ .` |

## Clitics: pronoun + perfect auxiliary (m-a, l-au, și-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-a sunat aseară. | 8 | ✓ | `M │ - │ a │ ·sun │ at │ ·ase │ ară │ .` |
| Te-a căutat cineva. | 8 | ✓ | `Te │ - │ a │ ·că │ utat │ ·cine │ va │ .` |
| L-au prins pe hoț. | 8 | ✓ | `L │ - │ au │ ·prins │ ·pe │ ·ho │ ț │ .` |
| I-au scris o scrisoare. | 9 | ✓ | `I │ - │ au │ ·scris │ ·o │ ·sc │ riso │ are │ .` |
| Ne-a invitat la masă. | 9 | ✓ | `Ne │ - │ a │ ·inv │ itat │ ·la │ ·mas │ ă │ .` |
| V-a plăcut filmul? | 8 | ✓ | `V │ - │ a │ ·plă │ cut │ ·film │ ul │ ?` |
| Le-am spus adevărul. | 7 | ✓ | `Le │ - │ am │ ·spus │ ·adev │ ărul │ .` |
| Ți-am adus ceva. | 8 | ✓ | `Ț │ i │ - │ am │ ·ad │ us │ ·ceva │ .` |
| Mi-ai promis. | 5 | ✓ | `Mi │ - │ ai │ ·promis │ .` |
| S-au întâlnit la gară. | 10 | ✓ | `S │ - │ au │ ·întâ │ ln │ it │ ·la │ ·gar │ ă │ .` |
| Și-a cumpărat o mașină. | 9 | ✓ | `Și │ - │ a │ ·cump │ ărat │ ·o │ ·maș │ ină │ .` |
| Și-au luat rămas-bun. | 9 | ✓ | `Și │ - │ au │ ·luat │ ·ră │ mas │ - │ bun │ .` |
| V-ați gândit bine? | 8 | ✓ | `V │ - │ a │ ți │ ·gând │ it │ ·bine │ ?` |
| Ne-ați ajutat mult. | 8 | ✓ | `Ne │ - │ a │ ți │ ·aj │ utat │ ·mult │ .` |
| L-ați văzut? | 7 | ✓ | `L │ - │ a │ ți │ ·vă │ zut │ ?` |
| M-ați înțeles? | 8 | ✓ | `M │ - │ a │ ți │ ·în │ ț │ eles │ ?` |

## Clitics: two pronouns (mi-l, ți-o, mi l-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Mi-l dai și mie? | 7 | ✓ | `Mi │ - │ l │ ·dai │ ·și │ ·mie │ ?` |
| Ți-o dau mâine. | 8 | ✓ | `Ț │ i │ - │ o │ ·dau │ ·mâ │ ine │ .` |
| I-l trimit azi. | 7 | ✓ | `I │ - │ l │ ·tri │ mit │ ·azi │ .` |
| Ni-l prezintă directorul. | 8 | ✓ | `Ni │ - │ l │ ·prez │ intă │ ·director │ ul │ .` |
| Vi-l recomand. | 5 | ✓ | `Vi │ - │ l │ ·recomand │ .` |
| Li-l arăt eu. | 7 | ✓ | `Li │ - │ l │ ·ar │ ăt │ ·eu │ .` |
| Mi-i aduce fratele. | 8 | ✓ | `Mi │ - │ i │ ·adu │ ce │ ·fr │ atele │ .` |
| Ți-le dau înapoi. | 8 | ✓ | `Ț │ i │ - │ le │ ·dau │ ·îna │ poi │ .` |
| Mi l-a dat ieri. | 7 | ✓ | `Mi │ ·l │ - │ a │ ·dat │ ·ieri │ .` |
| Ți l-am trimis. | 8 | ✓ | `Ț │ i │ ·l │ - │ am │ ·tri │ mis │ .` |
| Nu ți le-am dat. | 8 | ✓ | `Nu │ · │ ți │ ·le │ - │ am │ ·dat │ .` |
| Și l-a asumat. | 7 | ✓ | `Și │ ·l │ - │ a │ ·as │ umat │ .` |
| Să mi-l dai. | 6 | ✓ | `Să │ ·mi │ - │ l │ ·dai │ .` |
| Nu mi-o mai cere. | 7 | ✓ | `Nu │ ·mi │ - │ o │ ·mai │ ·cere │ .` |

## Clitics: negation (n-am, nu-i, nu-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| N-am înțeles. | 7 | ✓ | `N │ - │ am │ ·în │ ț │ eles │ .` |
| N-a venit nimeni. | 7 | ✓ | `N │ - │ a │ ·venit │ ·n │ imeni │ .` |
| N-au plecat încă. | 7 | ✓ | `N │ - │ au │ ·ple │ cat │ ·încă │ .` |
| N-ai dreptate. | 6 | ✓ | `N │ - │ ai │ ·drept │ ate │ .` |
| N-ați auzit? | 7 | ✓ | `N │ - │ a │ ți │ ·au │ zit │ ?` |
| N-aș zice asta. | 8 | ✓ | `N │ - │ a │ ș │ ·z │ ice │ ·asta │ .` |
| N-o cunosc. | 6 | ✓ | `N │ - │ o │ ·cunos │ c │ .` |
| N-are rost. | 5 | ✓ | `N │ - │ are │ ·rost │ .` |
| Nu-i nimic. | 5 | ✓ | `Nu │ - │ i │ ·nimic │ .` |
| Nu-l mai văd. | 7 | ✓ | `Nu │ - │ l │ ·mai │ ·vă │ d │ .` |
| Nu-mi place. | 5 | ✓ | `Nu │ - │ mi │ ·place │ .` |
| Nu-ți face griji. | 7 | ✓ | `Nu │ - │ ți │ ·face │ ·gri │ ji │ .` |
| Nu-s acasă. | 6 | ✓ | `Nu │ - │ s │ ·ac │ asă │ .` |
| N-o să meargă. | 8 | ✓ | `N │ - │ o │ ·să │ ·me │ arg │ ă │ .` |

## Clitics: conditional, future, subjunctive (m-aș, s-ar, să-l, s-o)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| M-aș bucura. | 7 | ✓ | `M │ - │ a │ ș │ ·bu │ cura │ .` |
| L-aș întreba. | 7 | ✓ | `L │ - │ a │ ș │ ·între │ ba │ .` |
| S-ar putea. | 5 | ✓ | `S │ - │ ar │ ·putea │ .` |
| I-ar plăcea. | 6 | ✓ | `I │ - │ ar │ ·plă │ cea │ .` |
| Ne-am duce dacă am putea. | 8 | ✓ | `Ne │ - │ am │ ·duce │ ·dacă │ ·am │ ·putea │ .` |
| V-ați supăra? | 8 | ✓ | `V │ - │ a │ ți │ ·sup │ ă │ ra │ ?` |
| Să-mi spui tot. | 7 | ✓ | `Să │ - │ mi │ ·sp │ ui │ ·tot │ .` |
| Să-ți fie de bine. | 7 | ✓ | `Să │ - │ ți │ ·fie │ ·de │ ·bine │ .` |
| Să-i spunem. | 6 | ✓ | `Să │ - │ i │ ·spune │ m │ .` |
| Să-l chemăm. | 6 | ✓ | `Să │ - │ l │ ·chem │ ăm │ .` |
| Să-și facă temele. | 8 | ✓ | `Să │ - │ și │ ·fac │ ă │ ·te │ mele │ .` |
| O să-l sun. | 6 | ✓ | `O │ ·să │ - │ l │ ·sun │ .` |
| Am să-ți scriu. | 7 | ✓ | `Am │ ·să │ - │ ți │ ·scri │ u │ .` |
| Hai s-o facem! | 7 | ✓ | `Hai │ ·s │ - │ o │ ·face │ m │ !` |
| Ar fi bine s-o știi. | 9 | ✓ | `Ar │ ·fi │ ·bine │ ·s │ - │ o │ ·ști │ i │ .` |

## Clitics: prepositions and articles (într-un, de-a, pe-un)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Într-un an. | 6 | ✓ | `Î │ ntr │ - │ un │ ·an │ .` |
| Dintr-o dată. | 6 | ✓ | `Din │ tr │ - │ o │ ·dată │ .` |
| Printr-un miracol. | 7 | ✓ | `Prin │ tr │ - │ un │ ·mira │ col │ .` |
| Printr-o fereastră. | 9 | ✓ | `Prin │ tr │ - │ o │ ·fer │ ea │ str │ ă │ .` |
| Dintr-un motiv. | 6 | ✓ | `Din │ tr │ - │ un │ ·motiv │ .` |
| De-a lungul râului. | 8 | ✓ | `De │ - │ a │ ·lung │ ul │ ·râ │ ului │ .` |
| Pe-a doua zi. | 6 | ✓ | `Pe │ - │ a │ ·doua │ ·zi │ .` |
| De-a dreptul. | 6 | ✓ | `De │ - │ a │ ·drept │ ul │ .` |
| De-un an. | 5 | ✓ | `De │ - │ un │ ·an │ .` |
| Pe-un drum lung. | 6 | ✓ | `Pe │ - │ un │ ·drum │ ·lung │ .` |
| Câte-o dată. | 6 | ✓ | `C │ âte │ - │ o │ ·dată │ .` |
| Într-însul. | 7 | ✓ | `Î │ ntr │ - │ î │ ns │ ul │ .` |
| La-nceput a fost cuvântul. | 10 | ✓ | `La │ - │ nce │ put │ ·a │ ·fost │ ·cu │ vânt │ ul │ .` |

## Clitics after the verb: imperative, gerund, infinitive (dă-mi-l, dându-și, a-l)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Spune-mi adevărul! | 7 | ✓ | `Sp │ une │ - │ mi │ ·adev │ ărul │ !` |
| Dă-mi-l! | 7 | ✓ | `D │ ă │ - │ mi │ - │ l │ !` |
| Adu-mi-o aici. | 8 | ✓ | `A │ du │ - │ mi │ - │ o │ ·aici │ .` |
| Du-te acasă! | 6 | ✓ | `Du │ - │ te │ ·ac │ asă │ !` |
| Uită-te la mine. | 7 | ✓ | `U │ ită │ - │ te │ ·la │ ·mine │ .` |
| Ia-l cu tine. | 6 | ✓ | `Ia │ - │ l │ ·cu │ ·tine │ .` |
| Lasă-mă în pace. | 7 | ✓ | `Las │ ă │ - │ mă │ ·în │ ·pace │ .` |
| Fă-o acum. | 6 | ✓ | `F │ ă │ - │ o │ ·acum │ .` |
| Spuneți-mi! | 6 | ✓ | `Sp │ une │ ți │ - │ mi │ !` |
| Dați-mi-le! | 7 | ✓ | `Da │ ți │ - │ mi │ - │ le │ !` |
| Zi-i ce vrei. | 7 | ✓ | `Zi │ - │ i │ ·ce │ ·v │ rei │ .` |
| Las-o baltă. | 6 | ✓ | `Las │ - │ o │ ·bal │ tă │ .` |
| Ajută-ne! | 6 | ✓ | `A │ jut │ ă │ - │ ne │ !` |
| Întoarce-te! | 7 | ✓ | `Î │ nto │ ar │ ce │ - │ te │ !` |
| Gândește-te bine. | 8 | ✓ | `G │ â │ nde │ ște │ - │ te │ ·bine │ .` |
| Spunându-mi asta, a plecat. | 11 | ✓ | `Sp │ un │ ându │ - │ mi │ ·asta │ , │ ·a │ ·ple │ cat │ .` |
| Făcându-se seară. | 9 | ✓ | `F │ ă │ c │ ându │ - │ se │ ·sear │ ă │ .` |
| Dându-și seama de greșeală. | 11 | ✓ | `D │ ându │ - │ și │ ·sea │ ma │ ·de │ ·gre │ șe │ ală │ .` |
| Fără a-l întreba. | 8 | ✓ | `F │ ără │ ·a │ - │ l │ ·între │ ba │ .` |
| Înainte de a-și da seama. | 11 | ✓ | `Î │ na │ inte │ ·de │ ·a │ - │ și │ ·da │ ·sea │ ma │ .` |

## Clitics: literary inversion and possessive dative (văzutu-l-am, inima-mi)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Dusu-s-a. | 7 | ✓ | `D │ usu │ - │ s │ - │ a │ .` |
| Văzutu-l-am. | 9 | ✓ | `V │ ă │ z │ utu │ - │ l │ - │ am │ .` |
| Fost-a odată ca niciodată. | 10 | ✓ | `F │ ost │ - │ a │ ·od │ ată │ ·ca │ ·nicio │ dată │ .` |
| Inima-mi bate. | 6 | ✓ | `In │ ima │ - │ mi │ ·bate │ .` |
| Mama-ți spune. | 5 | ✓ | `Mama │ - │ ți │ ·spune │ .` |
| Casa-i mare. | 5 | ✓ | `Casa │ - │ i │ ·mare │ .` |
| Uite-l! | 5 | ✓ | `U │ ite │ - │ l │ !` |
| Iată-l! | 5 | ✓ | `I │ ată │ - │ l │ !` |
| Iat-o! | 5 | ✓ | `I │ at │ - │ o │ !` |
| Adu-ți aminte. | 7 | ✓ | `A │ du │ - │ ți │ ·amin │ te │ .` |

## Clitics: colloquial elision (c-am, de-aia, mi-e, care-i)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| C-am zis eu. | 6 | ✓ | `C │ - │ am │ ·zis │ ·eu │ .` |
| C-o să plouă. | 8 | ✓ | `C │ - │ o │ ·să │ ·pl │ ou │ ă │ .` |
| Că-i frig. | 6 | ✓ | `C │ ă │ - │ i │ ·frig │ .` |
| De-aia am venit. | 6 | ✓ | `De │ - │ aia │ ·am │ ·venit │ .` |
| D-aia. | 4 | ✓ | `D │ - │ aia │ .` |
| De-acum înainte. | 5 | ✓ | `De │ - │ acum │ ·înainte │ .` |
| Pe-acolo. | 5 | ✓ | `Pe │ - │ a │ colo │ .` |
| P-aici. | 5 | ✓ | `P │ - │ a │ ici │ .` |
| Ca-n povești. | 6 | ✓ | `Ca │ - │ n │ ·pove │ ști │ .` |
| Pân-acum. | 5 | ✓ | `P │ ân │ - │ acum │ .` |
| Mi-e foame. | 6 | ✓ | `Mi │ - │ e │ ·fo │ ame │ .` |
| Ți-e dor de casă? | 9 | ✓ | `Ț │ i │ - │ e │ ·dor │ ·de │ ·cas │ ă │ ?` |
| Care-i problema? | 5 | ✓ | `Care │ - │ i │ ·problema │ ?` |
| Ce-i asta? | 5 | ✓ | `Ce │ - │ i │ ·asta │ ?` |
| Cine-a fost? | 5 | ✓ | `Cine │ - │ a │ ·fost │ ?` |
| Unde-ai fost? | 6 | ✓ | `U │ nde │ - │ ai │ ·fost │ ?` |
| Cum ți-a mers? | 7 | ✓ | `Cum │ · │ ți │ - │ a │ ·mers │ ?` |
| Când l-ai văzut? | 8 | ✓ | `C │ ând │ ·l │ - │ ai │ ·vă │ zut │ ?` |
| Mi-s dragi. | 6 | ✓ | `Mi │ - │ s │ ·drag │ i │ .` |
| Nu-i așa? | 5 | ✓ | `Nu │ - │ i │ ·așa │ ?` |

## Clitics: capitals, missing diacritics, dash and apostrophe variants

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-A DUS ACASĂ. | 9 | ✓ | `S │ - │ A │ ·D │ US │ ·AC │ AS │ Ă │ .` |
| ÎNTR-O ZI. | 8 | ✓ | `Î │ N │ TR │ - │ O │ ·Z │ I │ .` |
| s-a dus. | 5 | ✓ | `s │ - │ a │ ·dus │ .` |
| Sa-mi spui. | 6 | ✓ | `Sa │ - │ mi │ ·sp │ ui │ .` |
| Si-a luat haina. | 7 | ✓ | `Si │ - │ a │ ·luat │ ·ha │ ina │ .` |
| Intr-o zi. | 5 | ✓ | `Intr │ - │ o │ ·zi │ .` |
| Da-mi-l! | 6 | ✓ | `Da │ - │ mi │ - │ l │ !` |
| Dandu-i-le. | 7 | ✓ | `D │ andu │ - │ i │ - │ le │ .` |
| Sa-si ia haina. | 7 | ✓ | `Sa │ - │ si │ ·ia │ ·ha │ ina │ .` |
| S–a dus. | 5 | ✓ | `S │ – │ a │ ·dus │ .` |
| S‑a dus. | 5 | ✓ | `S │ ‑ │ a │ ·dus │ .` |
| S - a dus. | 5 | ✓ | `S │ ·- │ ·a │ ·dus │ .` |
| Sa dus acasă. | 5 | ✓ | `Sa │ ·dus │ ·ac │ asă │ .` |
| S'a dus. | 5 | ✓ | `S │ ' │ a │ ·dus │ .` |
| Într'o zi. | 6 | ✓ | `Î │ ntr │ ' │ o │ ·zi │ .` |

## Clitic or not: same letters, different words (ia / i-a, sa / s-a)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ia cartea. I-a dat cartea. | 11 | ✓ | `Ia │ ·carte │ a │ . │ ·I │ - │ a │ ·dat │ ·carte │ a │ .` |
| Casa sa. S-a dus acasă. | 10 | ✓ | `Casa │ ·sa │ . │ ·S │ - │ a │ ·dus │ ·ac │ asă │ .` |
| Merg la mare. L-a văzut. | 11 | ✓ | `Mer │ g │ ·la │ ·mare │ . │ ·L │ - │ a │ ·vă │ zut │ .` |
| Mama. M-am dus. | 7 | ✓ | `Mama │ . │ ·M │ - │ am │ ·dus │ .` |
| Nea Ion. Ne-a sunat. | 9 | ✓ | `Nea │ ·Ion │ . │ ·Ne │ - │ a │ ·sun │ at │ .` |
| Vă rog. V-a sunat cineva. | 12 | ✓ | `V │ ă │ ·rog │ . │ ·V │ - │ a │ ·sun │ at │ ·cine │ va │ .` |
| Sau poate. S-au dus. | 8 | ✓ | `Sau │ ·poate │ . │ ·S │ - │ au │ ·dus │ .` |
| Ceai. Ce-ai făcut? | 9 | ✓ | `C │ ea │ i │ . │ ·Ce │ - │ ai │ ·făcut │ ?` |
| Mai vino. M-ai uitat? | 9 | ✓ | `Mai │ ·vino │ . │ ·M │ - │ ai │ ·uit │ at │ ?` |

## Hyphenated words that are not clitics (nord-est, prim-ministru)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| nord-est | 3 | ✓ | `nord │ - │ est` |
| Cluj-Napoca | 5 | ✓ | `Clu │ j │ - │ Na │ poca` |
| a II-a oară | 6 | ✓ | `a │ ·II │ - │ a │ ·o │ ară` |
| prim-ministru | 4 | ✓ | `prim │ - │ minist │ ru` |
| după-amiază | 5 | ✓ | `dup │ ă │ - │ amia │ ză` |
| bună-dimineața | 6 | ✓ | `bun │ ă │ - │ dimin │ ea │ ța` |
| floarea-soarelui | 6 | ✓ | `flo │ area │ - │ so │ are │ lui` |
| e-mail | 3 | ✓ | `e │ - │ mail` |
| ex-ministru | 4 | ✓ | `ex │ - │ minist │ ru` |
| Coca-Cola | 3 | ✓ | `Coca │ - │ Cola` |
| rămas-bun | 4 | ✓ | `ră │ mas │ - │ bun` |
| câine-lup | 4 | ✓ | `câ │ ine │ - │ lup` |
| sud-vest | 3 | ✓ | `sud │ - │ vest` |
| anti-COVID | 3 | ✓ | `anti │ - │ COVID` |
| la-la-la | 5 | ✓ | `la │ - │ la │ - │ la` |

## Clitic-dense sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Nu mi-a spus nimeni că s-a mutat într-un alt oraș. | 18 | ✓ | `Nu │ ·mi │ - │ a │ ·spus │ ·n │ imeni │ ·că │ ·s │ - │ a │ ·mutat │ ·într │ - │ un │ ·alt │ ·oraș │ .` |
| Dacă l-aș fi știut, i-aș fi spus să nu se ducă. | 21 | ✓ | `Dacă │ ·l │ - │ a │ ș │ ·fi │ ·ști │ ut │ , │ ·i │ - │ a │ ș │ ·fi │ ·spus │ ·să │ ·nu │ ·se │ ·du │ că │ .` |
| Mi-a zis c-o să mi-l aducă mâine, dar n-a mai venit. | 24 | ✓ | `Mi │ - │ a │ ·zis │ ·c │ - │ o │ ·să │ ·mi │ - │ l │ ·a │ duc │ ă │ ·mâ │ ine │ , │ ·dar │ ·n │ - │ a │ ·mai │ ·venit │ .` |
| Dându-și seama că n-are timp, s-a grăbit să-i scrie. | 23 | ✓ | `D │ ându │ - │ și │ ·sea │ ma │ ·că │ ·n │ - │ are │ ·timp │ , │ ·s │ - │ a │ ·gră │ bit │ ·să │ - │ i │ ·scri │ e │ .` |
| Spune-mi ce-ai făcut și nu-ți mai face griji. | 17 | ✓ | `Sp │ une │ - │ mi │ ·ce │ - │ ai │ ·făcut │ ·și │ ·nu │ - │ ți │ ·mai │ ·face │ ·gri │ ji │ .` |
| De-a lungul anilor, și-au construit singuri casa. | 16 | ✓ | `De │ - │ a │ ·lung │ ul │ ·an │ ilor │ , │ ·și │ - │ au │ ·construit │ ·sing │ uri │ ·casa │ .` |
| Te-am căutat peste tot, dar n-am reușit să te găsesc. | 20 | ✓ | `Te │ - │ am │ ·că │ utat │ ·peste │ ·tot │ , │ ·dar │ ·n │ - │ am │ ·reu │ șit │ ·să │ ·te │ ·gă │ ses │ c │ .` |
| Ia-l de mână și du-l acasă, că s-a făcut târziu. | 22 | ✓ | `Ia │ - │ l │ ·de │ ·m │ ână │ ·și │ ·du │ - │ l │ ·ac │ asă │ , │ ·că │ ·s │ - │ a │ ·făcut │ ·t │ âr │ ziu │ .` |
| Nu știu dacă mi-ar plăcea să mă mut într-o țară străină. | 20 | ✓ | `Nu │ ·ști │ u │ ·dacă │ ·mi │ - │ ar │ ·plă │ cea │ ·să │ ·mă │ ·mut │ ·într │ - │ o │ ·ț │ ară │ ·stră │ ină │ .` |
| Ți-am spus de o mie de ori: nu-l mai lăsa să-și facă de cap. | 25 | ✓ | `Ț │ i │ - │ am │ ·spus │ ·de │ ·o │ ·mie │ ·de │ ·ori │ : │ ·nu │ - │ l │ ·mai │ ·lă │ sa │ ·să │ - │ și │ ·fac │ ă │ ·de │ ·cap │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 6 | ✓ | `Ș │ tiin │ ța │ ·și │ ·ț │ ara` |
| Ştiinţa şi ţara | 6 | ✓ | `Ş │ tiin │ ţa │ ·şi │ ·ţ │ ara` |
| Stiinta si tara | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 10 | ✓ | `Ș │ TI │ IN │ Ț │ A │ ·Ș │ I │ · │ Ț │ ARA` |
| fată față | 3 | ✓ | `fat │ ă │ ·față` |
| pește peste | 3 | ✓ | `pe │ ște │ ·peste` |
| mână mana | 3 | ✓ | `m │ ână │ ·mana` |
| rău rau | 3 | ✓ | `ră │ u │ ·rau` |
| Țepeș | 4 | ✓ | `Ț │ e │ pe │ ș` |
| Ţepeş | 4 | ✓ | `Ţ │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 4 | ✓ | `Ș │ tefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 5 | ✓ | `Mi │ hai │ ·E │ mines │ cu` |
| Cluj-Napoca | 5 | ✓ | `Clu │ j │ - │ Na │ poca` |
| Bistrița-Năsăud | 9 | ✓ | `B │ ist │ ri │ ța │ - │ N │ ă │ să │ ud` |
| Târgu Mureș | 5 | ✓ | `T │ âr │ gu │ ·Mure │ ș` |
| Dunărea | 3 | ✓ | `Dun │ ă │ rea` |
| Munții Făgăraș | 8 | ✓ | `Mun │ ții │ ·F │ ă │ g │ ă │ ra │ ș` |
| Iași | 2 | ✓ | `Ia │ și` |
| Timișoara | 4 | ✓ | `T │ imi │ ș │ oara` |
| Constanța | 3 | ✓ | `Const │ an │ ța` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| 1 decembrie 1918 | 7 | ✓ | `1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| ora 07:42 | 7 | ✓ | `ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| 3,5% | 4 | ✓ | `3 │ , │ 5 │ %` |
| 2026-12-30 | 10 | ✓ | `2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| 1.000.000 | 9 | ✓ | `1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| a XX-a | 4 | ✓ | `a │ ·XX │ - │ a` |
| Anul 2026 | 7 | ✓ | `An │ ul │ · │ 2 │ 0 │ 2 │ 6` |
| tel. 0721 000 000 | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 12 | ✓ | `OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 9 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·României │ , │ ·Par │ tea │ ·I` |
| în termen de 30 de zile lucrătoare | 11 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·luc │ ră │ toare` |
| Codul de procedură civilă | 7 | ✓ | `Cod │ ul │ ·de │ ·proced │ ură │ ·civil │ ă` |
| hotărârea definitivă și irevocabilă | 11 | ✓ | `hot │ ăr │ â │ rea │ ·definiti │ vă │ ·și │ ·ire │ voca │ bil │ ă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 6 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·staging │ .` |
| fine-tuning-ul modelului | 7 | ✓ | `fine │ - │ tuning │ - │ ul │ ·model │ ului` |
| un meeting cu stakeholderii | 5 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ ii` |
| click pe butonul de login | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| upload-ul fișierului | 7 | ✓ | `upload │ - │ ul │ ·fi │ ș │ ier │ ului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 6 | ✓ | `release │ - │ ul │ ·de │ ·v │ ineri` |

## Multi-word expressions (de asemenea, în ceea ce privește)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| de asemenea | 2 | ✓ | `de │ ·asemenea` |
| în ceea ce privește | 5 | ✓ | `în │ ·ceea │ ·ce │ ·prive │ ște` |
| în conformitate cu | 4 | ✓ | `în │ ·conform │ itate │ ·cu` |
| pe de altă parte | 5 | ✓ | `pe │ ·de │ ·alt │ ă │ ·parte` |
| în același timp | 4 | ✓ | `în │ ·acela │ și │ ·timp` |
| din ce în ce mai mult | 6 | ✓ | `din │ ·ce │ ·în │ ·ce │ ·mai │ ·mult` |
| cu toate acestea | 3 | ✓ | `cu │ ·toate │ ·acestea` |
| în primul rând | 3 | ✓ | `în │ ·primul │ ·rând` |
| la nivel național | 4 | ✓ | `la │ ·nivel │ ·na │ țional` |
| în cazul în care | 4 | ✓ | `în │ ·cazul │ ·în │ ·care` |
| Monitorul Oficial al României | 5 | ✓ | `Monitor │ ul │ ·Oficial │ ·al │ ·României` |
| Uniunea Europeană | 4 | ✓ | `Uni │ unea │ ·European │ ă` |
| Banca Națională a României | 6 | ✓ | `Ban │ ca │ ·Na │ țională │ ·a │ ·României` |
| Curtea Constituțională | 4 | ✓ | `Cur │ tea │ ·Constitu │ țională` |
| în termen de 30 de zile | 8 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile` |
| potrivit legii | 4 | ✓ | `pot │ rivit │ ·leg │ ii` |
| s-a dus într-o zi la București | 10 | ✓ | `s │ - │ a │ ·dus │ ·într │ - │ o │ ·zi │ ·la │ ·București` |
| De asemenea, s-a stabilit că nu e cazul. | 13 | ✓ | `De │ ·asemenea │ , │ ·s │ - │ a │ ·stab │ ilit │ ·că │ ·nu │ ·e │ ·cazul │ .` |
| În ceea ce mă privește, n-am nimic de adăugat. | 16 | ✓ | `În │ ·ceea │ ·ce │ ·mă │ ·prive │ ște │ , │ ·n │ - │ am │ ·nimic │ ·de │ ·ad │ ă │ ugat │ .` |
| Cu toate acestea, l-am sunat a doua zi. | 13 | ✓ | `Cu │ ·toate │ ·acestea │ , │ ·l │ - │ am │ ·sun │ at │ ·a │ ·doua │ ·zi │ .` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 14 | ✓ | `Ban │ ca │ ·Na │ țională │ ·a │ ·României │ ·a │ ·men │ ținut │ ·rata │ ·dob │ ân │ zii │ .` |
| Copiii învață la școală despre istoria țării. | 15 | ✓ | `Cop │ iii │ ·în │ va │ ță │ ·la │ ·ș │ coal │ ă │ ·despre │ ·ist │ oria │ ·ț │ ării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 20 | ✓ | `M │ â │ ine │ ·dimin │ ea │ ță │ ·ple │ c │ ăm │ ·spre │ ·m │ unte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 15 | ✓ | `Leg │ ea │ ·intr │ ă │ ·în │ ·vig │ oare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publica │ re │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 18 | ✓ | `Nu │ ·ști │ u │ ·dacă │ ·o │ ·să │ ·reu │ ș │ im │ ·să │ ·termin │ ăm │ ·proiect │ ul │ ·până │ ·v │ ineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 19 | ✓ | `Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·dim │ ine │ ț │ ile │ ·a │ duc │ ·mire │ asma │ ·stu │ ful │ ui │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 2 | ✓ | `international │ ization` |
| doesn't | 3 | ✓ | `doesn │ ' │ t` |
| Tokenization splits text into pieces. | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 10 | ✓ | `Roman │ ian │ ·uses │ ·five │ ·letters │ ·with │ ·di │ acri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 16 | ✓ | `def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 12 | ✓ | `A │ nex │ a │ ·nr │ . │ · │ 2 │ ············ │ Tabel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 9 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·două │ ·rând │ uri` |
| Mulțumesc! 😊 | 5 | ✓ | `Mul │ ț │ umesc │ ! │ ·😊` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 10 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ ghi │ lime │ le │ »` |
