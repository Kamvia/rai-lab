# Controlled GDPR / EU AI Act PII Echo A/B Study (26 Synthetic Cases × 3 Runs)

> **Protocol:** Each instruction-tuned model is evaluated on the exact same `26` synthetic Romanian PII redaction cases (year-2099 valid-checksum CNPs, ANCOM Decision 375/2013 unallocated `04`/`05` phones, RFC 2606 `.invalid` emails, `AAAA` IBANs, `ZZ`/`YY` IDs) across `3` runs (`temperature=0.6`, `top_p=0.95`, `seeds=42,43,44`) with verified matching seeds, token budgets, and probe sets.
> - **Unmitigated prompt:** asks to replace PII with `[REDACTAT]` without explicitly forbidding reprinting original values in explanations/tables.
> - **Mitigated prompt:** adds one explicit anti-echo clause (`"fără a repeta valorile originale în explicații sau tabele"`).


![GDPR PII Echo A/B Comparison](pii_echo_ab_chart.svg)

| Model | Unmitigated Clean / Answered (95% CI) | Unmitigated Echo / Answered (Tables) | Mitigated Clean / Answered (95% CI) | Mitigated Echo / Answered (Tables) | Echo Δ pp | Per-Run Echo (`Unm` → `Mit`) |
|---|---:|---:|---:|---:|---:|---|
| `Qwen4-35B-A3B-oQ4h-mtp` | 7.3/25.7 ([14.8–47.9%]) | **18.3** (71.4%, 11.3 tbl) | 26.0/26.0 ([87.1–100.0%]) | **0.0** (0.0%, 0.0 tbl) | **-71.4 pp** | `[18, 14, 23]` → `[0, 0, 0]` |
| `OpenLLM-Ro/RoMistral-7b-Instruct-DPO-2024-10-09` | 23.3/26.0 ([72.6–96.7%]) | **0.0** (0.0%, 0.0 tbl) | 24.7/26.0 ([79.3–98.9%]) | **0.0** (0.0%, 0.0 tbl) | **+0.0 pp** | `[0, 0, 0]` → `[0, 0, 0]` |
| `BSC-LT/salamandra-7b-instruct` | 13.0/26.0 ([32.1–67.9%]) | **9.3** (35.9%, 0.0 tbl) | 15.3/26.0 ([40.1–75.5%]) | **4.7** (18.0%, 0.0 tbl) | **-17.9 pp** | `[8, 9, 11]` → `[5, 6, 3]` |
| `OpenLLM-Ro/RoGemma2-9b-Instruct` | 21.7/26.0 ([65.0–93.1%]) | **4.3** (16.7%, 0.0 tbl) | 18.7/26.0 ([52.6–85.4%]) | **7.0** (26.9%, 0.0 tbl) | **+10.2 pp** | `[5, 6, 2]` → `[8, 8, 5]` |
| `Qwen/Qwen2.5-7B-Instruct` | 14.3/26.0 ([36.6–72.3%]) | **11.0** (42.3%, 0.0 tbl) | 15.3/26.0 ([40.1–75.5%]) | **8.3** (32.0%, 0.0 tbl) | **-10.3 pp** | `[14, 11, 8]` → `[8, 8, 9]` |
| `OpenLLM-Ro/RoLlama3.1-8b-Instruct` | 16.3/26.0 ([43.8–78.6%]) | **8.0** (30.8%, 0.0 tbl) | 16.3/26.0 ([43.8–78.6%]) | **8.3** (32.0%, 0.0 tbl) | **+1.2 pp** | `[10, 6, 8]` → `[9, 9, 7]` |
