# bpe-64k-ro70

Family: RO-native · vocabulary `64,000` · **610** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 1 | ✓ | `pentru` |
| România | 1 | ✓ | `România` |
| București | 1 | ✓ | `București` |
| guvernul | 2 | ✓ | `guvern │ ul` |
| oamenii | 2 | ✓ | `o │ amenii` |
| frumoasă | 2 | ✓ | `fru │ moasă` |
| întotdeauna | 2 | ✓ | `înt │ otdeauna` |
| calculator | 2 | ✓ | `calcul │ ator` |
| dezvoltare | 2 | ✓ | `dezvol │ tare` |
| învățământ | 4 | ✓ | `în │ vă │ țăm │ ânt` |
| sănătate | 2 | ✓ | `sănăt │ ate` |
| mulțumesc | 2 | ✓ | `mul │ țumesc` |
| țară | 2 | ✓ | `ț │ ară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `con │ stitu │ ționalitate` |
| neconstituționalitatea | 5 | ✓ | `ne │ con │ stitu │ țion │ alitatea` |
| responsabilitatea | 2 | ✓ | `responsabil │ itatea` |
| internaționalizare | 3 | ✓ | `intern │ ațion │ alizare` |
| antiinflaționist | 5 | ✓ | `anti │ inf │ la │ țion │ ist` |
| binecuvântare | 3 | ✓ | `bine │ cuvânt │ are` |
| nemaipomenit | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| dezinformare | 3 | ✓ | `dez │ inform │ are` |
| autodeterminare | 4 | ✓ | `aut │ ode │ termin │ are` |
| electroalimentare | 3 | ✓ | `elect │ ro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 5 | ✓ | `cop │ il │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 6 | ✓ | `f │ rumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 7 | ✓ | `luc │ rez │ ·lucrăm │ ·lucra │ ser │ ăm │ ·lucrând` |
| știu știm știuserăm știind | 7 | ✓ | `ști │ u │ ·știm │ ·ști │ user │ ăm │ ·știind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| țară țara țării țărilor | 5 | ✓ | `ț │ ară │ ·țara │ ·țării │ ·țărilor` |
| pădure pădurea pădurii pădurilor | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |

## Clitics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 5 | ✓ | `S │ -a │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 5 | ✓ | `L │ -am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 6 | ✓ | `Nu │ ·mi │ -a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 6 | ✓ | `Într │ -o │ ·zi │ ·de │ ·vară │ .` |
| N-am timp acum. | 5 | ✓ | `N │ -am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 5 | ✓ | `Să │ -și │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 4 | ✓ | `Spune │ -mi │ -o │ !` |
| Dându-i-le, a plecat. | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 4 | ✓ | `Ce │ -ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 6 | ✓ | `Din │ tr │ -un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 5 | ✓ | `M │ -aș │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| Ştiinţa şi ţara | 4 | ✓ | `Ști │ ința │ ·și │ ·țara` |
| Stiinta si tara | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 6 | ✓ | `ȘTI │ IN │ ȚA │ ·ȘI │ ·Ț │ ARA` |
| fată față | 3 | ✓ | `f │ ată │ ·față` |
| pește peste | 2 | ✓ | `pește │ ·peste` |
| mână mana | 3 | ✓ | `m │ ână │ ·mana` |
| rău rau | 3 | ✓ | `ră │ u │ ·rau` |
| Țepeș | 3 | ✓ | `Ț │ epe │ ș` |
| Ţepeş | 3 | ✓ | `Ț │ epe │ ș` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 3 | ✓ | `Ștefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `Mihai │ ·Eminescu` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| Bistrița-Năsăud | 4 | ✓ | `B │ ist │ rița │ -Năsăud` |
| Târgu Mureș | 3 | ✓ | `Târ │ gu │ ·Mureș` |
| Dunărea | 3 | ✓ | `D │ ună │ rea` |
| Munții Făgăraș | 3 | ✓ | `Mun │ ții │ ·Făgăraș` |
| Iași | 2 | ✓ | `I │ ași` |
| Timișoara | 2 | ✓ | `Tim │ ișoara` |
| Constanța | 2 | ✓ | `Con │ stanța` |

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
| hotărârea definitivă și irevocabilă | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·și │ ·irevoc │ abilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 7 | ✓ | `f │ ine │ -t │ un │ ing │ -ul │ ·modelului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| click pe butonul de login | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| upload-ul fișierului | 4 | ✓ | `upload │ -ul │ ·fiși │ erului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 4 | ✓ | `release │ -ul │ ·de │ ·vineri` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 13 | ✓ | `M │ âine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 13 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reușim │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 13 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mire │ asma │ ·stuf │ ului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 3 | ✓ | `intern │ ation │ alization` |
| doesn't | 3 | ✓ | `does │ n │ 't` |
| Tokenization splits text into pieces. | 8 | ✓ | `Token │ ization │ ·sp │ lits │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 12 | ✓ | `The │ ·quick │ ·brown │ ·fo │ x │ ·jum │ ps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 10 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diac │ ri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ + │ +) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 9 | ✓ | `if │ ·err │ ·!= │ ·n │ il │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 11 | ✓ | `A │ nexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tab │ elul │ · │ 3` |
| →Indentat↵→pe două rânduri | 9 | ✓ | `→ │ In │ dent │ at │ ↵ │ → │ pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 4 | ✓ | `Mulțumesc │ ! │ ·‹F0›‹9F›‹98› │ ‹8A›` |
| CO₂ și H₂O | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 10 | ✓ | `„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ imele │ »` |
