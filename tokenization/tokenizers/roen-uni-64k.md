# roen-uni-64k

Family: Unigram-byte · vocabulary `64,000` · **701** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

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

## Clitics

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
