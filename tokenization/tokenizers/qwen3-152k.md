# qwen3-152k

Family: Multilingual · vocabulary `151,669` · **883** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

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

## Clitics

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
| M-aș duce mâine. | 8 | ✓ | `M │ -a │ ș │ ·du │ ce │ ·mâ │ ine │ .` |
| I-am dat cartea. | 6 | ✓ | `I │ -am │ ·dat │ ·cart │ ea │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 9 | ✓ | `Ș │ ti │ in │ ț │ a │ ·și │ · │ ț │ ara` |
| Ştiinţa şi ţara | 9 | ✓ | `Ş │ ti │ in │ ţ │ a │ ·şi │ ·‹C5› │ ‹A3› │ ara` |
| Stiinta si tara | 6 | ✓ | `St │ i │ inta │ ·si │ ·t │ ara` |
| ȘTIINȚA ȘI ȚARA | 11 | ✓ | `Ș │ TI │ IN │ Ț │ A │ · │ Ș │ I │ · │ Ț │ ARA` |
| fată față | 5 | ✓ | `fat │ ă │ ·fa │ ț │ ă` |
| pește peste | 5 | ✓ | `pe │ ș │ te │ ·p │ este` |
| mână mana | 4 | ✓ | `m │ ân │ ă │ ·mana` |
| rău rau | 5 | ✓ | `r │ ă │ u │ ·r │ au` |
| Țepeș | 4 | ✓ | `Ț │ e │ pe │ ș` |
| Ţepeş | 4 | ✓ | `Ţ │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 5 | ✓ | `Ș │ te │ fan │ ·cel │ ·Mare` |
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
| 12.345,67 lei | 10 | ✓ | `1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| 1 decembrie 1918 | 9 | ✓ | `1 │ ·dec │ emb │ rie │ · │ 1 │ 9 │ 1 │ 8` |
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
| Monitorul Oficial al României, Partea I | 13 | ✓ | `Monitor │ ul │ ·Of │ icial │ ·al │ ·Rom │ â │ nie │ i │ , │ ·Part │ ea │ ·I` |
| în termen de 30 de zile lucrătoare | 15 | ✓ | `î │ n │ ·term │ en │ ·de │ · │ 3 │ 0 │ ·de │ ·z │ ile │ ·lucr │ ă │ to │ are` |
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
| SELECT * FROM users WHERE id = 42; | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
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
