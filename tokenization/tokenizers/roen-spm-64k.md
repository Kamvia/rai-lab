# roen-spm-64k

Family: Unigram-SPM · vocabulary `64,000` · **618** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `·şi` |
| pentru | 1 | ✓ | `·pentru` |
| România | 1 | ✓ | `·România` |
| București | 1 | ✓ | `·Bucureşti` |
| guvernul | 1 | ✓ | `·guvernul` |
| oamenii | 1 | ✓ | `·oamenii` |
| frumoasă | 1 | ✓ | `·frumoasă` |
| întotdeauna | 1 | ✓ | `·întotdeauna` |
| calculator | 1 | ✓ | `·calculator` |
| dezvoltare | 1 | ✓ | `·dezvoltare` |
| învățământ | 1 | ✓ | `·învăţământ` |
| sănătate | 1 | ✓ | `·sănătate` |
| mulțumesc | 1 | ✓ | `·mulţumesc` |
| țară | 1 | ✓ | `·ţară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 2 | ✓ | `·constituţional │ itate` |
| neconstituționalitatea | 6 | ✓ | `·ne │ cons │ ti │ tu │ ţional │ itatea` |
| responsabilitatea | 3 | ✓ | `· │ responsabilitate │ a` |
| internaționalizare | 2 | ✓ | `·internaţional │ izare` |
| antiinflaționist | 5 | ✓ | `·anti │ in │ fla │ ţ │ ionist` |
| binecuvântare | 1 | ✓ | `·binecuvântare` |
| nemaipomenit | 1 | ✓ | `·nemaipomenit` |
| dezinformare | 1 | ✓ | `·dezinformare` |
| autodeterminare | 3 | ✓ | `·auto │ determina │ re` |
| electroalimentare | 2 | ✓ | `·electro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 4 | ✓ | `·casă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 5 | ✓ | `·frumos │ ·frumoasă │ ·frumoşi │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 6 | ✓ | `·lucrez │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| știu știm știuserăm știind | 6 | ✓ | `·ştiu │ ·ştim │ ·ştiu │ seră │ m │ ·ştiind` |
| hotărăsc hotărâm hotărâserăm hotărând | 15 | ✓ | `·hot │ ă │ ră │ sc │ ·hot │ ă │ râm │ ·hot │ ăr │ â │ seră │ m │ ·hot │ ă │ rând` |
| țară țara țării țărilor | 4 | ✓ | `·ţară │ ·ţara │ ·ţării │ ·ţărilor` |
| pădure pădurea pădurii pădurilor | 4 | ✓ | `·pădure │ ·pădurea │ ·pădurii │ ·pădurilor` |

## Clitics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 7 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·vară │ .` |
| N-am timp acum. | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 6 | ✓ | `·Să │ - │ şi │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 6 | ✓ | `·Spune │ - │ mi │ - │ o │ !` |
| Dându-i-le, a plecat. | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 6 | ✓ | `·Dintr │ - │ un │ ·oraş │ ·mic │ .` |
| M-aș duce mâine. | 6 | ✓ | `·M │ - │ aş │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 4 | ✓ | `·Ştii │ nţa │ ·şi │ ·ţara` |
| Ştiinţa şi ţara | 4 | ✓ | `·Ştii │ nţa │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `· │ Stiinta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 6 | ✓ | `· │ ŞTIINŢ │ A │ ·ŞI │ ·Ţ │ ARA` |
| fată față | 2 | ✓ | `·fată │ ·faţă` |
| pește peste | 2 | ✓ | `·peşte │ ·peste` |
| mână mana | 2 | ✓ | `·mână │ ·mana` |
| rău rau | 2 | ✓ | `·rău │ ·rau` |
| Țepeș | 3 | ✓ | `·Ţ │ ep │ eş` |
| Ţepeş | 3 | ✓ | `·Ţ │ ep │ eş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 3 | ✓ | `·Ştefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `·Mihai │ ·Eminescu` |
| Cluj-Napoca | 3 | ✓ | `·Cluj │ - │ Napoca` |
| Bistrița-Năsăud | 3 | ✓ | `·Bistriţa │ - │ Năsăud` |
| Târgu Mureș | 2 | ✓ | `·Târgu │ ·Mureş` |
| Dunărea | 2 | ✓ | `· │ Dunărea` |
| Munții Făgăraș | 4 | ✓ | `· │ Munţii │ · │ Făgăraş` |
| Iași | 1 | ✓ | `·Iaşi` |
| Timișoara | 1 | ✓ | `·Timişoara` |
| Constanța | 1 | ✓ | `·Constanţa` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 11 | ✓ | `· │ 1 │ 2 │ . │ 3 │ 4 │ 5 │ , │ 6 │ 7 │ ·lei` |
| 1 decembrie 1918 | 8 | ✓ | `· │ 1 │ ·decembrie │ · │ 1 │ 9 │ 1 │ 8` |
| ora 07:42 | 7 | ✓ | `·ora │ · │ 0 │ 7 │ : │ 4 │ 2` |
| 3,5% | 5 | ✓ | `· │ 3 │ , │ 5 │ %` |
| 2026-12-30 | 11 | ✓ | `· │ 2 │ 0 │ 2 │ 6 │ - │ 1 │ 2 │ - │ 3 │ 0` |
| 1.000.000 | 10 | ✓ | `· │ 1 │ . │ 0 │ 0 │ 0 │ . │ 0 │ 0 │ 0` |
| a XX-a | 4 | ✓ | `·a │ ·XX │ - │ a` |
| Anul 2026 | 6 | ✓ | `·Anul │ · │ 2 │ 0 │ 2 │ 6` |
| tel. 0721 000 000 | 15 | ✓ | `·tel │ . │ · │ 0 │ 7 │ 2 │ 1 │ · │ 0 │ 0 │ 0 │ · │ 0 │ 0 │ 0` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 13 | ✓ | `·Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 12 | ✓ | `·OUG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 7 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 9 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucrătoare` |
| Codul de procedură civilă | 4 | ✓ | `·Codul │ ·de │ ·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 5 | ✓ | `·hotărârea │ ·definitivă │ ·şi │ ·irevocabil │ ă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `·Am │ ·făcut │ ·deploy │ ·pe │ ·stag │ ing │ .` |
| fine-tuning-ul modelului | 8 | ✓ | `·fine │ - │ t │ un │ ing │ - │ ul │ ·modelului` |
| un meeting cu stakeholderii | 6 | ✓ | `·un │ ·meeting │ ·cu │ · │ stakeholder │ ii` |
| click pe butonul de login | 6 | ✓ | `·click │ ·pe │ ·butonul │ ·de │ ·log │ in` |
| upload-ul fișierului | 4 | ✓ | `·upload │ - │ ul │ ·fişierului` |
| am dat push pe branch | 5 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 9 | ✓ | `·Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8 | ✓ | `·Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 14 | ✓ | `· │ Mâine │ ·dimineaţă │ ·plec │ ăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `·Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 14 | ✓ | `·Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuşi │ m │ ·să │ ·termină │ m │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 15 | ✓ | `·Pe │ ·malurile │ ·Dunării │ , │ ·di │ mine │ ţi │ le │ ·aduc │ ·mireasma │ ·stuf │ ului │ · │ ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `·the` |
| internationalization | 2 | ✓ | `·international │ ization` |
| doesn't | 3 | ✓ | `·doesn │ ' │ t` |
| Tokenization splits text into pieces. | 9 | ✓ | `·To │ ken │ ization │ ·split │ s │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 12 | ✓ | `·The │ ·quick │ ·brown │ ·fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 9 | ✓ | `·Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·dia │ critic │ s │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 18 | ✓ | `·de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 20 | ✓ | `·for │ ·( │ let │ · │ i │ ·= │ · │ 0 │ ; │ · │ i │ ·< │ ·n │ ; │ · │ i │ ++ │ ) │ · │ {` |
| SELECT * FROM users WHERE id = 42; | 15 | ✓ | `· │ SEL │ ECT │ ·* │ ·F │ ROM │ ·users │ · │ WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 15 | ✓ | `·if │ ·e │ rr │ · │ ! │ = │ ·ni │ l │ · │ { │ ·return │ ·e │ rr │ · │ }` |
| <div class="container"> | 9 | ✓ | `·< │ div │ ·class │ =" │ cont │ a │ iner │ " │ >` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 10 | ✓ | `·Anexa │ ·nr │ . │ · │ 2 │ ············ │ Tabel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 10 | ✓ | `· │ → │ In │ dent │ at │ ␤ │ → │ pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 5 | ✓ | `· │ Mulţumesc │ ! │ · │ 😊` |
| CO₂ și H₂O | 6 | ✓ | `·CO │ ₂ │ ·şi │ ·H │ ₂ │ O` |
| x² + y² = z² | 9 | ✓ | `·x │ ² │ ·+ │ · │ y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 7 | ✓ | `·„ │ citat │ ” │ ·– │ ·« │ ghilimele │ »` |
