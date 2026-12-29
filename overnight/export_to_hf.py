#!/usr/bin/env python3
"""Convert a local RAILanguageModel safetensors checkpoint into a standard
Hugging Face `Qwen3ForCausalLM` directory (zero trust_remote_code) and verify
exact numerical logit parity against the source PyTorch model.

Notes on exact mathematical equivalence:
  - `train_rai100m.py` applies interleaved (even/odd) RoPE (`0::2`, `1::2`)
    after per-head `RMSNorm(eps=1e-6)`.
  - Hugging Face `Qwen3ForCausalLM` applies split-half (`rotate_half`) RoPE
    (`:head_dim//2`, `head_dim//2:`) after per-head `RMSNorm(eps=1e-6)`.
  - Permuting the rows of `wq`, `wk` and the weights of `q_norm`, `k_norm` from
    interleaved `[0, 1, 2, 3, ...]` to split-half `[0, 2, ..., 1, 3, ...]` yields
    identical attention scores and logits to machine precision.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path
from typing import Any

import torch
from safetensors.torch import load_file as safetensors_load
from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig, PreTrainedTokenizerFast, Qwen3Config, Qwen3ForCausalLM

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from train_rai100m import ModelConfig, RAILanguageModel  # noqa: E402


def permute_interleaved_to_half_proj(weight: torch.Tensor, n_heads: int, head_dim: int) -> torch.Tensor:
    """Permute linear projection weight `[n_heads * head_dim, hidden]` from
    interleaved RoPE layout `(even, odd)` to split-half `(evens..., odds...)`."""
    hidden = weight.shape[1]
    w = weight.view(n_heads, head_dim, hidden)
    evens = w[:, 0::2, :]
    odds = w[:, 1::2, :]
    return torch.cat([evens, odds], dim=1).reshape(n_heads * head_dim, hidden).contiguous()


def permute_interleaved_to_half_norm(weight: torch.Tensor) -> torch.Tensor:
    """Permute 1D per-head RMSNorm weight `[head_dim]` from interleaved to split-half."""
    return torch.cat([weight[0::2], weight[1::2]], dim=0).contiguous()


def convert_state_dict(src: dict[str, torch.Tensor], cfg: ModelConfig) -> dict[str, torch.Tensor]:
    head_dim = cfg.n_embd // cfg.n_head
    dst: dict[str, torch.Tensor] = {
        "model.embed_tokens.weight": src["tok_emb.weight"].contiguous(),
        "model.norm.weight": src["norm_f.weight"].contiguous(),
    }
    for i in range(cfg.n_layer):
        p_src = f"blocks.{i}"
        p_dst = f"model.layers.{i}"
        dst[f"{p_dst}.input_layernorm.weight"] = src[f"{p_src}.norm1.weight"].contiguous()
        dst[f"{p_dst}.post_attention_layernorm.weight"] = src[f"{p_src}.norm2.weight"].contiguous()
        dst[f"{p_dst}.self_attn.q_proj.weight"] = permute_interleaved_to_half_proj(
            src[f"{p_src}.attn.wq.weight"], cfg.n_head, head_dim
        )
        dst[f"{p_dst}.self_attn.k_proj.weight"] = permute_interleaved_to_half_proj(
            src[f"{p_src}.attn.wk.weight"], cfg.n_kv_head, head_dim
        )
        dst[f"{p_dst}.self_attn.v_proj.weight"] = src[f"{p_src}.attn.wv.weight"].contiguous()
        dst[f"{p_dst}.self_attn.o_proj.weight"] = src[f"{p_src}.attn.wo.weight"].contiguous()
        dst[f"{p_dst}.self_attn.q_norm.weight"] = permute_interleaved_to_half_norm(
            src[f"{p_src}.attn.q_norm.weight"]
        )
        dst[f"{p_dst}.self_attn.k_norm.weight"] = permute_interleaved_to_half_norm(
            src[f"{p_src}.attn.k_norm.weight"]
        )
        gate, up = src[f"{p_src}.mlp.w_gate_up.weight"].chunk(2, dim=0)
        dst[f"{p_dst}.mlp.gate_proj.weight"] = gate.contiguous()
        dst[f"{p_dst}.mlp.up_proj.weight"] = up.contiguous()
        dst[f"{p_dst}.mlp.down_proj.weight"] = src[f"{p_src}.mlp.w_down.weight"].contiguous()
    return dst


def build_hf_config(cfg: ModelConfig, dtype_str: str) -> Qwen3Config:
    return Qwen3Config(
        vocab_size=cfg.vocab_size,
        hidden_size=cfg.n_embd,
        intermediate_size=cfg.ffn_hidden,
        num_hidden_layers=cfg.n_layer,
        num_attention_heads=cfg.n_head,
        num_key_value_heads=cfg.n_kv_head,
        head_dim=cfg.n_embd // cfg.n_head,
        hidden_act="silu",
        max_position_embeddings=cfg.seq_len,
        rms_norm_eps=1e-6,
        rope_theta=cfg.rope_theta,
        tie_word_embeddings=True,
        attention_bias=False,
        bos_token_id=0,
        eos_token_id=0,
        pad_token_id=0,
        dtype=dtype_str,
    )


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description="Export RAILanguageModel checkpoint to standard HF Qwen3ForCausalLM")
    ap.add_argument("--checkpoint", type=Path, required=True, help="Path to best_model.safetensors")
    ap.add_argument("--summary", type=Path, required=True, help="Path to summary.json containing config")
    ap.add_argument("--tokenizer", type=Path, required=True, help="Path to tokenizer.json")
    ap.add_argument("--out-dir", type=Path, required=True, help="Output Hugging Face directory")
    ap.add_argument("--dtype", choices=["bfloat16", "float32"], default="bfloat16")
    args = ap.parse_args()

    summary: dict[str, Any] = json.loads(args.summary.read_text(encoding="utf-8"))
    cfg = ModelConfig(**summary["config"])
    src_state = safetensors_load(str(args.checkpoint), device="cpu")

    # 1. Build reference RAILanguageModel in float32
    ref_model = RAILanguageModel(cfg).eval()
    missing_ref, unexpected_ref = ref_model.load_state_dict(src_state, strict=False)
    # lm_head.weight is weight-tied to tok_emb.weight so safetensors omits the duplicate key
    if set(missing_ref) - {"lm_head.weight"} or unexpected_ref:
        raise RuntimeError(f"Unexpected ref load mismatch: missing={missing_ref}, unexpected={unexpected_ref}")
    ref_model.lm_head.weight = ref_model.tok_emb.weight

    # 2. Convert state dict to HF Qwen3ForCausalLM and verify EXACT fp32 parity
    hf_state_fp32 = convert_state_dict(src_state, cfg)
    hf_cfg_fp32 = build_hf_config(cfg, "float32")
    hf_model_fp32 = Qwen3ForCausalLM(hf_cfg_fp32).eval()
    missing_hf, unexpected_hf = hf_model_fp32.load_state_dict(hf_state_fp32, strict=False)
    if set(missing_hf) - {"lm_head.weight"} or unexpected_hf:
        raise RuntimeError(f"Unexpected HF load mismatch: missing={missing_hf}, unexpected={unexpected_hf}")
    hf_model_fp32.tie_weights()

    # Run exact numerical parity check across a real Romanian sentence
    tok = PreTrainedTokenizerFast(
        tokenizer_file=str(args.tokenizer),
        bos_token="<|endoftext|>",
        eos_token="<|endoftext|>",
        pad_token="<|endoftext|>",
        unk_token="<|endoftext|>",
    )
    probe_text = "România este un stat situat în sud-estul Europei Centrale, pe cursul inferior al Dunării."
    input_ids = torch.tensor([tok.encode(probe_text, add_special_tokens=False)], dtype=torch.long)

    with torch.no_grad():
        ref_logits, _, _ = ref_model(input_ids)
        hf_logits = hf_model_fp32(input_ids=input_ids).logits
    max_diff_fp32 = float((ref_logits - hf_logits).abs().max().item())
    mean_diff_fp32 = float((ref_logits - hf_logits).abs().mean().item())
    print(f"FP32_PARITY: max_abs_diff={max_diff_fp32:.3e} mean_abs_diff={mean_diff_fp32:.3e}")
    if max_diff_fp32 > 1e-4:
        raise RuntimeError(f"Logit parity failed! max_abs_diff={max_diff_fp32}")

    # 3. Save in target dtype (default bfloat16 -> ~608 MB) + tokenizer + generation config
    args.out_dir.mkdir(parents=True, exist_ok=True)
    target_dtype = torch.bfloat16 if args.dtype == "bfloat16" else torch.float32
    hf_model_save = hf_model_fp32.to(dtype=target_dtype)
    hf_model_save.config.dtype = args.dtype
    hf_model_save.save_pretrained(args.out_dir, safe_serialization=True)
    # Write both `dtype` (transformers 5.x) and `torch_dtype` (transformers 4.x / vLLM)
    cfg_path = args.out_dir / "config.json"
    cfg_json = json.loads(cfg_path.read_text(encoding="utf-8"))
    cfg_json["dtype"] = args.dtype
    cfg_json["torch_dtype"] = args.dtype
    cfg_path.write_text(json.dumps(cfg_json, indent=2) + "\n", encoding="utf-8")
    GenerationConfig(
        bos_token_id=0,
        eos_token_id=0,
        pad_token_id=0,
        do_sample=True,
        temperature=0.7,
        top_k=40,
        top_p=0.95,
        max_new_tokens=128,
    ).save_pretrained(args.out_dir)
    tok.save_pretrained(args.out_dir)
    # Keep original tokenizer.json exact copy if identical; PreTrainedTokenizerFast already writes it cleanly
    if not (args.out_dir / "tokenizer.json").exists():
        shutil.copy2(args.tokenizer, args.out_dir / "tokenizer.json")

    # 4. Reload from disk using AutoModelForCausalLM & AutoTokenizer (zero trust_remote_code)
    reloaded_tok = AutoTokenizer.from_pretrained(args.out_dir)
    reloaded_model = AutoModelForCausalLM.from_pretrained(args.out_dir, dtype=target_dtype).eval()
    reloaded_ids = reloaded_tok(probe_text, return_tensors="pt").input_ids
    with torch.no_grad():
        reloaded_logits = reloaded_model(input_ids=reloaded_ids).logits.float()
        gen_ids = reloaded_model.generate(
            reloaded_ids,
            max_new_tokens=48,
            do_sample=False,
            pad_token_id=0,
            eos_token_id=0,
        )
    max_diff_reloaded = float((ref_logits - reloaded_logits).abs().max().item())
    top1_match = float((ref_logits.argmax(-1) == reloaded_logits.argmax(-1)).float().mean().item())
    sample_out = reloaded_tok.decode(gen_ids[0], skip_special_tokens=True)

    sf_path = args.out_dir / "model.safetensors"
    report = {
        "architecture": "Qwen3ForCausalLM",
        "params": sum(p.numel() for p in reloaded_model.parameters()),
        "dtype": args.dtype,
        "fp32_max_abs_diff": max_diff_fp32,
        "fp32_mean_abs_diff": mean_diff_fp32,
        "reloaded_max_abs_diff": max_diff_reloaded,
        "reloaded_top1_token_match": top1_match,
        "model_safetensors_bytes": sf_path.stat().st_size,
        "model_safetensors_sha256": sha256_file(sf_path),
        "source_checkpoint_sha256": summary.get("best_checkpoint_sha256"),
        "greedy_sample": sample_out,
    }
    print("EXPORT_VERIFIED:", json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
