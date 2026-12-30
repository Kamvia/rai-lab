# gemma-2-256k

Family: Multilingual · vocabulary `256,000` · **750** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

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

## Clitics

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
