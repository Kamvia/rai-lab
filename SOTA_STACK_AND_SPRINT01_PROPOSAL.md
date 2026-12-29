# Romanian AI Initiative (RAI) — SOTA Open-Source Stack & Sprint 01 Technical Proposal

**Date:** 2026-12-28 (for Sprint 01 / 4 January 2027 community call)  
**Scope:** Concrete, vendor-neutral, open-source SOTA engineering stack bridging **G1–G6** and reconciling the Discord/Framework group numbering (`G1–G7`) with the roles sheet departments (`01–08`).

---

## 1. Numbering Reconciliation (G1–G7 vs. Sheet 01–08)

Per [`wayfinding/working-groups/README.md#three-lists-that-dont-fully-match`](https://github.com/Romanian-AI-Initiative/wayfinding/blob/main/working-groups/README.md#three-lists-that-dont-fully-match), contributors currently mix two numbering schemes. Every technical RFC and repository should tag **both** IDs until governance locks one naming scheme:

| Framework / Discord | Sheet Department | Primary Sprint 01 Deliverable (4 Jan) | SOTA Tooling Anchor |
| --- | --- | --- | --- |
| **G1 Model** (`#g1`) | `02 Foundation Model Research` | Architecture proposal (`RAI-100M` chain test → `1B/3B`) | **TorchTitan** (FSDP2, `bf16`/`fp8`, `torch.compile`) + **DCP / Safetensors** |
| **G2 Data & Tokenizer** (`#g2`) | `03 Data, NLP & Tokenizer` | Data curation & Romanian tokenizer strategy | **Datatrove** (HF) / **NeMo Curator** + Parquet/LakeFS + **HF `tokenizers`** (BPE vs SuperBPE) |
| **G3 Compute** (`#g3`) | `04 HPC & Distributed Training` | GPU inventory, realistic MFU/cost model, telemetry | **Slurm / `torchrun`** + **Prometheus + DCGM Exporter + Grafana** + **MinIO/S3** |
| **G4 Evaluation** (`#g4`) | `05 Evaluation & Benchmarking` | Independent eval method + initial Romanian baselines | **OpenLLM-Ro `lm-evaluation-harness`** + **LightEval / Inspect AI** over **vLLM** |
| **G5 Platform, Security, Apps** (`#g5`) | `06 Inference & AI Applications` *(+ Security overlap with `07`)* | Software infra, security baseline, initial demonstrator | **vLLM / SGLang**, GitHub Actions CI, `safetensors`-only policy, **W&B / Trackio** |
| **G6 Language, Licences, AI Act** (`#g6`) | `07 Governance, Legal & Security` | Linguistic method, licensing gate, SFT pilot | **Argilla / 3-party CC BY 4.0 SFT review** + HF Datasets, EU AI Act provenance |

> **Open roles highlighted in `g5-platform.md`:** Both **Inference Engineer** and **Security Specialist** are marked open in the draft sheet. Putting inference serving (`vLLM`), model/data security, and reproducible observability under a shared **G5 Platform & Security** baseline immediately unblocks G1–G4.

---

## 2. Why Not MLflow Alone? (SOTA Experiment Tracking & Observability)

MLflow is well-suited for enterprise tabular ML and model registry compliance, **not** as the primary LLM pretraining cockpit (high-frequency loss/grad-norm/LR curves, GPU/RDMA utilization, and qualitative generation tables degrade in MLflow's UI).

**Recommended SOTA split (zero vendor lock-in):**
1. **Training metrics & eval tables:** **Weights & Biases (W&B)** for public open-science dashboards, or **Trackio** (Hugging Face, open-source, W&B-compatible) / **Aim** when self-hosted.
2. **Always-on ground truth:** Every run writes an immutable local `metrics.jsonl` + `manifest.json` (git commit SHA, `uv.lock` hash, dataset SHA-256, seed, hardware, throughput) so runs remain reproducible even offline.
3. **Hardware & interconnect telemetry:** **NVIDIA DCGM Exporter → Prometheus → Grafana** (tracks SM utilization, memory bandwidth, thermals, power, NCCL/RoCE traffic, and real MFU — essential for both local 2× DGX Spark runs and future EuroHPC/H100 clusters).
4. **Artifacts & checkpoints:** **S3 / MinIO** object storage using **PyTorch Distributed Checkpoint (DCP)** during training and **`safetensors`** for all shared/public checkpoints (never distribute raw pickle `.pt` weights publicly).

---

## 3. G1 (`02`) Architecture Proposal — `RAI-100M` End-to-End Chain Test

Before committing large GPU budgets, run the full G1→G2→G3→G4 chain on a **~100M–150M parameter dense model (`RAI-100M`)** on **2–3B clean Romanian tokens** (Chinchilla-optimal ~20 tokens/param):

- **Decoder block (standard 2025–2026 open architecture — OLMo-2 / Llama-3 / Qwen3 lineage):**
  - Pre-**RMSNorm** + **QK-Norm** (stabilizes `bf16`/`fp8` training at higher LRs without loss spikes)
  - **RoPE** (`theta=10,000` for 2k–4k context; easily extended via YaRN/NTK later)
  - **Grouped-Query Attention (GQA)** (e.g., 12 query heads / 4 KV heads for fast vLLM inference)
  - **SwiGLU** FFN (`hidden ≈ 8/3 × d_model`, rounded to multiple of 128 for Tensor Core alignment)
  - **Weight-tied embeddings** at 100M–300M scale (untied at ≥1B); **Z-loss** (`1e-4`) for logit stability
- **Optimizer & schedule:** Fused **AdamW** (`beta1=0.9, beta2=0.95, wd=0.1`, grad clip `1.0`) with **WSD (Warmup–Stable–Decay)** LR schedule so checkpoints at any step in the stable phase can be branched and annealed without restarting from scratch!
- **Reference `RAI-100M` config:** `n_layer=12`, `n_embd=768`, `n_head=12`, `n_kv_head=4`, `ffn=2048`, `vocab=32,768` (weight-tied) ≈ **`~110M` active parameters**, `seq_len=2048`.
- **Two-track alignment:** Runs cleanly in **TorchTitan (FSDP2 + `torch.compile` + `bf16`)** on either **2× NVIDIA DGX Spark (256 GB unified memory, 200GbE RoCE)** for early chain validation OR any 4×/8× H100 node.

---

## 4. G2 (`03`) Data & Tokenizer Strategy

1. **Hard provenance & license gate (shared with G6 / `07`):**
   - Every source requires an explicit written assessment before ingestion: URL, version/dump date, license, attribution, opt-out handling, and train/redistribute rights.
   - Example caught in our audit: `UD_Romanian-RRT` (`r2.15`) mixes public texts with copyrighted excerpts (Orwell's *1984*, news) → **exclude** from clean redistribution; public-domain Romanian Wikisource (pinned `oldid`) + **FineWeb-2 Romanian** (ODC-BY) + **Wikipedia RO** (CC BY-SA 4.0) + **EU legal/parliamentary corpora (EUR-Lex / Europarl RO)** have clear, verifiable provenance.
2. **SOTA curation pipeline (`Datatrove` / `NeMo Curator`):**
   - URL/domain filtering → Unicode NFC + **cedilla `ş/ţ` → comma-below `ș/ț` normalization** → fastText Romanian LID → document-level **MinHash LSH** near-deduplication → quality/repetition filters → PII redaction (emails, RO phones, 13-digit CNPs) → deterministic **Parquet** shards with SHA-256 manifests.
   - **Diacritics hygiene policy (resolving open question Q226):** Track `diacritic_ratio` per document in metadata rather than blindly discarding diacritic-free web text; reserve high-diacritic curated sources for the **WSD annealing/cooldown phase** (last 10–15% of tokens).
3. **Tokenizer bake-off (by 20 Jan):**
   - Train candidates with Rust **Hugging Face `tokenizers`** (not Python) on a balanced clean Romanian + English + code sample:
     - `BPE-32k` (byte-level, regex pre-tokenization preserving Romanian diacritics)
     - `BPE-64k`
     - `SuperBPE` (once code/spec is reproducible and independently audited)
   - Evaluate strictly on held-out Romanian across **4 metrics**: fertility (`tokens/word`) WITH diacritics, fertility WITHOUT diacritics, diacritic-stripping token drift, and downstream `RAI-100M` validation bits-per-byte (`bpb`).

---

## 5. G3 (`04`) Compute & Cost Realism

- **Reality check on `g3-compute.md` assumptions:** Chat estimates assumed **400 TFLOPS sustained** per H100 (~40% MFU on 989 TFLOPS dense `bf16` — achievable on well-tuned 7B+ FSDP/Megatron runs, **NOT** on 100M–1B small models where MFU is typically **20–35%** unless sequences are packed and `torch.compile` is enabled).
- **Practical sizing (Chinchilla 20 tok/param, `6 × N × D` FLOPs):**
  - **`RAI-100M` (2B tokens):** `1.2e18` FLOPs → ~**1–2 H100-hours** (or **~6–10 hours on 2× DGX Spark** with `bf16` + `torch.compile` + packed sequences — ideal for free, repeatable end-to-end chain tests right now!).
  - **`RAI-1B` (20B–50B tokens):** `1.2e20`–`3.0e20` FLOPs → **~100–300 H100-hours** (~€250–€1,200 at €2.50–€4/hr).
  - **`RAI-3B` (60B–100B tokens):** `1.1e21`–`1.8e21` FLOPs → **~900–2,000 H100-hours** (~€2,500–€8,000).
- **Policy:** No large run launches without (1) passing `RAI-100M` chain test, (2) written GPU allocation confirmation, and (3) DCGM + Prometheus + Grafana monitoring active from step 0.

---

## 6. G4 (`05`) Independent Evaluation Method (Initial Benchmarks by 4 Jan)

- **Strict separation:** Evaluation datasets live in an independent repository/branch, **never** touched by G2 training pipelines, with n-gram/MinHash contamination checks run against every training corpus release.
- **SOTA harness:** Combine **[OpenLLM-Ro `lm-evaluation-harness`](https://github.com/OpenLLM-Ro/lm-evaluation-harness)** (Ro-ARC, Ro-HellaSwag, Ro-MMLU, Ro-Winogrande, Ro-GSM8k) with **LightEval / Inspect AI** for custom Romanian robustness suites — served via **vLLM** at deterministic `temperature=0`.
- **Mandatory Romanian-specific gates:**
  1. **Diacritics invariance** (`100+` held-out unambiguous Romanian pairs, scoring word-boundary equivalence + exact-span + repeat drift).
  2. **Bits-per-byte (BPB)** on held-out clean Romanian prose (tokenizer-agnostic so `BPE-32k`, `SuperBPE`, and `EuroLLM`/`Neurograf` are apples-to-apples comparable!).
  3. **Initial baseline matrix to publish in Sprint 01 (runnable on local vLLM / DGX Sparks):** `EuroLLM-9B`, `OLMo-2-7B/13B`, `Qwen2.5-7B/14B`, `Mistral`, and `Neurograf` — answering G1/G4 open questions `Q99`, `Q100`, `Q224` with hard numbers!

---

## 7. G5 (`06`) Platform, Inference & Security Baseline

1. **Repository & CI hygiene:**
   - Every repo keeps fast offline CI (`python3 tools/check.py` / `pytest` / secret scanning / SBOM), pinned lockfiles (`uv.lock`), and signed/verified commits.
   - **Never commit raw corpora, private SFT drafts, credentials, or model weights** to Git.
2. **Weight & artifact security:**
   - Public checkpoints MUST use **`safetensors`** (zero arbitrary-code pickle deserialization risk); internal PyTorch reloads MUST enforce `weights_only=True` and SHA-256 manifest verification.
3. **SFT collection & demo app security (`collect` / demonstrator):**
   - Server-side 3-party separation (`Writer A != Writer B != Reviewer`), optional invite codes, CSRF + CSP + strict HTML escaping, Bearer-protected export endpoint, TLS-only `Secure; HttpOnly; SameSite=Lax` cookies, and automated PII screening before human review.
4. **Initial demonstrator (by 4 Jan):**
   - Serve 2–3 baseline Romanian open models behind **vLLM** (OpenAI-compatible API, rate-limited, no prompt logging by default) with a blinded side-by-side comparison UI for Romanian reviewers — directly feeding G4 human preference data and G6 SFT pilot criteria.
