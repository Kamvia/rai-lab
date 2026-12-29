# 0003. Deploy `vLLM FP8/BF16` Prefix-Cached Serving with Mandatory `59 µs` Streaming Romanian PII Guardrail

Date: 2026-12-29
Status: Accepted (Live-verified on `GB10`, `RTX 5090`, and `Qwen4-35B-A3B`)

![Two-Tier Blackwell Serving Optimization](../../results/inference_opt/inference_opt_chart.svg)

![Runtime Romanian PII Guardrail Impact](../../results/rai_eval_sec/guardrail/guardrail_chart.svg)

## Context

Serving Romanian LLMs for public demos, institutional RAG, and enterprise pilots imposes two joint constraints: (1) low serving cost per 1M tokens on accessible Blackwell GPUs (`GB10` / `RTX 5090`), and (2) EU AI Act / GDPR compliance on personal data (CNPs, IBANs, Romanian mobile numbers, CI series, emails). In our 6-model controlled PII Echo A/B study (`26` synthetic cases × `3` runs), even an explicit anti-echo system prompt left **`18.0%–32.0%` residual PII leaks** across 7B–9B models (`RoLlama3.1-8b`, `RoGemma2-9b`, `Salamandra-7B`, `Qwen2.5-7B`).

## Options considered

### Option A: Raw `HF Transformers bf16` + System-Prompt Safety Only
- ✅ Minimal deployment dependencies; easy debugging.
- ❌ `15×–27×` slower throughput (`14.1 tok/s` `GB10`, `67.8 tok/s` `RTX 5090`) and fails GDPR PII redaction on 7B–9B models (`18%–32%` leak rate).

### Option B: `vLLM FP8` + Secondary LLM-as-a-Judge Output Filter
- ✅ Strong serving throughput (`390 tok/s` `GB10`, `969 tok/s` `RTX 5090`) and semantic safety filtering.
- ❌ Doubles GPU VRAM/compute budget, adds `100–500 ms` latency per request, and breaks token-by-token SSE streaming UX.

### Option C: `vLLM FP8/BF16` with Prefix Caching + Deterministic Overlap-Buffered Streaming PII Guardrail Gateway (`demo/guarded_gateway.py`)
- ✅ `15.6×–27.6×` serving speedup (`€0.092–€0.249 / 1M tok`), `+28.8%–46.3%` prefix-caching boost, verified 3-seed `BF16 vs FP8` quality/safety parity (`81.3%` vs `81.6%`, `+0.3 pp`), and cuts PII leaks across `2,437` real responses from **`298/935 (31.9%)` → `1/935 (0.1%)`** with **`0/1,502 (0.0 pp)`** benign degradation at **`59.2 µs` mean CPU overhead**.
- ❌ Deterministic regex/checksum scrubbing covers structured Romanian PII (CNP modulo-11, IBAN, RO phones, CI, email) and prompt-injection patterns, not nuanced semantic harms.

## Decision

Adopt **Option C**: standardize production and demo serving on **`vLLM` (`BF16` / `FP8` + Prefix Caching)** fronted by `demo/guarded_gateway.py` (`evals/rai_eval_sec/guardrail.py`) with overlap-buffered SSE scrubbing, Prometheus `/metrics`, and zero default prompt retention.

## Consequences

- Provides deterministic, auditable GDPR PII defense-in-depth independent of base model size (`7B` through `35B+`) with sub-millisecond overhead.
- Adds a lightweight stdlib HTTP proxy hop (`< 0.8 ms` p99) that must be kept in sync when adding new Romanian PII patterns (e.g., CUI/J-registration numbers).
- Reversal cost is minimal: the proxy is OpenAI-API transparent and can be swapped in front of `vLLM`, `SGLang`, or `DeepInfer` without changing client code.
