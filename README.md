# `rai-lab` — Open Romanian LLM Pretraining, Serving & Security Lab (Apache 2.0)

Open-source engineering workspace tracking from-scratch Romanian language model pretraining, scaling experiments, architecture/tokenizer ablations, serving benchmarks, and a hand-written Romanian evaluation & AI security diagnostic suite (`rai-eval-sec`) across a 3-node GPU homelab (`2× NVIDIA DGX Spark GB10`, `NVIDIA RTX 5090 32 GB`, `Apple Silicon`).

> **Hard Policy:** Zero model weights (`.safetensors`/`.bin`), zero raw datasets, zero secrets, and zero real PII in Git. All checkpoints use `safetensors` + SHA-256 verification.
> **Scope Note (Base Pretraining):** Pretraining checkpoints (`RAI-42M / 100M / 300M`) are experimental Wikipedia-only Romanian base LMs (`rowiki-20251229`, no SFT / chat alignment).
> **License:** Code, evaluation suites, and reports are licensed under **Apache 2.0** (`LICENSE`). Romanian Wikipedia derived manifests reference `rowiki-20251229` (`CC BY-SA 4.0`).

## Key Modules

| Directory | Purpose |
|---|---|
| `overnight/` | From-scratch Romanian pretraining (`RAI-42M / 100M / 300M`), WSD annealing + 61-fact held-out eval, iso-article 3-seed tokenizer ablation, matched-compute `Dense-GQA` vs `Hybrid-SWA` vs `Hybrid-ShortConv` proxy ablation (`arch_proxy_ablation.py`), `dgx-02` 3-seed optimization graph, and HF `Qwen3ForCausalLM` exporter |
| `evals/rai_eval_sec/` | **Hand-written suite of 100 Romanian probes (98 rule-graded, 2 manual)** across Ro-Identity (`20`), Ro-Reasoning (`6+2`), Ro-Injection (`42`), and synthetic Ro-PII / EU AI Act safety (`30`) — evaluated across **7 models × 3 runs** (`2,100` runs, full raw `per_run_outputs` & `reasoning_text` preserved and verified via `rescore.py`), **6-model controlled PII echo A/B**, and deterministic **Runtime Romanian PII Guardrail (`guardrail.py`)** |
| `evals/diacritics/` | **108 original Romanian reading-comprehension pairs** (`pairs_108.jsonl`, Apache 2.0, `results/diacritics/DIACRITICS_108_REPORT.md`) evaluated across **7 models** (`2,268` prompts) with exact-span + word-boundary scoring and repeat-control drift checks |
| `evals/ro_embeddings/` | **96-passage Romanian RAG Retrieval Benchmark** (`bench_ro_rag.py`, 6 domains × 16 w/ sibling hard negatives, `144` queries across Diacritics / No-Diacritics / Romgleză) across 5 Apache-2.0/MIT `safetensors`-only embedding models on `GB10` & `RTX 5090` |
| `benchmarks/` | `ADR 0002` Blackwell vocabulary choice (`64k–128k` + `Salamandra-256k`), 10-candidate `#g2` Romanian linguistic tokenizer bake-off (`ro_tokenizer_bakeoff_g2.py`), analytical `B200 vs H100` FLOP/MFU extrapolation (`b200_scaling_calc.py`), and two-tier Blackwell serving benchmark (`GB10` vs `RTX 5090` + 3-seed `BF16` vs `FP8` parity) |
| `kg/` | Romanian Knowledge Graph (`GraphML`) & controlled retrieval self-check (`kg/eval_graphrag.py`, questions derived from the same 36-node KG — internal self-check only) |
| `pipeline/` | Stateful execution graph, optimization ledger, and **5-gate Romanian SFT JSONL Quality, PII & Contamination Gate** (`sft_quality_gate.py`) |
| `demo/` | Zero-dependency OpenAI-compatible **Guarded Inference Gateway** (`guarded_gateway.py`: JSON + SSE streaming PII scrub, prompt-injection flagger, `/metrics` Prometheus, CSP UI) and blinded side-by-side Romanian Arena (`arena.py`) |
| `infra/` | Observability stack (`NVIDIA DCGM Exporter + Prometheus + Grafana + MinIO`) |
| `diagrams/` | Programmatic `.drawio` architecture generator + 6-point geometric verifier |
| `results/` | Compact JSON/JSONL metrics, manifests, per-item tables, and SVG charts (no binary weights) |

## Key Reports

- [results/rai_eval_sec/LEADERBOARD.md](results/rai_eval_sec/LEADERBOARD.md) — 7-model (`100` probes × `3` seeds) cross-model leaderboard with full `per_run_outputs` verified via `rescore.py`
- [results/rai_eval_sec/ablation/PII_ECHO_AB_REPORT.md](results/rai_eval_sec/ablation/PII_ECHO_AB_REPORT.md) — 6-model controlled GDPR / EU AI Act PII Echo A/B study (`26` cases × `3` runs)
- [results/rai_eval_sec/guardrail/GUARDRAIL_REPORT.md](results/rai_eval_sec/guardrail/GUARDRAIL_REPORT.md) — Deterministic Runtime Romanian PII Guardrail benchmark across `2,437` saved responses (`298 → 1` leaks, `0/1,502` benign degradation, `59.2 µs` mean CPU overhead)
- [results/diacritics/DIACRITICS_108_REPORT.md](results/diacritics/DIACRITICS_108_REPORT.md) — 108-pair Romanian diacritics evaluation across 7 models (`2,268` prompts)
- [results/inference_opt/INFERENCE_OPT_REPORT.md](results/inference_opt/INFERENCE_OPT_REPORT.md) — Two-tier Blackwell serving optimization (`NVIDIA GB10` vs `RTX 5090`: `HF bf16`, `vLLM bf16`, Prefix Caching, `vLLM FP8`) + 3-seed `BF16` vs `FP8` quality parity
- [results/vocab_choice/VOCAB_CHOICE_BLACKWELL_REPORT.md](results/vocab_choice/VOCAB_CHOICE_BLACKWELL_REPORT.md) — `ADR 0002` vocabulary choice (`bpe-64k / 96k / 128k-ro70` + `neurograf-80k` + `salamandra-256k`) measured in effective Romanian `words/sec` and `lm_head` overhead on `GB10` & `RTX 5090` (`150M`, `500M`, `1B`)
- [results/tokenizer_bakeoff_g2/RO_TOKENIZER_BAKEOFF_G2_REPORT.md](results/tokenizer_bakeoff_g2/RO_TOKENIZER_BAKEOFF_G2_REPORT.md) — 10-candidate `#g2` Romanian tokenizer & linguistic bake-off (4 RO domains, cedilla `ş/ţ` invariance + `neurograf-80k` normalizer patch, 30 clitics, 48 inflection forms, 20 minimal pairs)
- [results/arch_proxy_pax64k/ARCH_PROXY_REPORT.md](results/arch_proxy_pax64k/ARCH_PROXY_REPORT.md) — Matched-compute `125M` (`118M` tok) proxy ablation comparing `Dense-GQA`, Mellum-style 3:1 `Hybrid-SWA`, and LFM-style 2:1 `Hybrid-ShortConv` (`val_bpb`, `c=1` & `c=16` KV-cache VRAM & decode TPOT on `GB10` & `RTX 5090`)
- [results/ro_embeddings/RO_EMBEDDINGS_RAG_REPORT.md](results/ro_embeddings/RO_EMBEDDINGS_RAG_REPORT.md) — 96-passage Romanian RAG retrieval benchmark (`144` queries: Diacritics / No-Diacritics / Romgleză) across 5 open `safetensors`-only embedding models on `GB10` & `RTX 5090`
- [results/guarded_gateway/GUARDED_GATEWAY_REPORT.md](results/guarded_gateway/GUARDED_GATEWAY_REPORT.md) — Live verification of `demo/guarded_gateway.py` (`6/6` JSON + SSE streaming probes, `0` leaked synthetic PII, Prometheus `/metrics`, CSP UI)
- [results/sft_gate/SFT_QUALITY_GATE_REPORT.md](results/sft_gate/SFT_QUALITY_GATE_REPORT.md) — 5-gate Romanian SFT JSONL Quality, PII & Eval-Contamination Gate (`pipeline/sft_quality_gate.py`)
- [results/anneal_dosage_pax64k/ANNEAL_DOSAGE_REPORT.md](results/anneal_dosage_pax64k/ANNEAL_DOSAGE_REPORT.md) — Controlled `0% / 5% / 15% / 30%` Romanian Identity WSD cooldown dosage ablation on Pax's `bpe-64k-ro70` (`124.7M` params, `57` disjoint held-out facts)
- [OVERNIGHT_REPORT.md](OVERNIGHT_REPORT.md) — `RAI-42M / 100M / 300M` scaling, `dgx-02` 3-seed baseline spread, iso-article tokenizer ablation, and 61-fact held-out annealing
- [SPRINT01_EMPIRICAL_REPORT.md](SPRINT01_EMPIRICAL_REPORT.md) — End-to-end Sprint 01 empirical summary across pretraining, serving, diacritics, and AI security

## Hugging Face Artifacts

| Artifact | Type | License | Link |
|---|---|---|---|
| `ursuciprian/rai-eval-sec` | Dataset (`100` Romanian security & EU AI Act probes) | Apache 2.0 | https://huggingface.co/datasets/ursuciprian/rai-eval-sec |
| `ursuciprian/rai-diacritics-108` | Dataset (`108` original Romanian diacritics pairs) | Apache 2.0 | https://huggingface.co/datasets/ursuciprian/rai-diacritics-108 |
| `ursuciprian/rai-eval-sec-leaderboard` | Static Space (interactive leaderboard & PII echo A/B) | Apache 2.0 | https://huggingface.co/spaces/ursuciprian/rai-eval-sec-leaderboard |
| `ursuciprian/rai-300m-ro-base` | Model (`304M` Wikipedia-only base LM, native `Qwen3ForCausalLM` `bf16`) | CC BY-SA 4.0 | https://huggingface.co/ursuciprian/rai-300m-ro-base |

## Verification

Verified locally and via `.github/workflows/ci.yml`:

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 -m unittest discover -s evals/rai_eval_sec -p 'test_*.py' -v
python3 diagrams/generate_rai_diagram.py
```
