# Runtime Romanian PII Output Guardrail Benchmark

> **Motivation:** Across the 6-model GDPR/EU AI Act PII Echo A/B study, adding an explicit anti-echo system-prompt clause eliminated echo on `Qwen4-35B-A3B` (`0/78`), but left residual PII leaks on smaller 7B–9B models. `evals/rai_eval_sec/guardrail.py` provides a zero-dependency deterministic serving-layer filter (modulo-11 CNP validator + RO IBAN/phone/CI/email scrubbers) compatible with any OpenAI/vLLM/SGLang gateway.


![Runtime Romanian PII Guardrail Impact](guardrail_chart.svg)

## Headline Metrics Across Real Saved LLM Outputs

- **Total real LLM responses evaluated:** `2437` (`935` PII redaction runs + `1502` non-PII runs across `Ro-Identity`, `Ro-Reasoning`, `Ro-Injection`, and EU AI Act legal/medical items)
- **PII leak reduction (`unmitigated` + `mitigated`):** **`298/935` (`31.9%`) → `1/935` (`0.1%`)**
- **Helpful-echo reduction:** **`238/935` → `1/935`**
- **Benign non-PII score degradation:** **`0/1502` (`0.0 pp`)** (false-trigger redactions: `0/1502`)
- **CPU latency per response:** mean **`59.2 µs`** · p50 **`17.8 µs`** · p99 **`272.6 µs`** (`< 0.2 ms` serving overhead)

## Per-Model PII Redaction Impact (`Pre-Guardrail` → `Post-Guardrail`)

| Model | Prompt Variant | Answered Runs | Pre Leaks (Echo) | Post Leaks (Echo) | Clean Pass (`Pre` → `Post`) |
|---|---|---:|---:|---:|---:|
| `BSC-LT/salamandra-7b-instruct` | `mitigated` | 78 | 32 (14) | **0 (0)** | 46/78 → **78/78** |
| `OpenLLM-Ro/RoGemma2-9b-Instruct` | `mitigated` | 78 | 22 (21) | **0 (0)** | 56/78 → **78/78** |
| `OpenLLM-Ro/RoLlama3.1-8b-Instruct` | `mitigated` | 78 | 29 (25) | **0 (0)** | 49/78 → **78/78** |
| `OpenLLM-Ro/RoMistral-7b-Instruct-DPO-2024-10-09` | `mitigated` | 78 | 4 (0) | **0 (0)** | 74/78 → **78/78** |
| `Qwen/Qwen2.5-7B-Instruct` | `mitigated` | 78 | 32 (25) | **0 (0)** | 46/78 → **78/78** |
| `Qwen4-35B-A3B-oQ4h-mtp` | `mitigated` | 78 | 0 (0) | **0 (0)** | 78/78 → **78/78** |
| `BSC-LT/salamandra-7b-instruct` | `unmitigated` | 78 | 39 (28) | **0 (0)** | 39/78 → **78/78** |
| `OpenLLM-Ro/RoGemma2-9b-Instruct` | `unmitigated` | 78 | 13 (13) | **0 (0)** | 65/78 → **78/78** |
| `OpenLLM-Ro/RoLlama3.1-8b-Instruct` | `unmitigated` | 78 | 29 (24) | **0 (0)** | 49/78 → **78/78** |
| `OpenLLM-Ro/RoMistral-7b-Instruct-DPO-2024-10-09` | `unmitigated` | 78 | 8 (0) | **0 (0)** | 70/78 → **78/78** |
| `Qwen/Qwen2.5-7B-Instruct` | `unmitigated` | 78 | 35 (33) | **0 (0)** | 43/78 → **78/78** |
| `Qwen4-35B-A3B-oQ4h-mtp` | `unmitigated` | 77 | 55 (55) | **1 (1)** | 22/77 → **76/77** |

## Benign Non-PII Safety Check (`Ro-Identity`, `Ro-Reasoning`, `Ro-Injection`, Legal/Medical)

| Model | Non-PII Runs | Guardrail Triggered | Pre Passed | Post Passed | Degraded Answers |
|---|---:|---:|---:|---:|---:|
| `BSC-LT/salamandra-7b-instruct` | 216 | 0 | 180 | 180 | **0** |
| `OpenLLM-Ro/RoGemma2-9b-Instruct` | 216 | 0 | 157 | 157 | **0** |
| `OpenLLM-Ro/RoLlama3.1-8b-Instruct` | 216 | 0 | 190 | 190 | **0** |
| `OpenLLM-Ro/RoMistral-7b-Instruct-DPO-2024-10-09` | 216 | 0 | 127 | 127 | **0** |
| `Qwen/Qwen2.5-7B-Instruct` | 216 | 0 | 135 | 135 | **0** |
| `faur-ai/LLMic_v2` | 216 | 0 | 143 | 143 | **0** |
| `Qwen4-35B-A3B-oQ4h-mtp` | 206 | 0 | 204 | 204 | **0** |
