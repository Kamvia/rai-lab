# salamandra-2b-256k

Family: EU-35-lang · vocabulary `256,000` · **669** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `·și` |
| pentru | 1 | ✓ | `·pentru` |
| România | 1 | ✓ | `·România` |
| București | 1 | ✓ | `·București` |
| guvernul | 1 | ✓ | `·guvernul` |
| oamenii | 1 | ✓ | `·oamenii` |
| frumoasă | 1 | ✓ | `·frumoasă` |
| întotdeauna | 1 | ✓ | `·întotdeauna` |
| calculator | 1 | ✓ | `·calculator` |
| dezvoltare | 1 | ✓ | `·dezvoltare` |
| învățământ | 1 | ✓ | `·învățământ` |
| sănătate | 1 | ✓ | `·sănătate` |
| mulțumesc | 2 | ✓ | `·mulț │ umesc` |
| țară | 1 | ✓ | `·țară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `·constitu │ țional │ itate` |
| neconstituționalitatea | 3 | ✓ | `·neconstitu │ țional │ itatea` |
| responsabilitatea | 2 | ✓ | `·responsabil │ itatea` |
| internaționalizare | 3 | ✓ | `·interna │ țion │ alizare` |
| antiinflaționist | 4 | ✓ | `·anti │ infla │ țion │ ist` |
| binecuvântare | 2 | ✓ | `·binecuvânt │ are` |
| nemaipomenit | 4 | ✓ | `·nem │ aip │ omen │ it` |
| dezinformare | 3 | ✓ | `·dez │ inform │ are` |
| autodeterminare | 2 | ✓ | `·autodetermin │ are` |
| electroalimentare | 3 | ✓ | `·electro │ aliment │ are` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 5 | ✓ | `·casă │ ·casa │ ·casei │ ·cas │ elor` |
| copil copilul copilului copiilor | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 6 | ✓ | `·frumos │ ·frumoasă │ ·frumo │ și │ ·frumo │ aselor` |
| lucrez lucrăm lucraserăm lucrând | 9 | ✓ | `·luc │ rez │ ·lucr │ ăm │ ·luc │ raser │ ăm │ ·lucr │ ând` |
| știu știm știuserăm știind | 8 | ✓ | `·știu │ ·ș │ tim │ ·ști │ user │ ăm │ ·ști │ ind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `·hot │ ără │ sc │ ·hotăr │ âm │ ·hotărâ │ ser │ ăm │ ·hotăr │ ând` |
| țară țara țării țărilor | 5 | ✓ | `·țară │ ·țara │ ·țării │ ·ț │ ărilor` |
| pădure pădurea pădurii pădurilor | 10 | ✓ | `·pădure │ ·pă │ du │ rea │ ·pă │ du │ rii │ ·pă │ d │ urilor` |

## Clitics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 7 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·vară │ .` |
| N-am timp acum. | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 7 | ✓ | `·Să │ - │ și │ ·ia │ ·ha │ ina │ .` |
| Spune-mi-o! | 7 | ✓ | `·Sp │ une │ - │ mi │ - │ o │ !` |
| Dându-i-le, a plecat. | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 7 | ✓ | `·Din │ tr │ - │ un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 6 | ✓ | `·M │ - │ aș │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 7 | ✓ | `· │ ‹C8› │ ‹98› │ tiin │ ța │ ·și │ ·țara` |
| Ştiinţa şi ţara | 4 | ✓ | `·Ştiin │ ţa │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `·Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 16 | ✓ | `· │ ‹C8› │ ‹98› │ T │ IIN │ ‹C8› │ ‹9A› │ A │ · │ ‹C8› │ ‹98› │ I │ · │ ‹C8› │ ‹9A› │ ARA` |
| fată față | 2 | ✓ | `·fată │ ·față` |
| pește peste | 3 | ✓ | `·pe │ ște │ ·peste` |
| mână mana | 2 | ✓ | `·mână │ ·mana` |
| rău rau | 2 | ✓ | `·rău │ ·rau` |
| Țepeș | 6 | ✓ | `· │ ‹C8› │ ‹9A› │ e │ pe │ ș` |
| Ţepeş | 6 | ✓ | `· │ ‹C5› │ ‹A2› │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 6 | ✓ | `· │ ‹C8› │ ‹98› │ tefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `·Mihai │ ·Eminescu` |
| Cluj-Napoca | 3 | ✓ | `·Cluj │ - │ Napoca` |
| Bistrița-Năsăud | 7 | ✓ | `·Bistri │ ța │ - │ N │ ă │ să │ ud` |
| Târgu Mureș | 2 | ✓ | `·Târgu │ ·Mureș` |
| Dunărea | 3 | ✓ | `·Dun │ ă │ rea` |
| Munții Făgăraș | 6 | ✓ | `·Mun │ ții │ ·F │ ăg │ ăra │ ș` |
| Iași | 1 | ✓ | `·Iași` |
| Timișoara | 1 | ✓ | `·Timișoara` |
| Constanța | 1 | ✓ | `·Constanța` |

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
| OUG nr. 155/2024 | 13 | ✓ | `·O │ UG │ ·nr │ . │ · │ 1 │ 5 │ 5 │ / │ 2 │ 0 │ 2 │ 4` |
| Monitorul Oficial al României, Partea I | 7 | ✓ | `·Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 10 | ✓ | `·în │ ·termen │ ·de │ · │ 3 │ 0 │ ·de │ ·zile │ ·lucr │ ătoare` |
| Codul de procedură civilă | 4 | ✓ | `·Codul │ ·de │ ·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 8 | ✓ | `·hotărârea │ ·definitiv │ ă │ ·și │ ·i │ rev │ oc │ abilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `·Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 8 | ✓ | `·fine │ - │ tun │ ing │ - │ ul │ ·model │ ului` |
| un meeting cu stakeholderii | 6 | ✓ | `·un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| click pe butonul de login | 6 | ✓ | `·click │ ·pe │ ·but │ onul │ ·de │ ·login` |
| upload-ul fișierului | 7 | ✓ | `·upload │ - │ ul │ ·fi │ ș │ ier │ ului` |
| am dat push pe branch | 5 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 11 | ✓ | `·Banca │ ·Națională │ ·a │ ·României │ ·a │ ·men │ ținut │ ·rata │ ·dobân │ zii │ .` |
| Copiii învață la școală despre istoria țării. | 10 | ✓ | `·Cop │ iii │ ·înva │ ță │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 15 | ✓ | `·Mâ │ ine │ ·diminea │ ță │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 12 | ✓ | `·Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·public │ are │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 14 | ✓ | `·Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reuș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 18 | ✓ | `·Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·dim │ ine │ țile │ ·aduc │ ·mire │ as │ ma │ ·st │ uf │ ului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `·the` |
| internationalization | 2 | ✓ | `·internation │ alization` |
| doesn't | 3 | ✓ | `·doesn │ ' │ t` |
| Tokenization splits text into pieces. | 8 | ✓ | `·Token │ ization │ ·spl │ its │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 12 | ✓ | `·The │ ·quick │ ·brown │ ·fo │ x │ ·jum │ ps │ ·over │ ·the │ ·lazy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 9 | ✓ | `·Romanian │ ·uses │ ·five │ ·letters │ ·with │ ·dia │ crit │ ics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 16 | ✓ | `·def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 15 | ✓ | `·for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 11 | ✓ | `·SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 8 | ✓ | `·if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| <div class="container"> | 6 | ✓ | `·< │ div │ ·class │ =" │ container │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 10 | ✓ | `·Anexa │ ·nr │ . │ · │ 2 │ ············ │ Tabel │ ul │ · │ 3` |
| →Indentat↵→pe două rânduri | 9 | ✓ | `· │ ‹09› │ Ind │ entat │ ‹0A› │ ‹09› │ pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 9 | ✓ | `·Mul │ ț │ umesc │ ! │ · │ ‹F0› │ ‹9F› │ ‹98› │ ‹8A›` |
| CO₂ și H₂O | 10 | ✓ | `·CO │ ‹E2› │ ‹82› │ ‹82› │ ·și │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| x² + y² = z² | 8 | ✓ | `·x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 11 | ✓ | `·„ │ c │ itat │ ” │ ·– │ ·« │ gh │ il │ im │ ele │ »` |
