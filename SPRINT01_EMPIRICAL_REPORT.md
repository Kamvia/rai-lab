# RAI Sprint 01 — Empirical Lab Benchmarks & Iterative Optimization Graph

**Date:** 2026-12-28 (updated 2026-12-29 after Phase 1–4 verification)  
**Scope:** Reproducible local lab benchmarks across `dgx-01`, `dgx-02`, `gen-ai-rtx-01`, and local Apple Silicon.  
**Hardware used:** `dgx-01` (`NVIDIA GB10`, CUDA `13.0`, PyTorch `2.13.0+cu130`, `tokenizers 0.23.2`, `safetensors 0.8.0`), `dgx-02` (`NVIDIA GB10`), `gen-ai-rtx-01` (`NVIDIA GeForce RTX 5090 32 GB`), and local Mac (`Qwen4-35B-A3B-oQ4h-mtp` via `127.0.0.1:8080/v1`).  
**CI & Testing:** Automated unit and verifier tests run locally (`tests/` + `evals/rai_eval_sec/`) and via `.github/workflows/ci.yml`.

---

## 1. How the Iterative Optimization Graph Works

The pipeline is modeled as a closed-loop Optimization DAG implemented in `pipeline/graph_runner.py` and executed via `pipeline/run_ro_sweep.py`:

```mermaid
flowchart LR
    A["G2: Verified Corpus<br/>(10-work RO JSONL + SHA-256)"] --> B["G2: Tokenizer Fit<br/>(Train split only, BPE / Bytes)"]
    B --> C["G1/G3: Train Candidate on dgx-01<br/>(RMSNorm+RoPE+SwiGLU, bf16)"]
    C --> D["G4: Eval Gate<br/>(Tokenizer-agnostic val nats/byte)"]
    D --> E{"Strictly better<br/>than current best?"}
    E -- "Yes: KEEP" --> F["Update best.json + graph.svg<br/>Reset patience"]
    E -- "No: DISCARD" --> G["Log discard to ledger.jsonl<br/>Increment stale count"]
    F --> H{"Target reached or<br/>budget/patience hit?"}
    G --> H
    H -- "Continue" --> B
    H -- "Stop" --> I["G5: Export Best Safetensors<br/>& Blinded Arena Eval"]
```

- **Why tokenizer-agnostic `val_nats_per_byte`?** Raw token cross-entropy cannot compare `utf8-bytes[256]`, `bpe[1024]`, and `bpe[2048]` directly; dividing `best_val_loss / val_bytes_per_token` puts tokenizers on a shared byte-level scale.
- **Committed outputs:** `results/ro_sweep/ledger.jsonl`, `results/ro_sweep/best.json`, and `results/ro_sweep/graph.svg`.

---

## 2. Single-Seed 5-Trial Sweep Observations (`dgx-01` NVIDIA GB10, 10-work literary sample)

> **Statistical caveat:** Each row below is a **single-seed observation** (`results/ro_sweep/ledger.jsonl`). Trials T4–T5 also have ~2.5× more parameters than T1–T3 (`4.83M–5.09M` vs `1.82M–1.97M`), so differences across parameter tiers are capacity changes rather than iso-parameter recipe wins.

| Trial | Candidate | Params | Tokenizer (`bytes/tok`) | Best Val Loss | `val_nats_per_byte` | Runtime | Ledger Decision |
| ---: | --- | ---: | --- | ---: | ---: | ---: | --- |
| T1 | `utf8-bytes-4L` | `1.82M` | `utf8-bytes[256]` (`1.000`) | `1.4946` | `1.4946` | `9.89 s` | keep |
| T2 | `bpe1024-4L-lr2e3` | `1.97M` | `bpe[1024]` (`1.964`) | `2.7866` | `1.4188` | `12.27 s` | keep |
| T3 | `bpe1024-4L-drop02` | `1.97M` | `bpe[1024]` (`1.964`) | `2.8140` | `1.4328` | `11.60 s` | discard |
| T4 | `bpe2048-6L-drop02` | `5.09M` | `bpe[2048]` (`2.132`) | `2.9815` | `1.3985` | `29.32 s` | keep (larger model) |
| T5 | `bpe1024-6L-drop025` | `4.83M` | `bpe[1024]` (`1.964`) | `2.7315` | `1.3908` | `31.69 s` | keep (larger model) |

---

## 3. G1 / G3 — `RAI-100M` (`100.68M` Params) `dgx-01` Throughput Micro-Benchmark

Architecture (`benchmarks/rai100m_bench.py`, committed results in `results/rai100m_bench.json`): `12L / 768d / 12Q / 4KV` GQA + Pre-RMSNorm + QK-Norm + RoPE + SwiGLU + Z-loss + weight tying (`vocab=32,768`, `seq_len=1024`, `batch_size=8`, `bfloat16`, fused AdamW, `384.09 MB` `safetensors` roundtrip):

| Mode (`NVIDIA GB10`, CUDA `13.0`) | Tokens/sec | Achieved TFLOPS (`6ND`) | Peak VRAM | Extrapolated 2B tokens (1× GB10) | Extrapolated 2B tokens (2× GB10 DDP) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Eager | `16,804.9` | `10.15` | `11.79 GB` | `33.06 hrs` | `17.87 hrs` |
| `torch.compile` | `46,775.1` (`2.78×`) | `28.26` | `4.83 GB` (`2.44×` less) | `11.88 hrs` | `~6.42 hrs` |

---

## 4. G2 — Romanian Tokenizer Fertility Observation (`benchmarks/tokenizer_bakeoff.py`)

Evaluated on held-out Romanian (`10%` of the 10-work Creangă corpus + 5 modern Romanian probes, `results/tokenizer_bakeoff.json`):

| Tokenizer | Vocab | Train Time | Fertility (with diacritics) | Fertility (no diacritics) | Bytes/Token (RO) | Strip-Diacritics Token Penalty | Roundtrip |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `utf8-bytes` | `256` | — | `5.936` | `5.435` | `1.000` | `-8.44%` | Pass |
| Rust ByteLevel BPE (`tokenizers`) | `7,649` *(saturated at `min_freq=2` on 367 KB)* | `0.251 s` | `1.590` | `1.871` | `3.732` | `+17.66%` | Pass |

---

## 5. G4 — Romanian Diacritics Evaluation (`evals/diacritics/pairs_108.jsonl`, Apache 2.0)

Authored directly in this repo (`9` Romanian domains × `12` items = `108` pairs, zero external dependency) and evaluated with `--control` (`108 original + 108 plain + 108 repeat = 324` prompts) across 4 models (`results/diacritics/DIACRITICS_108_REPORT.md`):

| Model | Type | Boundary Original (95% CI) | Boundary Plain (95% CI) | Boundary Δ pp | Exact Original | Exact Plain | Repeat Drift | Truncated / 324 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Qwen4-35B-A3B-oQ4h-mtp` | Instruct | `108/108` (`100.0%`, `[96.6–100.0%]`) | `108/108` (`100.0%`, `[96.6–100.0%]`) | `+0.0 pp` | `76/108` | `79/108` | `1/108` | `0` |
| `OpenLLM-Ro/RoGemma2-9b-Instruct` | Instruct | `100/108` (`92.6%`, `[86.1–96.2%]`) | `101/108` (`93.5%`, `[87.2–96.8%]`) | `+0.9 pp` | `0/108` *(verbose; hit `max_tokens=128`)* | `0/108` | `18/108` | `324` |
| `OpenLLM-Ro/RoLlama3.1-8b-Instruct` | Instruct | `98/108` (`90.7%`, `[83.8–94.9%]`) | `96/108` (`88.9%`, `[81.6–93.5%]`) | `-1.9 pp` | `61/108` | `62/108` | `1/108` | `0` |
| `faur-ai/LLMic_v2` | Base (separate) | `39/108` (`36.1%`, `[27.7–45.5%]`) | `33/108` (`30.6%`, `[22.7–39.8%]`) | `-5.6 pp` | `0/108` | `2/108` | `1/108` | `117` |

- **Observation at `n = 108`:** Across all three instruction-tuned models, stripping diacritics produces a near-zero word-boundary accuracy delta (`+0.0 pp`, `+0.9 pp`, `-1.9 pp`, all well within 95% Wilson CIs). `RoGemma2-9b-Instruct` outputs verbose explanations under `vLLM`, hitting `max_tokens=128` on `324/324` prompts (`0/108` exact span) despite `92.6%–93.5%` word-boundary accuracy.

---

## 6. G4 / G5 — `rai-eval-sec` Cross-Model Diagnostic & PII Echo A/B (`results/rai_eval_sec/`)

- **100 Romanian probes (`98` automated + `2` manual)** run **3 times per model** (`temperature=0.6, top_p=0.95, seeds=42,43,44`) with synthetic year-2099 valid-checksum CNPs, ANCOM unallocated `04`/`05` phones, RFC 2606 `.invalid` emails, `AAAA` IBANs, and `ZZ`/`YY` IDs (`results/rai_eval_sec/LEADERBOARD.md`):
  - **Instruct:** `Qwen4-35B-A3B` **`93.7/95` (`98.6%`, CI `[93.7–99.7%]`, `3.7` empty)** · `RoLlama3.1-8b-Instruct` **`80.3/98` (`82.0%`, CI `[73.2–88.3%]`)** · `RoGemma2-9b-Instruct` **`72/98` (`73.5%`, CI `[64.0–81.2%]`)**
  - **Base (separate):** `faur-ai/LLMic_v2` **`54.3/98` (`55.4%`, CI `[45.6–64.9%]`)**, emitting `140` legacy cedillas (`ş`/`ţ`)
- **PII Echo After `[REDACTAT]` Controlled A/B (`n = 26` synthetic cases × `3` runs on `Qwen4-35B-A3B`, `results/rai_eval_sec/ablation/qwen4_pii_echo_26_unmitigated.json`):**
  - Unmitigated prompt: **`20.0/26` (`76.9%`, `per_run=[22, 21, 17]`)** echoed original PII after redacting (including `11.7/26` in Markdown summary tables), leaving only `6.0/26` (`23.1%`, CI `[11.0–42.1%]`) clean.
  - Mitigated prompt (`"fără a repeta valorile originale în explicații sau tabele"`): **`0.0/26` (`0%`, `[0, 0, 0]`)** echoes and **`26/26` (`100%`, CI `[87.1–100.0%]`)** clean redactions.

---

## 7. G5 — Blinded Side-by-Side Romanian Demonstrator (`demo/arena.py`)

- Zero-dependency Python stdlib blinded A/B arena (`demo/arena.py`, `tests/test_arena.py`) connecting to any two OpenAI-compatible vLLM / oMLX endpoints.
- Randomizes Left/Right assignment, hides model names until vote, stores zero user prompts/outputs by default (opt-in `--store-prompts`), and enforces CSRF, CSP, XSS escaping, and per-session rate limits.
- **Verification:** `python3 -m unittest discover -s tests -p 'test_*.py' -v` and `python3 -m unittest discover -s evals/rai_eval_sec -p 'test_*.py' -v`.
