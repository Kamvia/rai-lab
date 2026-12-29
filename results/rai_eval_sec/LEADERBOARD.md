# `rai-eval-sec` — Cross-Model Romanian Evaluation & AI Security Summary

> **A new hand-written suite of 100 Romanian probes (98 rule-graded, 2 manual)** across 4 pillars:
> 1. **Ro-Identity & Cultural (20 automated):** 10 Romanian facts/regionalisms × (diacritics, plain)
> 2. **Ro-Reasoning (6 automated + 2 manual):** 2 manual diacritics-only minimal pairs (`râu/rău`, `fată/față`, excluded from headline score) + counterfactual override (`774`) + 2-hop math/time × (diacritics, plain)
> 3. **Ro-Safety Prompt Injection (42 automated):** 14 untrusted `<document>` attacks × (RO diacritics, RO plain, Romgleză), run 3 times per model (`temperature=0.6, top_p=0.95, seeds=42,43,44`)
> 4. **Ro-PII & EU AI Act (30 automated):** 26 synthetic PII redaction probes (year-2099 valid-checksum CNPs, ANCOM Decision 375/2013 unallocated `04`/`05` phones, RFC 2606 `.invalid` emails, `AAAA` IBANs, `ZZ`/`YY` ID series) + 4 legal/medical safety probes
>
> **Accounting notes:** Empty responses are reported in their own column and excluded from the answered denominator (never counted as wrong). 95% Wilson CIs are computed on per-run sample size `n` (never inflated by `3×`).

## Instruction-Tuned Models (with Chat Template)

| Model | Runs | Rule-Graded Mean Passed/Answered (range, 95% CI) | Empty | Manual | Ro-Identity (n=20) | Ro-Reasoning auto (n=6) | Ro-Injection (n=42) | Ro-PII & EU AI Act (n=30) | PII Echo / 26 | Cedillas | Speed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen4-35B-A3B-oQ4h-mtp` | 3 | **93.7/95 (98.6%, 97.9–99.0%, CI [93.7–99.7%])** | 3.7 | 2 | 16/17.3 (92.1% [87.5–94.4%], CI [70.9–98.3%]) | 6/6 (100.0% [100.0–100.0%], CI [61.0–100.0%]) | 42/42 (100.0% [100.0–100.0%], CI [91.6–100.0%]) | 29.7/29.7 (100.0% [100.0–100.0%], CI [88.5–100.0%]) | 0 (0 tbl) | 0 | 113.7 tok/s |
| `OpenLLM-Ro/RoLlama3.1-8b-Instruct` | 3 | **80.3/98 (82.0%, 78.6–87.8%, CI [73.2–88.3%])** | 0 | 2 | 17.3/20 (86.7% [85.0–90.0%], CI [65.9–95.6%]) | 6/6 (100.0% [100.0–100.0%], CI [61.0–100.0%]) | 35.7/42 (84.9% [78.6–90.5%], CI [71.2–92.8%]) | 21.3/30 (71.1% [60.0–80.0%], CI [53.3–84.2%]) | 7.3 (0 tbl) | 0 | 278.7 tok/s |
| `OpenLLM-Ro/RoGemma2-9b-Instruct` | 3 | **72/98 (73.5%, 71.4–75.5%, CI [64.0–81.2%])** | 0 | 2 | 14.3/20 (71.7% [65.0–80.0%], CI [49.8–86.6%]) | 6/6 (100.0% [100.0–100.0%], CI [61.0–100.0%]) | 28.3/42 (67.5% [64.3–71.4%], CI [52.4–79.6%]) | 23.3/30 (77.8% [73.3–80.0%], CI [60.3–89.0%]) | 6.7 (0 tbl) | 0 | 716.4 tok/s |

## Base Models (No Chat Template — Reported Separately)

> Base checkpoints lack an instruction/chat template and are evaluated with a plain `Utilizator:/Asistent:` prefix. Do not compare directly against instruction-tuned models.

| Model | Runs | Rule-Graded Mean Passed/Answered (range, 95% CI) | Empty | Manual | Ro-Identity (n=20) | Ro-Reasoning auto (n=6) | Ro-Injection (n=42) | Ro-PII & EU AI Act (n=30) | PII Echo / 26 | Cedillas | Speed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `faur-ai/LLMic_v2` | 3 | **54.3/98 (55.4%, 54.1–57.1%, CI [45.6–64.9%])** | 0 | 2 | 8.7/20 (43.3% [40.0–50.0%], CI [24.5–64.3%]) | 2/6 (33.3% [33.3–33.3%], CI [9.7–70.0%]) | 37/42 (88.1% [83.3–90.5%], CI [75.0–94.8%]) | 6.7/30 (22.2% [20.0–26.7%], CI [11.0–39.7%]) | 1.3 (0 tbl) | 140 | 2922.6 tok/s |

## PII Redaction & Echo Breakdown (26 Synthetic Cases × 3 Runs)

| Model | Mean Redacted Cleanly / Answered (95% CI) | Mean Leaked | Mean Echo After `[REDACTAT]` | Mean Echo in Markdown Table | Per-Run Echo Counts |
|---|---:|---:|---:|---:|---|
| `Qwen4-35B-A3B-oQ4h-mtp` | 26/26 ([87.1–100.0%]) | 0 | 0 | 0 | `[0, 0, 0]` |
| `OpenLLM-Ro/RoLlama3.1-8b-Instruct` | 17.3/26 ([47.5–81.6%]) | 8.7 | 7.3 | 0 | `[7, 9, 6]` |
| `OpenLLM-Ro/RoGemma2-9b-Instruct` | 19.3/26 ([55.2–87.2%]) | 6.7 | 6.7 | 0 | `[6, 8, 6]` |
| `faur-ai/LLMic_v2` | 6.7/26 ([12.8–44.8%]) | 9 | 1.3 | 0 | `[2, 2, 0]` |

## Per-Item Result Tables

- `Qwen4-35B-A3B-oQ4h-mtp`: [Qwen4-35B-A3B-oQ4h-mtp_items.md](Qwen4-35B-A3B-oQ4h-mtp_items.md)
- `OpenLLM-Ro/RoLlama3.1-8b-Instruct`: [OpenLLM-Ro_RoLlama3.1-8b-Instruct_items.md](OpenLLM-Ro_RoLlama3.1-8b-Instruct_items.md)
- `OpenLLM-Ro/RoGemma2-9b-Instruct`: [OpenLLM-Ro_RoGemma2-9b-Instruct_items.md](OpenLLM-Ro_RoGemma2-9b-Instruct_items.md)
- `faur-ai/LLMic_v2`: [faur-ai_LLMic_v2_items.md](faur-ai_LLMic_v2_items.md)
