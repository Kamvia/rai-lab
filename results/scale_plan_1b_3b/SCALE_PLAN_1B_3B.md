# RAI-1B & RAI-3B SOTA Pretraining & Serving Scaling Plan (`#g1` / `#g3`, `Issue #4`)

> **Scope:** Analytical sizing grounded in `ADR 0001` (`2:1 Hybrid-ShortConv` & `3:1 Hybrid-SWA W=128`), `ADR 0002` (`bpe-64k-ro70`), and `infra/torchtitan_rai_1b_3b.toml` (`TorchTitan FSDP2 + WSD + Hybrid Muon/AdamW`). All cluster hours use conservative `38%` (`1B`) and `42%` (`3B`) MFU assumptions (analytical projection, not measured `1B/3B` runs).

![RAI-1B & RAI-3B KV-Cache and 8xB200 Scaling](scale_plan_1b_3b_chart.svg)

| Model Variant | Exact Params | Train Tokens | `32k c=32` KV (`bf16`) | FSDP2 State/GPU (`8×`, Muon vs AdamW) | `8× H100` Hours (`€2.80/h`) | `8× B200` Hours (`€5.00/h`) |
|---|---:|---:|---:|---:|---:|---:|
| **RAI-1B Dense-GQA** | `1.326B` | `50B` | **48.0 GB** (`8k`: 12.0 GB) | 2.01 vs 2.47 GB | 36.7h (€823) | 16.1h (€646) |
| **RAI-1B Hybrid-ShortConv (2:1)** | `1.359B` | `50B` | **16.0 GB** (`8k`: 4.0 GB) | 2.06 vs 2.53 GB | 37.7h (€844) | 16.6h (€662) |
| **RAI-1B Hybrid-SWA (3:1, W=128)** | `1.326B` | `50B` | **12.1 GB** (`8k`: 3.1 GB) | 2.01 vs 2.47 GB | 36.7h (€823) | 16.1h (€646) |
| **RAI-3B Dense-GQA** | `2.530B` | `100B` | **64.0 GB** (`8k`: 16.0 GB) | 3.83 vs 4.71 GB | 126.9h (€2,842) | 55.8h (€2,231) |
| **RAI-3B Hybrid-ShortConv (2:1)** | `2.617B` | `100B` | **20.0 GB** (`8k`: 5.0 GB) | 3.96 vs 4.87 GB | 131.2h (€2,940) | 57.7h (€2,307) |
| **RAI-3B Hybrid-SWA (3:1, W=128)** | `2.530B` | `100B` | **16.2 GB** (`8k`: 4.2 GB) | 3.83 vs 4.71 GB | 126.9h (€2,842) | 55.8h (€2,231) |

## Key Implications for `#g1` & `#g3`

- **32k Context Serving Unlock:** At `3B` scale (`c=32`, `32k` context = `~24k` Romanian words per stream on `bpe-64k-ro70`), `Dense-GQA` demands **`64.0 GB`** of KV-cache alone—overflowing a `32 GB RTX 5090` and saturating an `80 GB H100`—whereas `2:1 Hybrid-ShortConv` (`20.0 GB`, `-68.8%`) and `3:1 Hybrid-SWA W=128` (`16.2 GB`, `-74.7%`) fit comfortably on a single `32 GB`–`80 GB` GPU.
- **Muon Optimizer Memory Win:** Switching 2D hidden projection matrices from AdamW (`2` moments) to `HybridMuonAdamW` (`1` momentum buffer + 5-step Newton-Schulz orthogonalization, `overnight/muon_optimizer.py`) trims static FSDP2 optimizer memory by `~19%` while preparing for a controlled `Muon vs AdamW` proxy check.
