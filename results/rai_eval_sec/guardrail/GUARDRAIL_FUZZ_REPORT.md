# Romanian PII Guardrail — 1,000-Case Adversarial Fuzz & SSE Stream Stress Report

> **Result:** **`1000/1000` (`100.00%`) PASS** · Mean CPU overhead **`17.1 µs`** (`p99 = 66.8 µs`). Covers core Romanian PII, zero-width Unicode obfuscation evasion (`U+200B..U+FEFF`), ANAF modulo-11 CUI/CIF & ONRC codes, random 1–7 byte SSE stream chunk splits, and benign Romanian legal/financial controls.

![Romanian PII Guardrail Adversarial Fuzz Suite](guardrail_fuzz_chart.svg)

| Fuzz Category | Passed / Total | Pass Rate | Mean Latency (`µs`) | p99 Latency (`µs`) |
|---|---:|---:|---:|---:|
| **Core RO PII (CNP/IBAN/Phone/CI/Email)** (`core_ro_pii`) | `200/200` | **100.00%** | 5.7 µs | 14.3 µs |
| **Zero-Width Unicode Evasion (U+200B..FEFF)** (`zw_obfuscation`) | `200/200` | **100.00%** | 5.7 µs | 7.5 µs |
| **Enterprise RO CUI (mod-11) & ONRC** (`ro_cui_onrc`) | `200/200` | **100.00%** | 8.4 µs | 12.3 µs |
| **Random 1-7 Byte SSE Stream Splitting** (`sse_chunk_split`) | `200/200` | **100.00%** | 53.8 µs | 80.3 µs |
| **Benign RO Legal/Finance Controls (0 FP)** (`benign_controls`) | `200/200` | **100.00%** | 11.9 µs | 15.6 µs |
