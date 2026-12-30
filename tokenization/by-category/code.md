# Code

Every tokenizer on the same text, fewest tokens first. [All tokenizers](../README.md)

Pieces: `·` space · `↵` newline · `→` tab · `‹C8›` byte that is only part of a character · `⟦..⟧` roen clitic unit · `│` separates tokens. Exact: ✓ decodes back to the same text (after NFC, with ş/ș and ţ/ț as one letter), ✗ something is lost (for example whitespace).

## def get_user_name(user_id: int) -> str:

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 9 | ✓ | `def·get │ _user │ _name │ (user │ _id: │ ·int │ )·-> │ ·str │ :` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 12 | ✓ | `def │ ·get │ _user │ _name │ (user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 12 | ✓ | `def │ ·get_ │ user │ _name │ ( │ user │ _id │ : │ ·int │ )·-> │ ·str │ :` |
| [roen-128k](../tokenizers/roen-128k.md) | 14 | ✓ | `def │ ·get │ _ │ user │ _name │ ( │ user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 14 | ✓ | `def │ ·get │ _ │ user │ _name │ ( │ user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-96k](../tokenizers/roen-96k.md) | 15 | ✓ | `def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 15 | ✓ | `def │ ·get │ _ │ user │ _name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 15 | ✓ | `def │ ·get │ _ │ user │ _name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 15 | ✓ | `def │ ·get │ _ │ user │ _name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 15 | ✓ | `def │ ·get │ _ │ user │ _name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-64k](../tokenizers/roen-64k.md) | 16 | ✓ | `def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 16 | ✓ | `def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 16 | ✓ | `def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 16 | ✓ | `·def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 16 | ✓ | `def │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 17 | ✓ | `de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·int │ ) │ ·-> │ ·str │ :` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 17 | ✓ | `de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 18 | ✓ | `·de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 18 | ✓ | `·de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 18 | ✓ | `·de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 18 | ✓ | `·de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 18 | ✓ | `·de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ id │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 19 | ✓ | `de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ i │ d │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 19 | ✓ | `de │ f │ ·get │ _ │ user │ _ │ name │ ( │ user │ _ │ i │ d │ : │ ·in │ t │ ) │ ·-> │ ·str │ :` |

## for (let i = 0; i < n; i++) {

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `for·( │ let │ ·i·= │ · │ 0 │ ;·i·< │ ·n │ ;·i │ ++) │ ·{` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 11 | ✓ | `for │ ·( │ let │ ·i·=· │ 0 │ ;·i │ ·< │ ·n │ ;·i │ ++) │ ·{` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 15 | ✓ | `·for │ ·( │ let │ ·i │ ·= │ ·0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 15 | ✓ | `·for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 15 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++) │ ·{` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ + │ +) │ ·{` |
| [roen-64k](../tokenizers/roen-64k.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ + │ +) │ ·{` |
| [roen-96k](../tokenizers/roen-96k.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ + │ +) │ ·{` |
| [roen-128k](../tokenizers/roen-128k.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 16 | ✓ | `·for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 16 | ✓ | `for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 16 | ✓ | `·for │ ·( │ let │ ·i │ ·= │ · │ 0 │ ; │ ·i │ ·< │ ·n │ ; │ ·i │ ++ │ ) │ ·{` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 19 | ✓ | `·for │ ·( │ let │ · │ i │ ·= │ · │ 0 │ ; │ · │ i │ ·< │ ·n │ ; │ · │ i │ ++ │ ) │ ·{` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 20 | ✓ | `·for │ ·( │ let │ · │ i │ ·= │ · │ 0 │ ; │ · │ i │ ·< │ ·n │ ; │ · │ i │ ++ │ ) │ · │ {` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 22 | ✓ | `for │ ·( │ le │ t │ · │ i │ ·= │ · │ 0 │ ; │ · │ i │ ·< │ · │ n │ ; │ · │ i │ ++ │ ) │ · │ {` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 22 | ✓ | `for │ ·( │ le │ t │ · │ i │ ·= │ · │ 0 │ ; │ · │ i │ ·< │ · │ n │ ; │ · │ i │ ++ │ ) │ · │ {` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 22 | ✓ | `for │ ·( │ le │ t │ · │ i │ ·= │ · │ 0 │ ; │ · │ i │ ·< │ · │ n │ ; │ · │ i │ ++ │ ) │ · │ {` |

## SELECT * FROM users WHERE id = 42;

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 9 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·=· │ 42 │ ;` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 10 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 42 │ ;` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 10 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 42 │ ;` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 11 | ✓ | `·SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 11 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 11 | ✓ | `·SELECT │ ·* │ ·FROM │ ·users │ ·WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-128k](../tokenizers/roen-128k.md) | 12 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·W │ HERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 12 | ✓ | `SELECT │ ·* │ ·FROM │ ·users │ ·W │ HERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-96k](../tokenizers/roen-96k.md) | 13 | ✓ | `SE │ LECT │ ·* │ ·FROM │ ·users │ ·W │ HERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 13 | ✓ | `SE │ LECT │ ·* │ ·FROM │ ·users │ ·W │ HERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 13 | ✓ | `SE │ LECT │ ·* │ ·FROM │ ·users │ ·W │ HERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 13 | ✓ | `SE │ LECT │ ·* │ ·FROM │ ·users │ ·W │ HERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 13 | ✓ | `SE │ LECT │ ·* │ ·FROM │ ·users │ ·W │ HERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 13 | ✓ | `·SE │ LECT │ ·* │ ·F │ ROM │ ·users │ ·W │ H │ ERE │ ·id │ ·= │ ·42 │ ;` |
| [roen-64k](../tokenizers/roen-64k.md) | 14 | ✓ | `SE │ LECT │ ·* │ ·FROM │ ·users │ ·W │ HE │ RE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 14 | ✓ | `· │ SEL │ ECT │ ·* │ ·FROM │ ·users │ · │ WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 14 | ✓ | `· │ SEL │ ECT │ ·* │ ·FROM │ ·users │ · │ WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 15 | ✓ | `· │ SEL │ ECT │ ·* │ ·F │ ROM │ ·users │ · │ WHERE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 15 | ✓ | `SE │ LECT │ ·* │ ·F │ ROM │ ·users │ ·W │ HE │ RE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 15 | ✓ | `SE │ LECT │ ·* │ ·F │ ROM │ ·users │ ·W │ HE │ RE │ ·id │ ·= │ · │ 4 │ 2 │ ;` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 15 | ✓ | `SE │ LE │ CT │ ·* │ ·F │ ROM │ ·users │ ·W │ HE │ RE │ ·id │ ·= │ · │ 42 │ ;` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 17 | ✓ | `SEL │ ECT │ · │ * │ ·FROM │ · │ users │ · │ WHERE │ · │ i │ d │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 18 | ✓ | `SEL │ ECT │ · │ * │ · │ FROM │ ·user │ s │ · │ WHERE │ · │ i │ d │ ·= │ · │ 4 │ 2 │ ;` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 18 | ✓ | `SEL │ ECT │ · │ * │ · │ FROM │ · │ users │ · │ WHERE │ · │ i │ d │ ·= │ · │ 4 │ 2 │ ;` |

## if err != nil { return err }

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 8 | ✓ | `·if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 8 | ✓ | `if │ ·err │ ·!= │ ·nil │ ·{ │ ·return │ ·err │ ·}` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 9 | ✓ | `if │ ·err │ ·!= │ ·n │ il │ ·{ │ ·return │ ·err │ ·}` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 9 | ✓ | `if │ ·err │ ·!= │ ·n │ il │ ·{ │ ·return │ ·err │ ·}` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 9 | ✓ | `if │ ·err │ ·!= │ ·n │ il │ ·{ │ ·return │ ·err │ ·}` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 11 | ✓ | `·if │ ·er │ r │ ·!= │ · │ nil │ ·{ │ ·return │ ·er │ r │ ·}` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 12 | ✓ | `if │ ·er │ r │ ·! │ = │ ·ni │ l │ ·{ │ ·return │ ·er │ r │ ·}` |
| [roen-128k](../tokenizers/roen-128k.md) | 12 | ✓ | `if │ ·er │ r │ ·! │ = │ ·nil │ ·{ │ ·return │ ·er │ r │ · │ }` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 12 | ✓ | `·if │ ·err │ · │ ! │ = │ ·ni │ l │ ·{ │ ·return │ ·err │ · │ }` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 12 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ ·}` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 12 | ✓ | `·if │ ·er │ r │ ·! │ = │ · │ nil │ ·{ │ ·return │ ·er │ r │ ·}` |
| [roen-64k](../tokenizers/roen-64k.md) | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| [roen-96k](../tokenizers/roen-96k.md) | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 13 | ✓ | `if │ ·er │ r │ ·! │ = │ ·n │ il │ ·{ │ ·return │ ·er │ r │ · │ }` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 14 | ✓ | `·if │ ·e │ rr │ · │ ! │ = │ ·ni │ l │ ·{ │ ·return │ ·e │ rr │ · │ }` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 15 | ✓ | `·if │ ·e │ rr │ · │ ! │ = │ ·ni │ l │ · │ { │ ·return │ ·e │ rr │ · │ }` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 19 | ✓ | `if │ · │ er │ r │ · │ ! │ = │ · │ n │ i │ l │ · │ { │ ·return │ · │ er │ r │ · │ }` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 19 | ✓ | `if │ · │ er │ r │ · │ ! │ = │ · │ n │ i │ l │ · │ { │ ·return │ · │ er │ r │ · │ }` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 19 | ✓ | `if │ · │ er │ r │ · │ ! │ = │ · │ n │ i │ l │ · │ { │ ·return │ · │ er │ r │ · │ }` |

## <div class="container">

| Tokenizer | Tokens | Exact | Pieces |
|---|---:|:-:|---|
| [roen-en-sb-200k](../tokenizers/roen-en-sb-200k.md) | 4 | ✓ | `<div │ ·class=" │ container │ ">` |
| [superbpe-olmo2-200k](../tokenizers/superbpe-olmo2-200k.md) | 4 | ✓ | `< │ div·class=" │ container │ ">` |
| [llama-3.1-128k](../tokenizers/llama-3-1-128k.md) | 5 | ✓ | `<div │ ·class │ =" │ container │ ">` |
| [mistral-tekken-131k](../tokenizers/mistral-tekken-131k.md) | 5 | ✓ | `<div │ ·class │ =" │ container │ ">` |
| [qwen3-152k](../tokenizers/qwen3-152k.md) | 5 | ✓ | `<div │ ·class │ =" │ container │ ">` |
| [bpe-64k-ro70](../tokenizers/bpe-64k-ro70.md) | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |
| [bpe-96k-ro70](../tokenizers/bpe-96k-ro70.md) | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |
| [roen-code-math-96k](../tokenizers/roen-code-math-96k.md) | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |
| [bpe-128k-ro70](../tokenizers/bpe-128k-ro70.md) | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |
| [roen-code-math-128k](../tokenizers/roen-code-math-128k.md) | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |
| [salamandra-2b-256k](../tokenizers/salamandra-2b-256k.md) | 6 | ✓ | `·< │ div │ ·class │ =" │ container │ ">` |
| [gemma-2-256k](../tokenizers/gemma-2-256k.md) | 6 | ✓ | `< │ div │ ·class │ =" │ container │ ">` |
| [umt5-256k](../tokenizers/umt5-256k.md) | 6 | ✓ | `·< │ div │ ·class │ =" │ container │ ">` |
| [neurograf-80k](../tokenizers/neurograf-80k.md) | 7 | ✓ | `< │ div │ ·class │ =" │ conta │ iner │ ">` |
| [roen-96k](../tokenizers/roen-96k.md) | 7 | ✓ | `< │ div │ ·class │ =" │ con │ tainer │ ">` |
| [roen-uni-96k](../tokenizers/roen-uni-96k.md) | 7 | ✓ | `< │ div │ ·class │ =" │ container │ " │ >` |
| [roen-128k](../tokenizers/roen-128k.md) | 7 | ✓ | `< │ div │ ·class │ =" │ con │ tainer │ ">` |
| [roen-spm-128k](../tokenizers/roen-spm-128k.md) | 7 | ✓ | `·< │ div │ ·class │ =" │ container │ " │ >` |
| [roen-uni-128k](../tokenizers/roen-uni-128k.md) | 7 | ✓ | `< │ div │ ·class │ =" │ container │ " │ >` |
| [roen-bpe80m-128k](../tokenizers/roen-bpe80m-128k.md) | 7 | ✓ | `< │ div │ ·class │ =" │ con │ tainer │ ">` |
| [roen-sb-128k](../tokenizers/roen-sb-128k.md) | 7 | ✓ | `< │ div │ ·class │ =" │ con │ tainer │ ">` |
| [xlm-r-250k](../tokenizers/xlm-r-250k.md) | 7 | ✓ | `·< │ div │ ·class │ =" │ conta │ iner │ ">` |
| [roen-bpe80m-96k](../tokenizers/roen-bpe80m-96k.md) | 8 | ✓ | `< │ div │ ·class │ =" │ con │ tainer │ " │ >` |
| [roen-sb80m-128k](../tokenizers/roen-sb80m-128k.md) | 8 | ✓ | `< │ div │ ·class │ =" │ con │ tainer │ " │ >` |
| [roen-ent-sb-128k (clitic units + multi-word)](../tokenizers/roen-ent-sb-128k-clitic-units-multi-word.md) | 8 | ✓ | `< │ div │ ·class │ =" │ con │ tainer │ " │ >` |
| [roen-64k](../tokenizers/roen-64k.md) | 9 | ✓ | `< │ div │ ·class │ =" │ con │ tain │ er │ " │ >` |
| [roen-spm-64k](../tokenizers/roen-spm-64k.md) | 9 | ✓ | `·< │ div │ ·class │ =" │ cont │ a │ iner │ " │ >` |
| [roen-uni-64k](../tokenizers/roen-uni-64k.md) | 9 | ✓ | `< │ div │ ·class │ =" │ con │ tain │ er │ " │ >` |
| [roen-bpe80m-64k](../tokenizers/roen-bpe80m-64k.md) | 9 | ✓ | `< │ div │ ·class │ =" │ con │ tain │ er │ " │ >` |
| [roen-ent-64k (clitic units)](../tokenizers/roen-ent-64k-clitic-units.md) | 9 | ✓ | `< │ div │ ·class │ =" │ con │ tain │ er │ " │ >` |
| [roen-spm-96k](../tokenizers/roen-spm-96k.md) | 9 | ✓ | `·< │ div │ ·class │ =" │ cont │ a │ iner │ " │ >` |
