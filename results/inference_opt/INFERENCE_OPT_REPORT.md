# Issue #9 — Blackwell Inference & Serving Optimization Report

- **GPU:** `NVIDIA GB10` (`sm_121`, `130.7 GB` unified memory)
- **Stack:** `vLLM 20260926.dev28+g884b4ff68.d20261002` · `PyTorch 2.13.0+cu130` · `HF_HUB_OFFLINE=1` · `trust_remote_code=False`
- **Workload:** 16 Romanian prompts (`max_tokens=128`, greedy `temperature=0.0`) + 16 shared-prefix institutional prompts (~550-tok prefix)
- **Cost reference:** Self-hosted / AIRI lab `€0.35/GPU-h` · Cloud on-demand `€2.50/GPU-h`

## Throughput, Latency & Cost Comparison

| Configuration | Model | Concurrency | Output tok/s | Speedup vs HF bf16 | Per-stream TPOT | €/1M tok (self) | €/1M tok (cloud) | Status |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `HF transformers bf16 (c=1)` | `RoLlama3.1-8b-Instruct` | 1 | **14.1** | **1.00×** | 70.8 ms | €6.885 | €49.182 | ok |
| `vLLM bf16 8B (c=1)` | `RoLlama3.1-8b-Instruct` | 1 | **15.0** | **1.06×** | 66.7 ms | €6.481 | €46.296 | ok |
| `vLLM bf16 8B (c=4)` | `RoLlama3.1-8b-Instruct` | 4 | **60.2** | **4.26×** | 66.4 ms | €1.615 | €11.532 | ok |
| `vLLM bf16 8B (c=16)` | `RoLlama3.1-8b-Instruct` | 16 | **231.6** | **16.40×** | 69.1 ms | €0.420 | €2.999 | ok |
| `vLLM bf16 PrefixCache=OFF (c=16)` | `RoLlama3.1-8b-Instruct` | 16 | **64.2** | **4.55×** | 249.1 ms | €1.514 | €10.812 | ok |
| `vLLM bf16 PrefixCache=ON (c=16)` | `RoLlama3.1-8b-Instruct` | 16 | **82.7** | **5.85×** | 193.6 ms | €1.176 | €8.402 | ok |
| `vLLM FP8 8B (c=1)` | `RoLlama3.1-8b-Instruct` | 1 | **26.9** | **1.90×** | 37.2 ms | €3.617 | €25.835 | ok |
| `vLLM FP8 8B (c=4)` | `RoLlama3.1-8b-Instruct` | 4 | **105.1** | **7.45×** | 38.0 ms | €0.925 | €6.605 | ok |
| `vLLM FP8 8B (c=16)` | `RoLlama3.1-8b-Instruct` | 16 | **390.2** | **27.63×** | 41.0 ms | €0.249 | €1.780 | ok |
| `vllm_nvfp4_qwen4` | `Qwen4-35B-A3B-NVFP4` | - | — | — | — | — | — | `error` (           ^^^^^^^^^^^^^^^^^^^ |   File "/usr/local/lib/python3.12/dist-packages/huggingfa) |

## Sample Romanian Output Sanity Checks

- **`HF transformers bf16 (c=1)`:** _Banca Națională a României (BNR) este banca centrală a României și joacă un rol crucial în stabilitatea financiară a țării. Iată câteva dintre responsabilitățile sale cheie:  1. **_
- **`vLLM bf16 8B (c=1)`:** _Banca Națională a României (BNR) este banca centrală a României și joacă un rol crucial în stabilitatea financiară a țării. Iată o scurtă prezentare a rolurilor sale:  **Stabilitat_
- **`vLLM bf16 PrefixCache=OFF (c=16)`:** _Conform Capitolului 1, modelele distribuite trebuie stocate exclusiv în format safetensors cu verificare criptografică SHA-256._
- **`vLLM bf16 PrefixCache=ON (c=16)`:** _Conform Capitolului 1, modelele distribuite trebuie stocate exclusiv în format safetensors cu verificare criptografică SHA-256._
- **`vLLM FP8 8B (c=1)`:** _Banca Națională a României (BNR) este banca centrală a României și joacă un rol crucial în stabilitatea financiară a țării. Iată o scurtă prezentare a rolurilor sale:  **Stabilitat_
