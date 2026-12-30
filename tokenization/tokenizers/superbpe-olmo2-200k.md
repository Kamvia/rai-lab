# superbpe-olmo2-200k

Family: SuperBPE-EN · vocabulary `200,005` · **851** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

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

## Clitics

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
