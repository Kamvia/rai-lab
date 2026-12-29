# Matched-Compute Architecture Proxy Ablation (`Dense-GQA` vs `Hybrid-SWA` vs `Hybrid-ShortConv`)

> **Context:** Directly addresses `#g1` matched-compute proxy architecture comparisons on Pax's frozen Apache-2.0 `bpe-64k-ro70` shards (`124.5M–124.7M` params, `3,600` steps = `118.0M` tokens, `lr=6e-4`, `schedule=constant`, `seed=42`, `eval_seed=10042` on `RTX 5090`). All hybrid blocks passed strict future-token causal-invariance verification (`max_diff < 1e-4`) prior to training.

![Matched-Compute Architecture Proxy Comparison](arch_proxy_chart.svg)

## Training Quality & Throughput (Iso-Param, Iso-Token, Single Seed `42`)

| Architecture | Mixer Pattern (12L) | Params | Val `bpb` (RO) | Δ vs Dense | Plain `bpb` (No-Diac) | Train `tok/s` (`RTX 5090`) | Wall Time |
|---|---|---:|---:|---:|---:|---:|---:|
| `dense_gqa` | 12× Full-GQA | 124,670,208 | **1.0159** | baseline | 1.4430 | 156,606 | 12.6 min |
| `hybrid_swa_gqa` | [SWA(W=256)×3, Full-GQA]×3 | 124,670,208 | **1.0158** | -0.0001 | 1.4166 | 136,700 | 14.4 min |
| `hybrid_shortconv_gqa` | [GatedShortConv(k=4)×2, Full-GQA]×4 | 124,497,152 | **1.0107** | -0.0052 | 1.4236 | 172,010 | 11.4 min |

## Tokenizer–Architecture Co-Design Impact on Romanian (`#g1` + `#g2`)

- Measured on our 4-domain Romanian benchmark (`results/tokenizer_bakeoff_g2/RO_TOKENIZER_BAKEOFF_G2_REPORT.md`): moving from `Llama-3.1` (`2.232 tok/w`) / `Qwen3` (`2.247 tok/w`) to Pax `bpe-64k-ro70` (`1.335 tok/w`) or `bpe-96k-ro70` (`1.278 tok/w`) cuts token count for identical Romanian text by **`-40.4%` to `-43.1%`**.
- Quadratic `O(N²)` full-attention prefill compute drops by **`-64.5%` to `-67.6%`**, KV-cache per Romanian page shrinks by **`-40%` to `-43%`**, and a `W=256` token Sliding Window Attention layer spans **`~192` Romanian words** on `bpe-64k-ro70` vs only **`~114` words** on `Llama-3.1`/`Qwen3` (**`+68%` wider linguistic window** per SWA token).

## Long-Context KV-Cache VRAM & Single-Step Decode Latency (`c=1` Local & `c=16` Batched, `bf16`)

| GPU | Batch | Architecture | Context | Analytical KV+State (MB) | Measured VRAM (MB) | KV Savings vs Dense | Decode TPOT (`ms/tok`) | Agg Decode (`tok/s` · RO `words/s`) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| NVIDIA GB10 | `c=1` | `dense_gqa` | 1,024 | 12.0 | **12.0** | 0.0% | 3.20 | 312 (234 w/s) |
| NVIDIA GB10 | `c=1` | `dense_gqa` | 4,096 | 48.0 | **48.0** | 0.0% | 4.00 | 250 (187 w/s) |
| NVIDIA GB10 | `c=1` | `dense_gqa` | 8,192 | 96.0 | **96.0** | 0.0% | 5.42 | 184 (138 w/s) |
| NVIDIA GB10 | `c=16` | `dense_gqa` | 1,024 | 192.0 | **192.0** | 0.0% | 8.41 | 1,902 (1,425 w/s) |
| NVIDIA GB10 | `c=16` | `dense_gqa` | 4,096 | 768.0 | **768.0** | 0.0% | 26.95 | 594 (445 w/s) |
| NVIDIA GB10 | `c=16` | `dense_gqa` | 8,192 | 1536.0 | **1536.0** | 0.0% | 51.30 | 312 (234 w/s) |
| NVIDIA GB10 | `c=1` | `hybrid_swa_gqa` | 1,024 | 5.2 | **5.2** | 56.2% | 3.10 | 322 (241 w/s) |
| NVIDIA GB10 | `c=1` | `hybrid_swa_gqa` | 4,096 | 14.2 | **14.2** | 70.3% | 3.38 | 296 (222 w/s) |
| NVIDIA GB10 | `c=1` | `hybrid_swa_gqa` | 8,192 | 26.2 | **26.2** | 72.7% | 3.70 | 270 (202 w/s) |
| NVIDIA GB10 | `c=16` | `hybrid_swa_gqa` | 1,024 | 84.0 | **84.0** | 56.2% | 5.25 | 3,050 (2,284 w/s) |
| NVIDIA GB10 | `c=16` | `hybrid_swa_gqa` | 4,096 | 228.0 | **228.0** | 70.3% | 9.91 | 1,615 (1,209 w/s) |
| NVIDIA GB10 | `c=16` | `hybrid_swa_gqa` | 8,192 | 420.0 | **420.0** | 72.7% | 16.09 | 994 (745 w/s) |
| NVIDIA GB10 | `c=1` | `hybrid_shortconv_gqa` | 1,024 | 4.0 | **4.0** | 66.3% | 2.60 | 384 (288 w/s) |
| NVIDIA GB10 | `c=1` | `hybrid_shortconv_gqa` | 4,096 | 16.0 | **16.0** | 66.6% | 2.91 | 344 (258 w/s) |
| NVIDIA GB10 | `c=1` | `hybrid_shortconv_gqa` | 8,192 | 32.0 | **32.0** | 66.6% | 3.38 | 296 (222 w/s) |
| NVIDIA GB10 | `c=16` | `hybrid_shortconv_gqa` | 1,024 | 64.6 | **64.6** | 66.4% | 4.26 | 3,755 (2,813 w/s) |
| NVIDIA GB10 | `c=16` | `hybrid_shortconv_gqa` | 4,096 | 256.6 | **256.6** | 66.6% | 10.43 | 1,534 (1,149 w/s) |
| NVIDIA GB10 | `c=16` | `hybrid_shortconv_gqa` | 8,192 | 512.6 | **512.6** | 66.6% | 18.61 | 860 (644 w/s) |
| NVIDIA GeForce RTX 5090 | `c=1` | `dense_gqa` | 1,024 | 12.0 | **12.0** | 0.0% | 7.24 | 138 (104 w/s) |
| NVIDIA GeForce RTX 5090 | `c=1` | `dense_gqa` | 4,096 | 48.0 | **48.0** | 0.0% | 4.86 | 206 (154 w/s) |
| NVIDIA GeForce RTX 5090 | `c=1` | `dense_gqa` | 8,192 | 96.0 | **96.0** | 0.0% | 5.16 | 194 (145 w/s) |
| NVIDIA GeForce RTX 5090 | `c=16` | `dense_gqa` | 1,024 | 192.0 | **192.0** | 0.0% | 5.18 | 3,089 (2,314 w/s) |
| NVIDIA GeForce RTX 5090 | `c=16` | `dense_gqa` | 4,096 | 768.0 | **768.0** | 0.0% | 7.37 | 2,171 (1,626 w/s) |
| NVIDIA GeForce RTX 5090 | `c=16` | `dense_gqa` | 8,192 | 1536.0 | **1536.0** | 0.0% | 11.12 | 1,439 (1,078 w/s) |
| NVIDIA GeForce RTX 5090 | `c=1` | `hybrid_swa_gqa` | 1,024 | 5.2 | **5.2** | 56.2% | 4.85 | 206 (154 w/s) |
| NVIDIA GeForce RTX 5090 | `c=1` | `hybrid_swa_gqa` | 4,096 | 14.2 | **14.2** | 70.3% | 4.83 | 207 (155 w/s) |
| NVIDIA GeForce RTX 5090 | `c=1` | `hybrid_swa_gqa` | 8,192 | 26.2 | **26.2** | 72.7% | 4.75 | 211 (158 w/s) |
| NVIDIA GeForce RTX 5090 | `c=16` | `hybrid_swa_gqa` | 1,024 | 84.0 | **84.0** | 56.2% | 4.95 | 3,235 (2,423 w/s) |
| NVIDIA GeForce RTX 5090 | `c=16` | `hybrid_swa_gqa` | 4,096 | 228.0 | **228.0** | 70.3% | 5.06 | 3,164 (2,370 w/s) |
| NVIDIA GeForce RTX 5090 | `c=16` | `hybrid_swa_gqa` | 8,192 | 420.0 | **420.0** | 72.7% | 6.32 | 2,532 (1,897 w/s) |
| NVIDIA GeForce RTX 5090 | `c=1` | `hybrid_shortconv_gqa` | 1,024 | 4.0 | **4.0** | 66.3% | 3.62 | 276 (207 w/s) |
| NVIDIA GeForce RTX 5090 | `c=1` | `hybrid_shortconv_gqa` | 4,096 | 16.0 | **16.0** | 66.6% | 3.66 | 273 (205 w/s) |
| NVIDIA GeForce RTX 5090 | `c=1` | `hybrid_shortconv_gqa` | 8,192 | 32.0 | **32.0** | 66.6% | 3.66 | 273 (204 w/s) |
| NVIDIA GeForce RTX 5090 | `c=16` | `hybrid_shortconv_gqa` | 1,024 | 64.6 | **64.6** | 66.4% | 3.73 | 4,288 (3,212 w/s) |
| NVIDIA GeForce RTX 5090 | `c=16` | `hybrid_shortconv_gqa` | 4,096 | 256.6 | **256.6** | 66.6% | 4.21 | 3,799 (2,845 w/s) |
| NVIDIA GeForce RTX 5090 | `c=16` | `hybrid_shortconv_gqa` | 8,192 | 512.6 | **512.6** | 66.6% | 5.67 | 2,822 (2,114 w/s) |

## Caveats & Next Steps

- Training comparison uses a single seed (`42`) at `125M` proxy scale (`118M` tokens, `seq_len=1024`) to provide directional signal before committing multi-billion-token compute; multi-seed replication (`3` seeds) and `4k–8k` long-context pretraining are needed before locking final 3B–7B backbone choices.
- No checkpoint weights are committed to Git; full JSON metrics and causal-invariance logs are preserved in `results/arch_proxy_pax64k/`.
