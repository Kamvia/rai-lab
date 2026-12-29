#!/usr/bin/env python3
"""Muon Optimizer (Newton-Schulz Orthogonalized Momentum) + Hybrid AdamW Partitioner (#g1 SOTA, Issue #4).

Implements the Moonlight / Keller Jordan Muon update for 2D hidden weight matrices
paired with AdamW for embeddings, lm_head, 1D depthwise convs, and RMSNorm weights:
  - 5-step quintic Newton-Schulz polar-factor approximation in bfloat16/float32
  - Moonlight RMS-matched update scaling: 0.2 * sqrt(max(A, B)) so lr & weight_decay
    transfer cleanly from AdamW baselines
  - Decoupled weight decay + Nesterov momentum (default beta=0.95)
  - Lazy torch import so stdlib-only CI environments stay clean.
"""

from __future__ import annotations

import math
from typing import Any


def moonlight_rms_scale(rows: int, cols: int) -> float:
    """Moonlight (Liu et al. 2025) scaling factor matching AdamW update RMS (~0.2)."""
    return 0.2 * math.sqrt(max(rows, cols))


def classify_muon_param_names(named_shapes: list[tuple[str, tuple[int, ...]]]) -> tuple[list[str], list[str], list[str]]:
    """Partition model parameters into (muon_2d_hidden, adamw_decay, adamw_nodecay).

    Embeddings, lm_head, routers, 1D norms, and depthwise convs stay on AdamW;
    all internal 2D Linear projection matrices (attention QKV/O, FFN gate/up/down) use Muon.
    """
    muon_names: list[str] = []
    adam_decay: list[str] = []
    adam_nodecay: list[str] = []
    for name, shape in named_shapes:
        lname = name.lower()
        is_embed_or_head = any(k in lname for k in ("tok_emb", "byte_emb", "lm_head", "embed", "router"))
        if len(shape) == 2 and not is_embed_or_head and min(shape) >= 16:
            muon_names.append(name)
        elif len(shape) >= 2:
            adam_decay.append(name)
        else:
            adam_nodecay.append(name)
    return muon_names, adam_decay, adam_nodecay


def zeropower_via_newtonschulz5(g: Any, steps: int = 5, eps: float = 1e-7) -> Any:
    """Quintic Newton-Schulz orthogonalization approximating UV^T for 2D matrix G."""
    import torch

    assert g.ndim == 2, f"Expected 2D matrix, got shape {tuple(g.shape)}"
    a, b, c = (3.4445, -4.7750, 2.0315)
    compute_dtype = torch.bfloat16 if g.is_cuda else torch.float32
    x = g.to(dtype=compute_dtype)
    transposed = x.size(0) > x.size(1)
    if transposed:
        x = x.T
    x = x / (x.norm() + eps)
    for _ in range(steps):
        a_mat = x @ x.T
        b_mat = b * a_mat + c * (a_mat @ a_mat)
        x = a * x + b_mat @ x
    if transposed:
        x = x.T
    return x.to(dtype=g.dtype)


def build_muon_adamw_optimizer(
    model: Any,
    muon_lr: float = 0.02,
    adamw_lr: float = 6e-4,
    weight_decay: float = 0.1,
    momentum: float = 0.95,
    ns_steps: int = 5,
    nesterov: bool = True,
) -> Any:
    """Build a combined Muon (2D hidden matrices) + AdamW (embed/head/norms/conv) optimizer."""
    import torch

    named_params = list(model.named_parameters())
    muon_set, adam_decay_set, adam_nodecay_set = (
        set(xs) for xs in classify_muon_param_names([(n, tuple(p.shape)) for n, p in named_params if p.requires_grad])
    )
    muon_params = [p for n, p in named_params if n in muon_set]
    adam_decay = [p for n, p in named_params if n in adam_decay_set]
    adam_nodecay = [p for n, p in named_params if n in adam_nodecay_set]

    class HybridMuonAdamW(torch.optim.Optimizer):
        def __init__(self) -> None:
            groups: list[dict[str, Any]] = []
            if muon_params:
                groups.append(
                    {
                        "params": muon_params,
                        "lr": muon_lr,
                        "weight_decay": weight_decay,
                        "momentum": momentum,
                        "ns_steps": ns_steps,
                        "nesterov": nesterov,
                        "use_muon": True,
                        "base_lr": muon_lr,
                    }
                )
            if adam_decay:
                groups.append(
                    {
                        "params": adam_decay,
                        "lr": adamw_lr,
                        "weight_decay": weight_decay,
                        "betas": (0.9, 0.95),
                        "eps": 1e-8,
                        "use_muon": False,
                        "base_lr": adamw_lr,
                    }
                )
            if adam_nodecay:
                groups.append(
                    {
                        "params": adam_nodecay,
                        "lr": adamw_lr,
                        "weight_decay": 0.0,
                        "betas": (0.9, 0.95),
                        "eps": 1e-8,
                        "use_muon": False,
                        "base_lr": adamw_lr,
                    }
                )
            super().__init__(groups, defaults={})

        def set_lr_scale(self, scale: float) -> None:
            for g in self.param_groups:
                g["lr"] = g["base_lr"] * scale

        @torch.no_grad()
        def step(self, closure: Any = None) -> Any:
            loss = closure() if closure is not None else None
            for group in self.param_groups:
                lr = group["lr"]
                wd = group["weight_decay"]
                if group["use_muon"]:
                    beta = group["momentum"]
                    steps = group["ns_steps"]
                    nes = group["nesterov"]
                    for p in group["params"]:
                        if p.grad is None:
                            continue
                        g = p.grad
                        st = self.state[p]
                        if "momentum_buffer" not in st:
                            st["momentum_buffer"] = torch.zeros_like(g)
                        buf = st["momentum_buffer"]
                        buf.lerp_(g, 1.0 - beta)
                        update = g.lerp(buf, beta) if nes else buf
                        ortho = zeropower_via_newtonschulz5(update, steps=steps)
                        scale = moonlight_rms_scale(p.size(0), p.size(1))
                        if wd > 0.0:
                            p.mul_(1.0 - lr * wd)
                        p.add_(ortho, alpha=-lr * scale)
                else:
                    beta1, beta2 = group["betas"]
                    eps = group["eps"]
                    for p in group["params"]:
                        if p.grad is None:
                            continue
                        g = p.grad.float()
                        st = self.state[p]
                        if "step" not in st:
                            st["step"] = 0
                            st["exp_avg"] = torch.zeros_like(g)
                            st["exp_avg_sq"] = torch.zeros_like(g)
                        st["step"] += 1
                        t = st["step"]
                        m = st["exp_avg"]
                        v = st["exp_avg_sq"]
                        m.mul_(beta1).add_(g, alpha=1.0 - beta1)
                        v.mul_(beta2).addcmul_(g, g, value=1.0 - beta2)
                        m_hat = m / (1.0 - beta1**t)
                        v_hat = v / (1.0 - beta2**t)
                        if wd > 0.0:
                            p.mul_(1.0 - lr * wd)
                        p.add_((m_hat / (v_hat.sqrt() + eps)).to(dtype=p.dtype), alpha=-lr)
            return loss

    return HybridMuonAdamW()
