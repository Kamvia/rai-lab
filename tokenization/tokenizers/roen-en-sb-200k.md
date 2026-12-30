# roen-en-sb-200k

Family: SuperBPE-EN · vocabulary `199,999` · **820** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 2 | ✓ | `pent │ ru` |
| România | 3 | ✓ | `Rom │ â │ nia` |
| București | 3 | ✓ | `Buc │ ure │ ști` |
| guvernul | 3 | ✓ | `gu │ vern │ ul` |
| oamenii | 3 | ✓ | `o │ amen │ ii` |
| frumoasă | 5 | ✓ | `f │ rum │ o │ as │ ă` |
| întotdeauna | 5 | ✓ | `î │ nt │ ot │ de │ auna` |
| calculator | 1 | ✓ | `calculator` |
| dezvoltare | 3 | ✓ | `dez │ volt │ are` |
| învățământ | 7 | ✓ | `î │ nv │ ă │ ț │ ă │ m │ ânt` |
| sănătate | 4 | ✓ | `s │ ăn │ ăt │ ate` |
| mulțumesc | 4 | ✓ | `mul │ ț │ um │ esc` |
| țară | 3 | ✓ | `ț │ ar │ ă` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 4 | ✓ | `constitu │ ț │ ional │ itate` |
| neconstituționalitatea | 5 | ✓ | `ne │ constitu │ ț │ ional │ itatea` |
| responsabilitatea | 3 | ✓ | `respons │ abilit │ atea` |
| internaționalizare | 6 | ✓ | `intern │ a │ ț │ ional │ iz │ are` |
| antiinflaționist | 6 | ✓ | `anti │ infl │ a │ ț │ ion │ ist` |
| binecuvântare | 5 | ✓ | `bine │ c │ uv │ ânt │ are` |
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
| lucrez lucrăm lucraserăm lucrând | 16 | ✓ | `lu │ cre │ z │ ·luc │ r │ ă │ m │ ·luc │ ras │ er │ ă │ m │ ·luc │ r │ â │ nd` |
| știu știm știuserăm știind | 15 | ✓ | `ști │ u │ · │ ș │ tim │ · │ ș │ t │ ius │ er │ ă │ m │ · │ ști │ ind` |
| hotărăsc hotărâm hotărâserăm hotărând | 18 | ✓ | `hot │ ăr │ ă │ sc │ ·hot │ ăr │ â │ m │ ·hot │ ăr │ â │ ser │ ă │ m │ ·hot │ ăr │ â │ nd` |
| țară țara țării țărilor | 15 | ✓ | `ț │ ar │ ă │ · │ ț │ ara │ · │ ț │ ă │ rii │ · │ ț │ ă │ ril │ or` |
| pădure pădurea pădurii pădurilor | 16 | ✓ | `p │ ă │ d │ ure │ ·p │ ă │ d │ urea │ ·p │ ă │ dur │ ii │ ·p │ ă │ dur │ ilor` |

## Clitics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 8 | ✓ | `S │ -a │ ·d │ us │ ·ac │ as │ ă │ .` |
| L-am văzut ieri. | 9 | ✓ | `L │ -am │ ·v │ ă │ z │ ut │ · │ ieri │ .` |
| Nu mi-a spus nimic. | 8 | ✓ | `Nu │ ·mi │ -a │ ·sp │ us │ ·nim │ ic │ .` |
| Într-o zi de vară. | 9 | ✓ | `Î │ nt │ r │ -o │ ·zi │ ·de │ ·var │ ă │ .` |
| N-am timp acum. | 7 | ✓ | `N │ -am │ ·tim │ p │ ·ac │ um │ .` |
| Să-și ia haina. | 8 | ✓ | `S │ ă │ - │ și │ ·ia │ ·h │ aina │ .` |
| Spune-mi-o! | 5 | ✓ | `Sp │ une │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 10 | ✓ | `D │ â │ nd │ u │ -i │ -le │ ,·a │ ·ple │ cat │ .` |
| Ce-ai făcut? | 7 | ✓ | `Ce │ - │ ai │ ·f │ ă │ cut │ ?` |
| Dintr-un oraș mic. | 7 | ✓ | `D │ intr │ -un │ ·ora │ ș │ ·mic │ .` |
| M-aș duce mâine. | 9 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·m │ â │ ine │ .` |
| I-am dat cartea. | 6 | ✓ | `I │ -am │ ·dat │ ·cart │ ea │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 9 | ✓ | `‹C8› │ ‹98› │ ti │ in │ ța │ ·și │ · │ ț │ ara` |
| Ştiinţa şi ţara | 10 | ✓ | `Ş │ ti │ in │ ţ │ a │ ·ş │ i │ ·‹C5› │ ‹A3› │ ara` |
| Stiinta si tara | 6 | ✓ | `St │ i │ inta │ ·si │ ·t │ ara` |
| ȘTIINȚA ȘI ȚARA | 12 | ✓ | `‹C8› │ ‹98› │ TI │ IN │ ‹C8› │ ‹9A› │ A │ ·Ș │ I │ ·‹C8› │ ‹9A› │ ARA` |
| fată față | 5 | ✓ | `fat │ ă │ ·fa │ ț │ ă` |
| pește peste | 5 | ✓ | `pe │ ș │ te │ ·pest │ e` |
| mână mana | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| rău rau | 4 | ✓ | `r │ ău │ ·ra │ u` |
| Țepeș | 5 | ✓ | `‹C8› │ ‹9A› │ e │ pe │ ș` |
| Ţepeş | 5 | ✓ | `‹C5› │ ‹A2› │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 5 | ✓ | `‹C8› │ ‹98› │ tefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 4 | ✓ | `Mih │ ai │ ·Em │ inescu` |
| Cluj-Napoca | 6 | ✓ | `C │ lu │ j │ -N │ ap │ oca` |
| Bistrița-Năsăud | 9 | ✓ | `B │ ist │ ri │ ța │ -N │ ă │ s │ ă │ ud` |
| Târgu Mureș | 5 | ✓ | `T │ âr │ gu │ ·Mure │ ș` |
| Dunărea | 2 | ✓ | `Dun │ ărea` |
| Munții Făgăraș | 9 | ✓ | `Mun │ ț │ ii │ ·F │ ă │ g │ ă │ ra │ ș` |
| Iași | 2 | ✓ | `Ia │ și` |
| Timișoara | 3 | ✓ | `Tim │ iș │ oara` |
| Constanța | 3 | ✓ | `Con │ stan │ ța` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 6 | ✓ | `12 │ . │ 345 │ , │ 67 │ ·lei` |
| 1 decembrie 1918 | 7 | ✓ | `1 │ ·dece │ mb │ rie │ · │ 191 │ 8` |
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
| Art. 5 alin. (2) lit. b) | 12 | ✓ | `Art │ . │ · │ 5 │ ·al │ in │ .·( │ 2 │ ) │ ·lit │ . │ ·b)` |
| OUG nr. 155/2024 | 9 | ✓ | `O │ UG │ ·nr │ . │ · │ 155 │ / │ 202 │ 4` |
| Monitorul Oficial al României, Partea I | 9 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·României │ ,·Part │ ea │ ·I` |
| în termen de 30 de zile lucrătoare | 15 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 30 │ ·de │ ·z │ ile │ ·luc │ r │ ă │ to │ are` |
| Codul de procedură civilă | 8 | ✓ | `Cod │ ul │ ·de │ ·proced │ ur │ ă │ ·civil │ ă` |
| hotărârea definitivă și irevocabilă | 12 | ✓ | `hot │ ăr │ â │ rea │ ·definit │ iv │ ă │ ·și │ ·ire │ voc │ abil │ ă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 8 | ✓ | `Am │ ·f │ ă │ cut │ ·deploy │ ·pe │ ·staging │ .` |
| fine-tuning-ul modelului | 5 | ✓ | `fine │ -tuning │ -ul │ ·model │ ului` |
| un meeting cu stakeholderii | 5 | ✓ | `un │ ·meeting │ ·cu │ ·stakeholder │ ii` |
| click pe butonul de login | 7 | ✓ | `click │ ·pe │ ·but │ on │ ul │ ·de │ ·login` |
| upload-ul fișierului | 6 | ✓ | `upload │ -ul │ ·fi │ ș │ ier │ ului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 6 | ✓ | `release │ -ul │ ·de │ ·v │ iner │ i` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 20 | ✓ | `B │ anca │ ·Na │ ț │ ional │ ă │ ·a │ ·României │ ·a │ ·men │ ț │ in │ ut │ ·r │ ata │ ·dob │ ân │ z │ ii │ .` |
| Copiii învață la școală despre istoria țării. | 20 | ✓ | `Cop │ iii │ ·în │ va │ ț │ ă │ ·la │ · │ ș │ coal │ ă │ ·des │ pre │ ·ist │ oria │ · │ ț │ ă │ rii │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 22 | ✓ | `M │ â │ ine │ ·dim │ inea │ ț │ ă │ ·ple │ c │ ă │ m │ ·sp │ re │ ·m │ unte │ ·cu │ ·tren │ ul │ ·de·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 17 | ✓ | `Le │ gea │ ·intr │ ă │ ·în │ ·vig │ o │ are │ ·la │ ·tre │ i │ ·z │ ile │ ·de·la │ ·public │ are │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 29 | ✓ | `Nu │ · │ ști │ u │ ·d │ ac │ ă │ ·o │ ·s │ ă │ ·re │ u │ ș │ im │ ·s │ ă │ ·termin │ ă │ m │ ·pro │ i │ ect │ ul │ ·p │ ân │ ă │ ·v │ iner │ i.` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 22 | ✓ | `Pe │ ·mal │ ur │ ile │ ·Dun │ ă │ rii │ , │ ·dim │ ine │ ț │ ile │ ·ad │ uc │ ·mire │ asma │ ·st │ u │ ful │ ui │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 2 | ✓ | `international │ ization` |
| doesn't | 1 | ✓ | `doesn't` |
| Tokenization splits text into pieces. | 6 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces.` |
| The quick brown fox jumps over the lazy dog. | 9 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 7 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacritics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 9 | ✓ | `def·get │ _user │ _name │ (user │ _id: │ ·int │ )·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 10 | ✓ | `for·( │ let │ ·i·= │ · │ 0 │ ;·i·< │ ·n │ ;·i │ ++) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 10 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 42 │ ;` |
| if err != nil { return err } | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 4 | ✓ | `<div │ ·class=" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 13 | ✓ | `A │ nex │ a │ ·nr │ . │ · │ 2 │ ············ │ T │ abel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 12 | ✓ | `→ │ Indent │ at │ ↵ │ → │ pe │ ·dou │ ă │ ·r │ â │ nd │ uri` |
| Mulțumesc! 😊 | 6 | ✓ | `Mul │ ț │ um │ esc │ ! │ ·😊` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| x² + y² = z² | 7 | ✓ | `x │ ² │ ·+·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 10 | ✓ | `„ │ c │ itat │ ”·– │ ·« │ gh │ il │ ime │ le │ »` |
