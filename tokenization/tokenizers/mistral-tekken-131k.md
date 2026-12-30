# mistral-tekken-131k

Family: Multilingual · vocabulary `131,072` · **793** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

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

## Clitics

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
