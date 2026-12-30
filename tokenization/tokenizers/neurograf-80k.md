# neurograf-80k

Family: RO-native-patched · vocabulary `80,192` · **575** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `și` |
| pentru | 1 | ✓ | `pentru` |
| România | 1 | ✓ | `România` |
| București | 1 | ✓ | `București` |
| guvernul | 2 | ✓ | `guver │ nul` |
| oamenii | 1 | ✓ | `oamenii` |
| frumoasă | 2 | ✓ | `frum │ oasă` |
| întotdeauna | 2 | ✓ | `în │ totdeauna` |
| calculator | 2 | ✓ | `calcul │ ator` |
| dezvoltare | 1 | ✓ | `dezvoltare` |
| învățământ | 2 | ✓ | `învăță │ mânt` |
| sănătate | 2 | ✓ | `sănă │ tate` |
| mulțumesc | 2 | ✓ | `mul │ țumesc` |
| țară | 1 | ✓ | `țară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `con │ stitu │ ționalitate` |
| neconstituționalitatea | 4 | ✓ | `ne │ con │ stitu │ ționalitatea` |
| responsabilitatea | 2 | ✓ | `responsa │ bilitatea` |
| internaționalizare | 3 | ✓ | `interna │ ționali │ zare` |
| antiinflaționist | 3 | ✓ | `anti │ infla │ ționist` |
| binecuvântare | 3 | ✓ | `bine │ cuvân │ tare` |
| nemaipomenit | 4 | ✓ | `ne │ mai │ pomeni │ t` |
| dezinformare | 3 | ✓ | `dez │ in │ formare` |
| autodeterminare | 3 | ✓ | `auto │ deter │ minare` |
| electroalimentare | 3 | ✓ | `electro │ ali │ mentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 4 | ✓ | `casă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoși │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 6 | ✓ | `lu │ crez │ ·lucrăm │ ·lucra │ serăm │ ·lucrând` |
| știu știm știuserăm știind | 6 | ✓ | `știu │ ·știm │ ·ști │ us │ erăm │ ·știind` |
| hotărăsc hotărâm hotărâserăm hotărând | 9 | ✓ | `ho │ tă │ răsc │ ·hotărâ │ m │ ·hotărâ │ serăm │ ·hotăr │ ând` |
| țară țara țării țărilor | 4 | ✓ | `țară │ ·țara │ ·țării │ ·țărilor` |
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
| Dintr-un oraș mic. | 5 | ✓ | `Dintr │ -un │ ·oraș │ ·mic │ .` |
| M-aș duce mâine. | 5 | ✓ | `M │ -aș │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 5 | ✓ | `I │ -am │ ·dat │ ·cartea │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 3 | ✓ | `Știința │ ·și │ ·țara` |
| Ştiinţa şi ţara | 3 | ✓ | `Știința │ ·și │ ·țara` |
| Stiinta si tara | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 6 | ✓ | `ȘTI │ IN │ ȚA │ ·ȘI │ ·Ț │ ARA` |
| fată față | 2 | ✓ | `fată │ ·față` |
| pește peste | 2 | ✓ | `pește │ ·peste` |
| mână mana | 2 | ✓ | `mână │ ·mana` |
| rău rau | 2 | ✓ | `rău │ ·rau` |
| Țepeș | 3 | ✓ | `Ț │ e │ peș` |
| Ţepeş | 3 | ✓ | `Ț │ e │ peș` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 3 | ✓ | `Ștefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `Mihai │ ·Eminescu` |
| Cluj-Napoca | 2 | ✓ | `Cluj │ -Napoca` |
| Bistrița-Năsăud | 3 | ✓ | `Bi │ strița │ -Năsăud` |
| Târgu Mureș | 3 | ✓ | `Târ │ gu │ ·Mureș` |
| Dunărea | 1 | ✓ | `Dunărea` |
| Munții Făgăraș | 3 | ✓ | `Mun │ ții │ ·Făgăraș` |
| Iași | 1 | ✓ | `Iași` |
| Timișoara | 1 | ✓ | `Timișoara` |
| Constanța | 1 | ✓ | `Constanța` |

## Numbers, dates, money

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| 12.345,67 lei | 7 | ✓ | `12 │ . │ 34 │ 5 │ , │ 67 │ ·lei` |
| 1 decembrie 1918 | 5 | ✓ | `1 │ ·decembrie │ · │ 19 │ 18` |
| ora 07:42 | 5 | ✓ | `ora │ · │ 07 │ : │ 42` |
| 3,5% | 4 | ✓ | `3 │ , │ 5 │ %` |
| 2026-12-30 | 6 | ✓ | `20 │ 26 │ - │ 12 │ - │ 30` |
| 1.000.000 | 7 | ✓ | `1 │ . │ 00 │ 0 │ . │ 00 │ 0` |
| a XX-a | 3 | ✓ | `a │ ·XX │ -a` |
| Anul 2026 | 4 | ✓ | `Anul │ · │ 20 │ 26` |
| tel. 0721 000 000 | 11 | ✓ | `tel │ . │ · │ 07 │ 21 │ · │ 00 │ 0 │ · │ 00 │ 0` |

## Legal and administrative

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Art. 5 alin. (2) lit. b) | 13 | ✓ | `Art │ . │ · │ 5 │ ·alin │ . │ ·( │ 2 │ ) │ ·lit │ . │ ·b │ )` |
| OUG nr. 155/2024 | 9 | ✓ | `OUG │ ·nr │ . │ · │ 15 │ 5 │ / │ 20 │ 24` |
| Monitorul Oficial al României, Partea I | 7 | ✓ | `Monitorul │ ·Oficial │ ·al │ ·României │ , │ ·Partea │ ·I` |
| în termen de 30 de zile lucrătoare | 8 | ✓ | `în │ ·termen │ ·de │ · │ 30 │ ·de │ ·zile │ ·lucrătoare` |
| Codul de procedură civilă | 4 | ✓ | `Codul │ ·de │ ·procedură │ ·civilă` |
| hotărârea definitivă și irevocabilă | 6 | ✓ | `ho │ tărâ │ rea │ ·definitivă │ ·și │ ·irevocabilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 8 | ✓ | `Am │ ·făcut │ ·dep │ loy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| un meeting cu stakeholderii | 7 | ✓ | `un │ ·meeting │ ·cu │ ·sta │ ke │ hol │ derii` |
| click pe butonul de login | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| upload-ul fișierului | 4 | ✓ | `uploa │ d │ -ul │ ·fișierului` |
| am dat push pe branch | 6 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·bran │ ch` |
| release-ul de vineri | 5 | ✓ | `re │ lease │ -ul │ ·de │ ·vineri` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 9 | ✓ | `Banca │ ·Națională │ ·a │ ·României │ ·a │ ·menținut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8 | ✓ | `Copiii │ ·învață │ ·la │ ·școală │ ·despre │ ·istoria │ ·țării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 12 | ✓ | `Mâine │ ·dimineață │ ·plecăm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 12 | ✓ | `Nu │ ·știu │ ·dacă │ ·o │ ·să │ ·reușim │ ·să │ ·terminăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 12 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ țile │ ·aduc │ ·mireasma │ ·stu │ fului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 4 | ✓ | `interna │ tiona │ liza │ tion` |
| doesn't | 4 | ✓ | `do │ es │ n │ 't` |
| Tokenization splits text into pieces. | 10 | ✓ | `Tok │ eni │ zation │ ·split │ s │ ·text │ ·into │ ·pie │ ces │ .` |
| The quick brown fox jumps over the lazy dog. | 14 | ✓ | `The │ ·quick │ ·bro │ wn │ ·fo │ x │ ·ju │ mps │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 10 | ✓ | `Romanian │ ·uses │ ·fi │ ve │ ·let │ ters │ ·with │ ·diacri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 17 | ✓ | `de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 15 | ✓ | `SE │ LE │ CT │ ·* │ ·F │ ROM │ ·users │ ·W │ HE │ RE │ ·id │ ·= │ · │ 42 │ ;` |
| if err != nil { return err } | 12 | ✓ | `if │ ·er │ r │ ·! │ = │ ·ni │ l │ ·{ │ ·return │ ·er │ r │ ·}` |
| <div class="container"> | 7 | ✓ | `< │ div │ ·class │ =" │ conta │ iner │ ">` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 19 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ · │ · │ · │ · │ · │ · │ · │ · │ · │ · │ · │ ·Tabelul │ · │ 3` |
| →Indentat↵→pe două rânduri | 9 | ✓ | `→ │ In │ den │ tat │ ↵ │ → │ pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 3 | ✓ | `Mulțumesc │ ! │ ·😊` |
| CO₂ și H₂O | 6 | ✓ | `CO │ ₂ │ ·și │ ·H │ ₂ │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 8 | ✓ | `„ │ citat │ ” │ ·– │ ·« │ ghi │ limele │ »` |
