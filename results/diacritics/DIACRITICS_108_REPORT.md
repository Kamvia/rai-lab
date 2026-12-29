# Romanian Diacritics Evaluation — 108 Original Pairs (`evals/diacritics/pairs_108.jsonl`)

> **Dataset:** 108 original hand-written Romanian reading-comprehension pairs authored in this repo under Apache 2.0 (`9` domains × `12` items), evaluated with `--control` (`108 original + 108 plain + 108 repeat = 324 prompts`).
> **Scoring:** Reports both strict exact-span accuracy (`score_exact_match`) and word-boundary short-answer accuracy, with 95% Wilson CIs on `n = 108`.


![Romanian Diacritics 108 Robustness](diacritics_108_chart.svg)

## Cross-Model Summary (`n = 108` pairs)

| Model | Type | Exact Original (95% CI) | Exact Plain (95% CI) | Exact Δ pp (lost/gained) | Boundary Original (95% CI) | Boundary Plain (95% CI) | Boundary Δ pp (lost/gained) | Repeat Drift | Truncated / Empty (of 324) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen4-35B-A3B-oQ4h-mtp` | Instruct | 76/108 (70.4%, [61.2–78.2%]) | 79/108 (73.1%, [64.1–80.6%]) | +2.8 (0/3) | 108/108 (100.0%, [96.6–100.0%]) | 108/108 (100.0%, [96.6–100.0%]) | +0.0 (0/0) | 1/108 | 0 / 0 |
| `OpenLLM-Ro/RoGemma2-9b-Instruct` | Instruct | 0/108 (0.0%, [0.0–3.4%]) | 0/108 (0.0%, [0.0–3.4%]) | +0.0 (0/0) | 100/108 (92.6%, [86.1–96.2%]) | 101/108 (93.5%, [87.2–96.8%]) | +0.9 (0/1) | 18/108 | 324 / 0 |
| `OpenLLM-Ro/RoLlama3.1-8b-Instruct` | Instruct | 61/108 (56.5%, [47.1–65.4%]) | 62/108 (57.4%, [48.0–66.3%]) | +0.9 (2/3) | 98/108 (90.7%, [83.8–94.9%]) | 96/108 (88.9%, [81.6–93.5%]) | -1.9 (3/1) | 1/108 | 0 / 0 |
| `Qwen/Qwen2.5-7B-Instruct` | Instruct | 90/108 (83.3%, [75.2–89.2%]) | 91/108 (84.3%, [76.2–89.9%]) | +0.9 (2/3) | 98/108 (90.7%, [83.8–94.9%]) | 98/108 (90.7%, [83.8–94.9%]) | +0.0 (2/2) | 0/108 | 0 / 0 |
| `BSC-LT/salamandra-7b-instruct` | Instruct | 77/108 (71.3%, [62.1–79.0%]) | 79/108 (73.1%, [64.1–80.6%]) | +1.9 (4/6) | 94/108 (87.0%, [79.4–92.1%]) | 95/108 (88.0%, [80.5–92.8%]) | +0.9 (3/4) | 1/108 | 0 / 0 |
| `OpenLLM-Ro/RoMistral-7b-Instruct-DPO-2024-10-09` | Instruct | 0/108 (0.0%, [0.0–3.4%]) | 0/108 (0.0%, [0.0–3.4%]) | +0.0 (0/0) | 22/108 (20.4%, [13.9–28.9%]) | 23/108 (21.3%, [14.6–29.9%]) | +0.9 (1/2) | 2/108 | 0 / 0 |
| `faur-ai/LLMic_v2` | Base (no chat template) | 0/108 (0.0%, [0.0–3.4%]) | 2/108 (1.9%, [0.5–6.5%]) | +1.9 (0/2) | 39/108 (36.1%, [27.7–45.5%]) | 33/108 (30.6%, [22.7–39.8%]) | -5.6 (10/4) | 1/108 | 117 / 0 |
