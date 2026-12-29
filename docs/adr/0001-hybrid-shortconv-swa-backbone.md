# 0001. Adopt Hybrid `GatedShortConv` / `SWA` + `Full-GQA` Backbone for Romanian Models

Date: 2026-12-29
Status: Proposed (Empirical 125M 3-seed proxy complete; 1B–3B scale-up tracked in Issue #4)

![Matched-Compute Architecture Proxy Comparison](../../results/arch_proxy_pax64k/arch_proxy_chart.svg)

![UD Romanian Syntactic Dependency Distance and Optimal SWA Window](../../results/ro_ud_swa/ro_ud_swa_chart.svg)

## Context

Training and serving a sovereign Romanian LLM on both consumer/edge GPUs (`24–32 GB` VRAM, single-stream `c=1`) and shared institutional servers (`c=16+`, `8k–32k` legal/administrative documents) is memory-bandwidth and KV-cache constrained. A pure full-attention Transformer (`12/12` `Full-GQA`) scales KV-cache linearly across every layer (`1,536 MB` at `8k c=16` even at `125M` scale, pushing `GB10` decode latency to `50.13 ms/tok`). Meanwhile, switching from general multilingual tokenizers (`Llama-3.1`/`Qwen3` `~2.24 tok/w`) to a Romanian-native `64k–96k` BPE (`~1.28–1.34 tok/w`) compacts `9,524` `UD_Romanian-RRT` sentences (`208,940` arcs) so that `99.95%` of all syntactic dependencies fall within `W=64` tokens and `100.00%` within `W=128`.

## Options considered

### Option A: Pure Dense `Full-GQA` Baseline (`12/12` Full-GQA)
- ✅ Simplest implementation, universal support in every inference engine (`vLLM`, `SGLang`, `llama.cpp`), zero local-window tuning risk.
- ❌ Worst long-context KV footprint (`1,536 MB` @ `8k c=16`) and slowest `8k` decode (`50.13 ms/tok` `GB10`, `11.06 ms/tok` `RTX 5090`).

### Option B: Mellum-Style `3:1 Hybrid-SWA` (`[SWA(W)×3, Full-GQA]×3`)
- ✅ Largest KV-cache reduction (`-72.7%`, `420 MB` @ `8k c=16`), `3.10×` faster `8k c=16` decode on `GB10` (`16.17 ms/tok`), matches Dense quality (`1.0158–1.0177 bpb`), and `W=128..256` covers `100%` of intra-sentence Romanian syntax.
- ❌ ~12–13% slower pretraining throughput (`135k tok/s` vs `157k` Dense on `RTX 5090`) when using explicit SDPA masks without custom FlashAttention SWA kernels.

### Option C: LFM-Style `2:1 Hybrid-ShortConv` (`[GatedShortConv(k=4)×2, Full-GQA]×4`)
- ✅ Strongest 3-seed proxy quality (`1.0090 ± 0.0015 bpb` across seeds `42, 43, 44`), fastest training (`172–174k tok/s`, `+10%` vs Dense), `-66.6%` KV-cache (`512.6 MB`), and fastest consumer `c=1` decode (`3.43 ms/tok` `GB10`, `3.48 ms/tok` `RTX 5090`).
- ❌ Requires conv-state handling in serving engines (supported in vLLM / SGLang hybrid backends, slightly more custom than standard GQA).

### Option D: Sparse MoE (`8E top-2`, `124.7M` active / `294.6M` total)
- ✅ Decouples knowledge capacity from per-token FLOPs; strong scaling path when VRAM is plentiful.
- ❌ `2.36×` larger total weight VRAM (`561.9 MB` vs `237.5 MB` at `125M`) and slower consumer `c=1` decode on bandwidth-limited hardware (`7.17 ms/tok` `GB10` at `8k`).

## Decision

Adopt **LFM-style `2:1 Hybrid-ShortConv + Full-GQA` (Option C)** as the primary SOTA candidate and **Mellum-style `3:1 Hybrid-SWA (W=128..256)` (Option B)** as the zero-custom-kernel fallback for the `1B–3B` scaling wave, gated on 3-seed `125M` proxy convergence and strict causal-invariance checks (`max_diff = 0.00e+00`).

## Consequences

- Long-context (`8k–32k`) serving KV-cache drops by `66.6%–72.7%` and `GB10` / `RTX 5090` decode throughput increases `1.6×–3.1×`.
- Requires maintaining hybrid serving config parity (`conv_state` / `sliding_window`) when exporting checkpoints to Hugging Face / `vLLM` / `SGLang`.
- Reversal cost is low before the `1B` pretraining freeze (`Jan 20, 2027`): `overnight/arch_proxy_ablation.py` keeps all four backbones selectable behind one flag (`--arch`).
