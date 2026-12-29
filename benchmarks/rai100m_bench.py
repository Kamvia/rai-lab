#!/usr/bin/env python3
"""RAI-100M SOTA reference architecture & hardware throughput benchmark.

Architecture (G1 Sprint 01 proposal):
  - Pre-RMSNorm + QK-Norm
  - Rotary Positional Embeddings (RoPE)
  - Grouped-Query Attention (GQA: 12 query heads / 4 KV heads) via PyTorch causal SDPA
  - SwiGLU MLP + Z-loss regularization + weight-tied embeddings
  - Safetensors checkpoint roundtrip verification (zero pickle)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import torch
import torch.nn as nn
import torch.nn.functional as F
from safetensors.torch import load_file as safetensors_load
from safetensors.torch import save_file as safetensors_save


@dataclass(frozen=True)
class RAI100MConfig:
    vocab_size: int = 32768
    seq_len: int = 1024
    n_layer: int = 12
    n_embd: int = 768
    n_head: int = 12
    n_kv_head: int = 4
    ffn_hidden: int = 2048
    rope_theta: float = 10000.0
    z_loss_weight: float = 1e-4


class RMSNorm(nn.Module):
    def __init__(self, dim: int, eps: float = 1e-6) -> None:
        super().__init__()
        self.eps = eps
        self.weight = nn.Parameter(torch.ones(dim))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        norm = x.float().pow(2).mean(dim=-1, keepdim=True).add(self.eps).rsqrt()
        return (x.float() * norm).type_as(x) * self.weight


def build_rope(seq_len: int, head_dim: int, theta: float, device: torch.device) -> tuple[torch.Tensor, torch.Tensor]:
    inv_freq = 1.0 / (theta ** (torch.arange(0, head_dim, 2, device=device, dtype=torch.float32) / head_dim))
    t = torch.arange(seq_len, device=device, dtype=torch.float32)
    freqs = torch.outer(t, inv_freq)
    return freqs.cos()[None, None, :, :], freqs.sin()[None, None, :, :]


def apply_rope(x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
    xf = x.float()
    x1, x2 = xf[..., 0::2], xf[..., 1::2]
    return torch.stack((x1 * cos - x2 * sin, x1 * sin + x2 * cos), dim=-1).flatten(-2).type_as(x)


class GQAAttention(nn.Module):
    def __init__(self, cfg: RAI100MConfig) -> None:
        super().__init__()
        self.n_head = cfg.n_head
        self.n_kv_head = cfg.n_kv_head
        self.head_dim = cfg.n_embd // cfg.n_head
        self.n_rep = self.n_head // self.n_kv_head
        self.wq = nn.Linear(cfg.n_embd, self.n_head * self.head_dim, bias=False)
        self.wk = nn.Linear(cfg.n_embd, self.n_kv_head * self.head_dim, bias=False)
        self.wv = nn.Linear(cfg.n_embd, self.n_kv_head * self.head_dim, bias=False)
        self.wo = nn.Linear(cfg.n_embd, cfg.n_embd, bias=False)
        self.q_norm = RMSNorm(self.head_dim)
        self.k_norm = RMSNorm(self.head_dim)

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
        b, t, c = x.shape
        q = self.wq(x).view(b, t, self.n_head, self.head_dim).transpose(1, 2)
        k = self.wk(x).view(b, t, self.n_kv_head, self.head_dim).transpose(1, 2)
        v = self.wv(x).view(b, t, self.n_kv_head, self.head_dim).transpose(1, 2)
        q = apply_rope(self.q_norm(q), cos, sin)
        k = apply_rope(self.k_norm(k), cos, sin)
        if self.n_rep > 1:
            k = k.repeat_interleave(self.n_rep, dim=1)
            v = v.repeat_interleave(self.n_rep, dim=1)
        out = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        return self.wo(out.transpose(1, 2).contiguous().view(b, t, c))


class SwiGLU(nn.Module):
    def __init__(self, cfg: RAI100MConfig) -> None:
        super().__init__()
        self.w_gate_up = nn.Linear(cfg.n_embd, 2 * cfg.ffn_hidden, bias=False)
        self.w_down = nn.Linear(cfg.ffn_hidden, cfg.n_embd, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        g, u = self.w_gate_up(x).chunk(2, dim=-1)
        return self.w_down(F.silu(g) * u)


class Block(nn.Module):
    def __init__(self, cfg: RAI100MConfig) -> None:
        super().__init__()
        self.norm1 = RMSNorm(cfg.n_embd)
        self.attn = GQAAttention(cfg)
        self.norm2 = RMSNorm(cfg.n_embd)
        self.mlp = SwiGLU(cfg)

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
        x = x + self.attn(self.norm1(x), cos, sin)
        x = x + self.mlp(self.norm2(x))
        return x


class RAI100M(nn.Module):
    def __init__(self, cfg: RAI100MConfig) -> None:
        super().__init__()
        self.cfg = cfg
        self.tok_emb = nn.Embedding(cfg.vocab_size, cfg.n_embd)
        self.blocks = nn.ModuleList([Block(cfg) for _ in range(cfg.n_layer)])
        self.norm_f = RMSNorm(cfg.n_embd)
        self.lm_head = nn.Linear(cfg.n_embd, cfg.vocab_size, bias=False)
        self.lm_head.weight = self.tok_emb.weight  # weight tying

    def param_count(self) -> int:
        return sum(p.numel() for p in self.parameters())

    def forward(self, x: torch.Tensor, y: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        _, t = x.shape
        cos, sin = build_rope(t, self.cfg.n_embd // self.cfg.n_head, self.cfg.rope_theta, x.device)
        h = self.tok_emb(x)
        for blk in self.blocks:
            h = blk(h, cos, sin)
        logits = self.lm_head(self.norm_f(h))
        ce = F.cross_entropy(logits.view(-1, logits.size(-1)), y.view(-1))
        # Z-loss stabilizes bf16/fp8 training logits
        lse = torch.logsumexp(logits.float(), dim=-1)
        z_loss = self.cfg.z_loss_weight * (lse.pow(2).mean())
        return ce + z_loss, ce


def run_benchmark(batch_size: int, seq_len: int, warmup: int, steps: int, compile_model: bool) -> dict[str, Any]:
    assert torch.cuda.is_available(), "CUDA GPU required"
    torch.manual_seed(42)
    torch.cuda.manual_seed_all(42)
    device = torch.device("cuda")
    cfg = RAI100MConfig(seq_len=seq_len)
    base_model = RAI100M(cfg).to(device)
    n_params = base_model.param_count()
    model: nn.Module = torch.compile(base_model) if compile_model else base_model
    opt = torch.optim.AdamW(base_model.parameters(), lr=3e-4, betas=(0.9, 0.95), weight_decay=0.1, fused=True)

    x = torch.randint(0, cfg.vocab_size, (batch_size, seq_len), device=device)
    y = torch.randint(0, cfg.vocab_size, (batch_size, seq_len), device=device)

    torch.cuda.reset_peak_memory_stats()
    for _ in range(warmup):
        opt.zero_grad(set_to_none=True)
        with torch.autocast("cuda", dtype=torch.bfloat16):
            loss, _ = model(x, y)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(base_model.parameters(), 1.0)
        opt.step()
    torch.cuda.synchronize()

    t0 = time.perf_counter()
    last_ce = 0.0
    for _ in range(steps):
        opt.zero_grad(set_to_none=True)
        with torch.autocast("cuda", dtype=torch.bfloat16):
            loss, ce = model(x, y)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(base_model.parameters(), 1.0)
        opt.step()
        last_ce = float(ce.item())
    torch.cuda.synchronize()
    dt = time.perf_counter() - t0

    tokens_total = batch_size * seq_len * steps
    tok_per_s = tokens_total / dt
    # Standard 6*N*D FLOPs approximation for forward+backward dense Transformer
    achieved_tflops = (6.0 * n_params * tok_per_s) / 1e12
    peak_mem_gb = torch.cuda.max_memory_allocated() / (1024**3)
    hours_for_2b_1node = (2e9 / tok_per_s) / 3600.0
    hours_for_2b_2node_est = hours_for_2b_1node / 1.85  # conservative 92.5% DDP scaling

    # Verify safetensors save/reload roundtrip (excluding tied duplicate key)
    st_path = Path("/tmp/rai100m_verify.safetensors")
    tensors = {k: v.detach().cpu().contiguous() for k, v in base_model.state_dict().items() if k != "lm_head.weight"}
    safetensors_save(tensors, str(st_path))
    reloaded = safetensors_load(str(st_path))
    assert set(reloaded.keys()) == set(tensors.keys())
    assert torch.equal(reloaded["tok_emb.weight"], tensors["tok_emb.weight"])
    st_sha = hashlib.sha256(st_path.read_bytes()).hexdigest()
    st_mb = round(st_path.stat().st_size / (1024**2), 2)
    st_path.unlink()

    return {
        "mode": "torch.compile" if compile_model else "eager",
        "gpu": torch.cuda.get_device_name(0),
        "torch": torch.__version__,
        "cuda": torch.version.cuda,
        "config": asdict(cfg),
        "params": n_params,
        "batch_size": batch_size,
        "seq_len": seq_len,
        "tokens_per_step": batch_size * seq_len,
        "steps_timed": steps,
        "elapsed_sec": round(dt, 3),
        "tokens_per_sec": round(tok_per_s, 1),
        "achieved_tflops_6nd": round(achieved_tflops, 2),
        "peak_mem_gb": round(peak_mem_gb, 2),
        "hours_for_2b_tokens_1x_gb10": round(hours_for_2b_1node, 2),
        "hours_for_2b_tokens_2x_gb10_est": round(hours_for_2b_2node_est, 2),
        "last_ce_loss": round(last_ce, 4),
        "safetensors_mb": st_mb,
        "safetensors_sha256": st_sha[:16],
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--batch-size", type=int, default=8)
    p.add_argument("--seq-len", type=int, default=1024)
    p.add_argument("--warmup", type=int, default=5)
    p.add_argument("--steps", type=int, default=20)
    args = p.parse_args()

    results = []
    for compiled in (False, True):
        res = run_benchmark(args.batch_size, args.seq_len, args.warmup, args.steps, compiled)
        results.append(res)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
