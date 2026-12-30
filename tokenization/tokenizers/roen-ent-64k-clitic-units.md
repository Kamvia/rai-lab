# roen-ent-64k (clitic units)

Family: RO-EN-entity · vocabulary `64,000` · **642** tokens over all examples, 0 not decoded back exactly. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## Common Romanian words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| și | 1 | ✓ | `şi` |
| pentru | 1 | ✓ | `pentru` |
| România | 1 | ✓ | `România` |
| București | 1 | ✓ | `Bucureşti` |
| guvernul | 3 | ✓ | `g │ uvern │ ul` |
| oamenii | 2 | ✓ | `o │ amenii` |
| frumoasă | 3 | ✓ | `f │ rum │ oasă` |
| întotdeauna | 2 | ✓ | `înt │ otdeauna` |
| calculator | 2 | ✓ | `calcul │ ator` |
| dezvoltare | 2 | ✓ | `de │ zvoltare` |
| învățământ | 3 | ✓ | `în │ văţă │ mânt` |
| sănătate | 3 | ✓ | `să │ nă │ tate` |
| mulțumesc | 2 | ✓ | `mulţ │ umesc` |
| țară | 2 | ✓ | `ţ │ ară` |

## Long and derived words

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| constituționalitate | 3 | ✓ | `con │ stitu │ ţionalitate` |
| neconstituționalitatea | 5 | ✓ | `ne │ con │ stitu │ ţion │ alitatea` |
| responsabilitatea | 2 | ✓ | `responsa │ bilitatea` |
| internaționalizare | 4 | ✓ | `in │ terna │ ţion │ alizare` |
| antiinflaționist | 5 | ✓ | `anti │ in │ fla │ ţion │ ist` |
| binecuvântare | 4 | ✓ | `bine │ cu │ vân │ tare` |
| nemaipomenit | 5 | ✓ | `ne │ ma │ ip │ omen │ it` |
| dezinformare | 3 | ✓ | `dez │ in │ formare` |
| autodeterminare | 4 | ✓ | `aut │ ode │ termin │ are` |
| electroalimentare | 2 | ✓ | `electro │ alimentare` |

## Inflection (one word, several forms)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| casă casa casei caselor | 5 | ✓ | `c │ asă │ ·casa │ ·casei │ ·caselor` |
| copil copilul copilului copiilor | 4 | ✓ | `copil │ ·copilul │ ·copilului │ ·copiilor` |
| frumos frumoasă frumoși frumoaselor | 5 | ✓ | `frumos │ ·frumoasă │ ·frumoşi │ ·frumoase │ lor` |
| lucrez lucrăm lucraserăm lucrând | 8 | ✓ | `lu │ cre │ z │ ·lucrăm │ ·lucra │ seră │ m │ ·lucrând` |
| știu știm știuserăm știind | 7 | ✓ | `şti │ u │ ·ştim │ ·şti │ useră │ m │ ·ştiind` |
| hotărăsc hotărâm hotărâserăm hotărând | 10 | ✓ | `hot │ ără │ sc │ ·hotărâ │ m │ ·hotărâ │ seră │ m │ ·hotăr │ ând` |
| țară țara țării țărilor | 5 | ✓ | `ţ │ ară │ ·ţara │ ·ţării │ ·ţărilor` |
| pădure pădurea pădurii pădurilor | 5 | ✓ | `pă │ dure │ ·pădurea │ ·pădurii │ ·pădurilor` |

## Clitics

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| S-a dus acasă. | 5 | ✓ | `⟦^⟧ │ ⟦s-a⟧ │ ·dus │ ·acasă │ .` |
| L-am văzut ieri. | 5 | ✓ | `⟦^⟧ │ ⟦l-am⟧ │ ·văzut │ ·ieri │ .` |
| Nu mi-a spus nimic. | 5 | ✓ | `Nu │ ⟦mi-a⟧ │ ·spus │ ·nimic │ .` |
| Într-o zi de vară. | 6 | ✓ | `⟦^⟧ │ ⟦într-o⟧ │ ·zi │ ·de │ ·vară │ .` |
| N-am timp acum. | 5 | ✓ | `⟦^⟧ │ ⟦n-am⟧ │ ·timp │ ·acum │ .` |
| Să-și ia haina. | 5 | ✓ | `⟦^⟧ │ ⟦să-şi⟧ │ ·ia │ ·haina │ .` |
| Spune-mi-o! | 3 | ✓ | `Spune │ ⟦-mi-o⟧ │ !` |
| Dându-i-le, a plecat. | 8 | ✓ | `D │ ându │ -i │ -le │ , │ ·a │ ·plecat │ .` |
| Ce-ai făcut? | 4 | ✓ | `⟦^⟧ │ ⟦ce-ai⟧ │ ·făcut │ ?` |
| Dintr-un oraș mic. | 5 | ✓ | `⟦^⟧ │ ⟦dintr-un⟧ │ ·oraş │ ·mic │ .` |
| M-aș duce mâine. | 5 | ✓ | `⟦^⟧ │ ⟦m-aş⟧ │ ·duce │ ·mâine │ .` |
| I-am dat cartea. | 5 | ✓ | `⟦^⟧ │ ⟦i-am⟧ │ ·dat │ ·cartea │ .` |

## Diacritics: comma-below, cedilla, none, capitals

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Știința și țara | 5 | ✓ | `Ş │ ti │ inţa │ ·şi │ ·ţara` |
| Ştiinţa şi ţara | 5 | ✓ | `Ş │ ti │ inţa │ ·şi │ ·ţara` |
| Stiinta si tara | 4 | ✓ | `Sti │ inta │ ·si │ ·tara` |
| ȘTIINȚA ȘI ȚARA | 9 | ✓ | `Ş │ T │ II │ NŢ │ A │ ·ŞI │ ·Ţ │ A │ RA` |
| fată față | 3 | ✓ | `f │ ată │ ·faţă` |
| pește peste | 2 | ✓ | `peşte │ ·peste` |
| mână mana | 2 | ✓ | `mână │ ·mana` |
| rău rau | 3 | ✓ | `ră │ u │ ·rau` |
| Țepeș | 4 | ✓ | `Ţ │ e │ pe │ ş` |
| Ţepeş | 4 | ✓ | `Ţ │ e │ pe │ ş` |

## Names and places

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Ștefan cel Mare | 4 | ✓ | `Ş │ tefan │ ·cel │ ·Mare` |
| Mihai Eminescu | 2 | ✓ | `Mihai │ ·Eminescu` |
| Cluj-Napoca | 3 | ✓ | `C │ luj │ -Napoca` |
| Bistrița-Năsăud | 7 | ✓ | `B │ istri │ ţa │ -N │ ă │ să │ ud` |
| Târgu Mureș | 4 | ✓ | `T │ âr │ gu │ ·Mureş` |
| Dunărea | 3 | ✓ | `D │ ună │ rea` |
| Munții Făgăraș | 4 | ✓ | `Mun │ ţii │ ·Făgă │ raş` |
| Iași | 2 | ✓ | `Ia │ şi` |
| Timișoara | 3 | ✓ | `T │ imiş │ oara` |
| Constanța | 2 | ✓ | `Constan │ ţa` |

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
| hotărârea definitivă și irevocabilă | 7 | ✓ | `hot │ ărâ │ rea │ ·definitivă │ ·şi │ ·irevoca │ bilă` |

## Romanian-English mix (tech)

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Am făcut deploy pe staging. | 7 | ✓ | `Am │ ·făcut │ ·deploy │ ·pe │ ·sta │ ging │ .` |
| fine-tuning-ul modelului | 6 | ✓ | `fine │ -t │ un │ ing │ -ul │ ·modelului` |
| un meeting cu stakeholderii | 6 | ✓ | `un │ ·meeting │ ·cu │ ·stake │ hol │ derii` |
| click pe butonul de login | 5 | ✓ | `click │ ·pe │ ·butonul │ ·de │ ·login` |
| upload-ul fișierului | 4 | ✓ | `up │ load │ -ul │ ·fişierului` |
| am dat push pe branch | 5 | ✓ | `am │ ·dat │ ·push │ ·pe │ ·branch` |
| release-ul de vineri | 5 | ✓ | `rele │ ase │ -ul │ ·de │ ·vineri` |

## Romanian sentences

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Banca Națională a României a menținut rata dobânzii. | 9 | ✓ | `Banca │ ·Naţională │ ·a │ ·României │ ·a │ ·menţinut │ ·rata │ ·dobânzii │ .` |
| Copiii învață la școală despre istoria țării. | 8 | ✓ | `Copiii │ ·învaţă │ ·la │ ·şcoală │ ·despre │ ·istoria │ ·ţării │ .` |
| Mâine dimineață plecăm spre munte cu trenul de la ora opt. | 14 | ✓ | `M │ âine │ ·dimineaţă │ ·ple │ căm │ ·spre │ ·munte │ ·cu │ ·trenul │ ·de │ ·la │ ·ora │ ·opt │ .` |
| Legea intră în vigoare la trei zile de la publicare. | 11 | ✓ | `Legea │ ·intră │ ·în │ ·vigoare │ ·la │ ·trei │ ·zile │ ·de │ ·la │ ·publicare │ .` |
| Nu știu dacă o să reușim să terminăm proiectul până vineri. | 14 | ✓ | `Nu │ ·ştiu │ ·dacă │ ·o │ ·să │ ·reuş │ im │ ·să │ ·termin │ ăm │ ·proiectul │ ·până │ ·vineri │ .` |
| Pe malurile Dunării, diminețile aduc mireasma stufului ud. | 13 | ✓ | `Pe │ ·malurile │ ·Dunării │ , │ ·dimine │ ţile │ ·aduc │ ·mire │ asma │ ·stu │ fului │ ·ud │ .` |

## English

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| the | 1 | ✓ | `the` |
| internationalization | 4 | ✓ | `in │ terna │ tion │ alization` |
| doesn't | 4 | ✓ | `do │ es │ n │ 't` |
| Tokenization splits text into pieces. | 11 | ✓ | `T │ ok │ eni │ zation │ ·sp │ li │ ts │ ·text │ ·into │ ·pieces │ .` |
| The quick brown fox jumps over the lazy dog. | 12 | ✓ | `The │ ·quick │ ·brown │ ·fox │ ·jum │ ps │ ·over │ ·the │ ·la │ zy │ ·dog │ .` |
| Romanian uses five letters with diacritics. | 9 | ✓ | `Rom │ anian │ ·uses │ ·five │ ·letters │ ·with │ ·diacri │ tics │ .` |

## Code

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| def get_user_name(user_id: int) -> str: | 16 | ✓ | `def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| for (let i = 0; i < n; i++) { | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| SELECT * FROM users WHERE id = 42; | 15 | ✓ | `SE │ LECT │ ·* │ ·F │ ROM │ ·users │ ·W │ HE │ RE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| if err != nil { return err } | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| <div class="container"> | 9 | ✓ | `< │ div │ ·class │ =" │ con │ tain │ er │ " │ >` |

## Whitespace, symbols, emoji

| Text | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| Anexa nr. 2            Tabelul 3 | 9 | ✓ | `Anexa │ ·nr │ . │ · │ 2 │ ··········· │ ·Tabelul │ · │ 3` |
| →Indentat↵→pe două rânduri | 8 | ✓ | `→ │ In │ den │ tat │ ↵ │ →pe │ ·două │ ·rânduri` |
| Mulțumesc! 😊 | 5 | ✓ | `Mulţumesc │ ! │ ·‹F0›‹9F› │ ‹98› │ ‹8A›` |
| CO₂ și H₂O | 10 | ✓ | `CO │ ‹E2› │ ‹82› │ ‹82› │ ·şi │ ·H │ ‹E2› │ ‹82› │ ‹82› │ O` |
| x² + y² = z² | 8 | ✓ | `x │ ² │ ·+ │ ·y │ ² │ ·= │ ·z │ ²` |
| „citat” – «ghilimele» | 10 | ✓ | `„ │ ci │ tat │ ” │ ·– │ ·« │ gh │ ili │ mele │ »` |
