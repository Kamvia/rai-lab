# roen-code-math-96k

Family: RO-EN-native · vocabulary `96,000` · **587** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `şi` |
| pentru | 1 | ✓ | `pentru` |
| România | 1 | ✓ | `România` |
| București | 1 | ✓ | `Bucureşti` |
| guvernul | 2 | ✓ | `guvern │ ul` |
| oamenii | 1 | ✓ | `oamenii` |
| frumoasă | 2 | ✓ | `frumo │ asă` |
| întotdeauna | 2 | ✓ | `înt │ otdeauna` |
| calculator | 2 | ✓ | `calcul │ ator` |
| dezvoltare | 2 | ✓ | `dezvol │ tare` |
| învățământ | 2 | ✓ | `învă │ ţământ` |
| sănătate | 3 | ✓ | `să │ n │ ătate` |
| mulțumesc | 2 | ✓ | `mul │ ţumesc` |
| țară | 1 | ✓ | `ţară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `cons │ titu │ ţionalitate` |
| neconstituționalitatea | 5 | ✓ | `nec │ ons │ titu │ ţional │ itatea` |
| responsabilitatea | 2 | ✓ | `respons │ abilitatea` |
| internaționalizare | 3 | ✓ | `intern │ aţion │ alizare` |
| antiinflaționist | 5 | ✓ | `anti │ in │ fl │ aţion │ ist` |
| binecuvântare | 3 | ✓ | `bin │ ecuv │ ântare` |
| nemaipomenit | 5 | ✓ | `n │ ema │ ip │ omen │ it` |
| dezinformare | 4 | ✓ | `de │ zin │ form │ are` |
| autodeterminare | 4 | ✓ | `aut │ ode │ termin │ are` |
| electroalimentare | 3 | ✓ | `elect │ ro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 5 | ✓ | `cop │ il │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frumo │ aselor` |
| lucrez lucrăm lucraserăm lucrând | 8 | ✓ | `luc │ rez │ ·lucrăm │ ·luc │ ras │ er │ ăm │ ·lucrând` |
| știu știm știuserăm știind | 7 | ✓ | `şti │ u │ ·ştim │ ·şti │ user │ ăm │ ·ştiind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| țară țara țării țărilor | 4 | ✓ | `ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| pădure pădurea pădurii pădurilor | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |

## Clitics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| N-am timp acum. | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 5 | ✓ | `Să │ -şi │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 5 | ✓ | `Dintr │ -un │ ·oraş │ ·mic │ .` |
| M-aș duce mâine. | 5 | ✓ | `M │ -aş │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 4 | ✓ | `Şti │ inţa │ ·şi │ ·ţara` |
| Ştiinţa şi ţara | 4 | ✓ | `Şti │ inţa │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 6 | ✓ | `ŞTI │ IN │ ŢA │ ·ŞI │ ·Ţ │ ARA` |
| fată față | 3 | ✓ | `f │ ată │ ·faţă` |
| pește peste | 2 | ✓ | `peşte │ ·peste` |
| mână mana | 3 | ✓ | `m │ ână │ ·mana` |
| rău rau | 2 | ✓ | `rău │ ·rau` |
| Țepeș | 3 | ✓ | `Ţ │ e │ peş` |
| Ţepeş | 3 | ✓ | `Ţ │ e │ peş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 3 | ✓ | `Ştefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `Mihai │ ·Eminescu` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| Bistrița-Năsăud | 4 | ✓ | `B │ istri │ ţa │ -Năsăud` |
| Târgu Mureș | 3 | ✓ | `Târ │ gu │ ·Mureş` |
| Dunărea | 3 | ✓ | `D │ ună │ rea` |
| Munții Făgăraș | 3 | ✓ | `Mun │ ţii │ ·Făgăraş` |
| Iași | 1 | ✓ | `Iaşi` |
| Timișoara | 1 | ✓ | `Timişoara` |
| Constanța | 2 | ✓ | `Con │ stanţa` |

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
| Anul 2026 | 6 | ✓ | `Anul │ · │ 2 │ 0 │ 2 │ 6` |
| tel. 0721 000 000 | 15 | ✓ | `tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 13 | ✓ | `O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 8 | ✓ | `Mon │ itorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 9 | ✓ | `în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| Codul de procedură civilă | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoc │ abilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 7 | ✓ | `f │ ine │ -t │ un │ ing │ -ul │ ·modelului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| click pe butonul de login | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| upload-ul fișierului | 4 | ✓ | `upload │ -ul │ ·fişi │ erului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 4 | ✓ | `release │ -ul │ ·de │ ·vineri` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 12 | ✓ | `Mâine │ ·dimineaţă │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 12 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ ţile │ ·aduc │ ·mireasma │ ·stuf │ ului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 3 | ✓ | `intern │ ation │ alization` |
| doesn't | 2 | ✓ | `does │ n't` |
| Tokenization splits text into pieces. | 7 | ✓ | `Token │ ization │ ·splits │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 10 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jumps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 8 | ✓ | `Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 9 | ✓ | `if │ ·err │ ·!= │ ·n │ il │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 10 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tab │ elul │ · │ 3` |
| →Indentat↵→pe două rânduri | 8 | ✓ | `→ │ Ind │ ent │ at │ ↵ │ →pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 4 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 10 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ imele │ »` |
