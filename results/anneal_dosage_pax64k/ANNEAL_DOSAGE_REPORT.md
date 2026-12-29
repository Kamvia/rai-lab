# Controlled WSD Cooldown (Annealing) Dosage Ablation on Pax `bpe-64k-ro70`

> **Protocol:** All four cooldown arms start from the **exact same WSD stable-phase checkpoint** (`124.7M` params, `12L/768d/12Q/4KV` GQA + QK-Norm + SwiGLU + tied `64,000` embeddings using Pax's Apache-2.0 `bpe-64k-ro70`, trained `118.0M` tokens on `rowiki-20251229`). Each arm runs `1,000` cooldown steps (`32.8M` tokens, linear LR decay `6e-4 → 1e-5`, fixed `20%` diacritic-stripped general RO, fixed `eval_seed=10042`), varying **only** Romanian Core Identity Pack dosage (`0%`, `5%`, `15%`, `30%`).


![WSD Cooldown Dosage Ablation](anneal_dosage_chart.svg)

## Cross-Dosage Results (`Before` = Shared WSD Stable Base → `After` = Post-Cooldown)

| Identity Dosage (`Gen/Plain/Id`) | `val_bpb` (RO) `Before → After` (Δ) | `val_plain_bpb` `Before → After` (Δ) | Core Identity Recall (`16` probes) | Strictly Disjoint Held-Out Facts | GPU / Runtime |
|---|---:|---:|---:|---:|---|
| **`0%`** (`80/20/0`) | `1.0159` → **`0.9522`** (`-0.0637`) | `1.4430` → **`1.0886`** (`-0.3544`) | `2/16` → **`2/16`** (`+0`) | `8/114` → **`10/114`** (`+2`) | `NVIDIA GB10` (948s) |
| **`5%`** (`75/20/5`) | `1.0159` → **`0.9537`** (`-0.0623`) | `1.4430` → **`1.0913`** (`-0.3518`) | `2/16` → **`3/16`** (`+1`) | `8/114` → **`12/114`** (`+4`) | `NVIDIA GB10` (948s) |
| **`15%`** (`65/20/15`) | `1.0159` → **`0.9661`** (`-0.0498`) | `1.4430` → **`1.1025`** (`-0.3406`) | `2/16` → **`4/16`** (`+2`) | `7/114` → **`13/114`** (`+6`) | `NVIDIA GeForce RTX 5090` (283s) |
| **`30%`** (`50/20/30`) | `1.0159` → **`0.9942`** (`-0.0217`) | `1.4430` → **`1.1246`** (`-0.3184`) | `2/16` → **`4/16`** (`+2`) | `7/114` → **`12/114`** (`+5`) | `NVIDIA GeForce RTX 5090` (261s) |

- **Shared WSD Stable Base:** `124,670,208` params, `118.0M` stable tokens, best `val_npb=0.70419` (`1.0159` bpb) on `NVIDIA GeForce RTX 5090`.
