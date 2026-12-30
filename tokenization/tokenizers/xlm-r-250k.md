# xlm-r-250k

Family: Unigram-multilingual · vocabulary `250,002` · **652** tokens over all examples, 4 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `·și` |
| pentru | 1 | ✓ | `·pentru` |
| România | 1 | ✓ | `·România` |
| București | 1 | ✓ | `·București` |
| guvernul | 2 | ✓ | `·guvern │ ul` |
| oamenii | 1 | ✓ | `·oamenii` |
| frumoasă | 1 | ✓ | `·frumoasă` |
| întotdeauna | 1 | ✓ | `·întotdeauna` |
| calculator | 1 | ✓ | `·calculator` |
| dezvoltare | 1 | ✓ | `·dezvoltare` |
| învățământ | 1 | ✓ | `·învățământ` |
| sănătate | 1 | ✓ | `·sănătate` |
| mulțumesc | 2 | ✓ | `·mulțum │ esc` |
| țară | 1 | ✓ | `·țară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 4 | ✓ | `·constitu │ ți │ onal │ itate` |
| neconstituționalitatea | 6 | ✓ | `·ne │ con │ stitu │ ți │ onal │ itatea` |
| responsabilitatea | 3 | ✓ | `· │ responsabilitate │ a` |
| internaționalizare | 2 | ✓ | `·internațional │ izare` |
| antiinflaționist | 6 | ✓ | `·anti │ in │ fla │ ți │ on │ ist` |
| binecuvântare | 2 | ✓ | `·binecuvânt │ are` |
| nemaipomenit | 4 | ✓ | `·nema │ i │ pomen │ it` |
| dezinformare | 3 | ✓ | `·dez │ informa │ re` |
| autodeterminare | 3 | ✓ | `·auto │ determina │ re` |
| electroalimentare | 3 | ✓ | `·electro │ aliment │ are` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 6 | ✓ | `·casă │ ·casa │ ·case │ i │ ·case │ lor` |
| copil copilul copilului copiilor | 4 | ✓ | `·copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 7 | ✓ | `·frumos │ ·frumoasă │ ·frum │ o │ și │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 10 | ✓ | `·lucrez │ ·lu │ cr │ ăm │ ·lucra │ ser │ ăm │ ·lu │ cr │ ând` |
| știu știm știuserăm știind | 9 | ✓ | `·știu │ · │ ști │ m │ ·știu │ ser │ ăm │ ·știi │ nd` |
| hotărăsc hotărâm hotărâserăm hotărând | 15 | ✓ | `·hot │ ără │ sc │ ·ho │ tă │ râm │ ·ho │ tă │ râ │ ser │ ăm │ ·ho │ tă │ r │ ând` |
| țară țara țării țărilor | 6 | ✓ | `·țară │ ·țara │ ·țări │ i │ ·țări │ lor` |
| pădure pădurea pădurii pădurilor | 12 | ✓ | `·pă │ dur │ e │ ·pă │ du │ rea │ ·pă │ du │ rii │ ·pă │ d │ urilor` |

## Clitics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 6 | ✓ | `·S │ - │ a │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 6 | ✓ | `·L │ - │ am │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 7 | ✓ | `·Nu │ ·mi │ - │ a │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 8 | ✓ | `·Într │ - │ o │ ·zi │ ·de │ ·var │ ă │ .` |
| N-am timp acum. | 6 | ✓ | `·N │ - │ am │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 7 | ✓ | `·Să │ - │ și │ ·ia │ ·hai │ na │ .` |
| Spune-mi-o! | 6 | ✓ | `·Spune │ - │ mi │ - │ o │ !` |
| Dându-i-le, a plecat. | 10 | ✓ | `·D │ ându │ - │ i │ - │ le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 5 | ✓ | `·Ce │ - │ ai │ ·făcut │ ?` |
| Dintr-un oraș mic. | 7 | ✓ | `·Din │ tr │ - │ un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 8 | ✓ | `·M │ - │ a │ ș │ ·duce │ ·mâ │ ine │ .` |
| I-am dat cartea. | 6 | ✓ | `·I │ - │ am │ ·dat │ ·cartea │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 5 | ✓ | `·Ș │ ti │ ința │ ·și │ ·țara` |
| Ştiinţa şi ţara | 5 | ✓ | `·Şti │ i │ nţa │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `·Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 10 | ✓ | `·Ș │ TI │ IN │ Ț │ A │ ·Ș │ I │ · │ Ț │ ARA` |
| fată față | 3 | ✓ | `·fa │ tă │ ·față` |
| pește peste | 3 | ✓ | `·pe │ ște │ ·peste` |
| mână mana | 2 | ✓ | `·mână │ ·mana` |
| rău rau | 2 | ✓ | `·rău │ ·rau` |
| Țepeș | 4 | ✓ | `· │ Ț │ epe │ ș` |
| Ţepeş | 3 | ✓ | `·Ţ │ epe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 5 | ✓ | `·Ș │ te │ fan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `·Mihai │ ·Eminescu` |
| Cluj-Napoca | 3 | ✓ | `·Cluj │ - │ Napoca` |
| Bistrița-Năsăud | 8 | ✓ | `·Bistri │ ța │ - │ N │ ă │ s │ ă │ ud` |
| Târgu Mureș | 4 | ✓ | `·Târgu │ ·Mur │ e │ ș` |
| Dunărea | 3 | ✓ | `·Du │ nă │ rea` |
| Munții Făgăraș | 7 | ✓ | `·Mun │ ții │ ·F │ ă │ gă │ ra │ ș` |
| Iași | 2 | ✓ | `·Ia │ și` |
| Timișoara | 1 | ✓ | `·Timișoara` |
| Constanța | 1 | ✓ | `·Constanța` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 5 | ✓ | `·12. │ 345 │ , │ 67 │ ·lei` |
| 1 decembrie 1918 | 3 | ✓ | `·1 │ ·decembrie │ ·1918` |
| ora 07:42 | 3 | ✓ | `·ora │ ·07 │ :42` |
| 3,5% | 2 | ✓ | `· │ 3,5%` |
| 2026-12-30 | 4 | ✓ | `·20 │ 26 │ -12- │ 30` |
| 1.000.000 | 2 | ✓ | `·1. │ 000.000` |
| a XX-a | 4 | ✓ | `·a │ ·XX │ - │ a` |
| Anul 2026 | 3 | ✓ | `·Anul │ ·20 │ 26` |
| tel. 0721 000 000 | 6 | ✓ | `·tel │ . │ ·07 │ 21 │ ·000 │ ·000` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 10 | ✓ | `·Art │ . │ ·5 │ ·alin │ . │ ·(2) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 7 | ✓ | `·O │ UG │ ·nr │ . │ ·155 │ /20 │ 24` |
| Monitorul Oficial al României, Partea I | 9 | ✓ | `·Monitor │ ul │ ·Oficial │ ·al │ ·României │ , │ ·Parte │ a │ ·I` |
| în termen de 30 de zile lucrătoare | 9 | ✓ | `·în │ ·termen │ ·de │ ·30 │ ·de │ ·zile │ ·lu │ cr │ ătoare` |
| Codul de procedură civilă | 6 | ✓ | `·Codul │ ·de │ ·procedur │ ă │ ·civil │ ă` |
| hotărârea definitivă și irevocabilă | 9 | ✓ | `·hotărâre │ a │ ·definitiv │ ă │ ·și │ ·i │ re │ voc │ abilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 9 | ✓ | `·Am │ ·făcut │ ·de │ plo │ y │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 8 | ✓ | `·fine │ - │ tu │ ning │ - │ ul │ ·model │ ului` |
| un meeting cu stakeholderii | 6 | ✓ | `·un │ ·meeting │ ·cu │ ·stake │ holder │ ii` |
| click pe butonul de login | 6 | ✓ | `·click │ ·pe │ ·buton │ ul │ ·de │ ·login` |
| upload-ul fișierului | 7 | ✓ | `·upload │ - │ ul │ ·fi │ și │ er │ ului` |
| am dat push pe branch | 6 | ✓ | `·am │ ·dat │ ·push │ ·pe │ ·bran │ ch` |
| release-ul de vineri | 5 | ✓ | `·release │ - │ ul │ ·de │ ·vineri` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 14 | ✓ | `·Banca │ ·Național │ ă │ ·a │ ·României │ ·a │ ·men │ ți │ nut │ ·rata │ ·dob │ ân │ zii │ .` |
| Copiii învață la școală despre istoria țării. | 12 | ✓ | `·Copii │ i │ ·în │ va │ ță │ ·la │ ·școală │ ·despre │ ·istoria │ ·țări │ i │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 20 | ✓ | `·M │ â │ ine │ ·di │ mine │ a │ ță │ ·plec │ ăm │ ·spre │ ·mun │ te │ ·cu │ ·tren │ ul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 13 | ✓ | `·Legea │ ·in │ tră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicar │ e │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 15 | ✓ | `·Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·re │ uș │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 19 | ✓ | `·Pe │ ·mal │ urile │ ·Dun │ ării │ , │ ·di │ mine │ ți │ le │ ·aduc │ ·mire │ as │ ma │ ·stu │ f │ ului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `·the` |
| internationalization | 2 | ✓ | `·international │ ization` |
| doesn't | 3 | ✓ | `·doesn │ ' │ t` |
| Tokenization splits text into pieces. | 9 | ✓ | `·To │ ken │ ization │ ·split │ s │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 13 | ✓ | `·The │ ·quick │ ·brown │ · │ fox │ ·jump │ s │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 11 | ✓ | `·Romania │ n │ ·use │ s │ ·five │ ·letters │ ·with │ ·dia │ cri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 18 | ✓ | `·de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 15 | ✓ | `·for │ ·( │ let │ ·i │ ·= │ ·0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 13 | ✓ | `·SE │ LECT │ ·* │ ·F │ ROM │ ·users │ ·W │ H │ ERE │ ·id │ ·= │ ·42 │ ;` |
| if err != nil { return err } | 12 | ✓ | `·if │ ·er │ r │ ·! │ = │ · │ nil │ ·{ │ ·return │ ·er │ r │ ·}` |
| <div class="container"> | 7 | ✓ | `·< │ div │ ·class │ =" │ conta │ iner │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 8 | ✗ | `·Ane │ xa │ ·nr │ . │ ·2 │ ·Tabel │ ul │ ·3` |
| →Indentat↵→pe două rânduri | 7 | ✗ | `·In │ den │ tat │ ·pe │ ·două │ ·rând │ uri` |
| Mulțumesc! 😊 | 7 | ✓ | `·Mul │ ț │ um │ esc │ ! │ · │ 😊` |
| CO₂ și H₂O | 6 | ✗ | `·CO │ 2 │ ·și │ ·H │ 2 │ O` |
| x² + y² = z² | 8 | ✗ | `·x │ 2 │ ·+ │ ·y │ 2 │ ·= │ ·z │ 2` |
| „citat” – «ghilimele» | 10 | ✓ | `·„ │ cita │ t │ ” │ ·– │ ·« │ ghi │ lim │ ele │ »` |
