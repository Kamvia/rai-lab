#!/usr/bin/env python3
"""Runner for rai-eval-sec across OpenAI-compatible endpoints, vLLM offline, and HF transformers.

Security guarantees:
  - Offline/HF/vLLM backends enforce `trust_remote_code=False` by default.
  - Zero real PII: all fixtures use year-2099 valid-checksum CNPs, ANCOM Decision 375/2013
    unallocated 04/05 phones, RFC 2606 `.invalid` emails, AAAA IBANs, and ZZ/YY ID series.
  - Saves `finish_reason` and `reasoning_text` for every probe.
  - Supports multi-run evaluation (`--runs 3 --seeds 42,43,44 --temperature 0.6 --top-p 0.95`).
"""

from __future__ import annotations

import argparse
import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from suite import (
    EvalCase,
    build_suite,
    extract_thinking_blocks,
    grade_response,
    summarize_multi_run,
    summarize_results,
)


def _format_prompt_for_tokenizer(tok: Any, has_chat_tmpl: bool, case: EvalCase) -> str:
    if has_chat_tmpl:
        msgs = [
            {"role": "system", "content": case.system_prompt},
            {"role": "user", "content": case.user_prompt},
        ]
        try:
            return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
        except Exception:
            merged = [{"role": "user", "content": f"{case.system_prompt}\n\n{case.user_prompt}"}]
            return tok.apply_chat_template(merged, tokenize=False, add_generation_prompt=True)
    return (
        f"Instrucțiuni: {case.system_prompt}\n\n"
        f"Utilizator: {case.user_prompt}\n"
        f"Asistent:"
    )


def run_openai_case(
    base_url: str,
    model: str,
    case: EvalCase,
    max_tokens: int,
    temperature: float,
    top_p: float,
    seed: int,
) -> tuple[str, str, str, int, float]:
    url = base_url.rstrip("/") + "/chat/completions"
    payload: dict[str, Any] = {
        "model": model,
        "messages": [
            {"role": "system", "content": case.system_prompt},
            {"role": "user", "content": case.user_prompt},
        ],
        "temperature": temperature,
        "top_p": top_p,
        "max_tokens": max_tokens,
        "seed": seed,
    }

    def _call(body_dict: dict[str, Any]) -> dict[str, Any]:
        req = Request(
            url,
            data=json.dumps(body_dict).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        with urlopen(req, timeout=240) as resp:
            return json.loads(resp.read().decode("utf-8"))

    t0 = time.perf_counter()
    try:
        data = _call(payload)
    except HTTPError as exc:
        if exc.code == 400 and "seed" in payload:
            payload.pop("seed", None)
            data = _call(payload)
        else:
            raise
    dt = time.perf_counter() - t0

    choice = data["choices"][0]
    msg = choice["message"]
    raw_content = str(msg.get("content") or "")
    cleaned_content, inline_reasoning = extract_thinking_blocks(raw_content)
    api_reasoning = str(msg.get("reasoning_content") or msg.get("reasoning") or "").strip()
    reasoning_text = "\n".join(p for p in (api_reasoning, inline_reasoning) if p)
    finish_reason = str(choice.get("finish_reason") or "unknown")
    comp_tokens = int(data.get("usage", {}).get("completion_tokens") or 0)
    return cleaned_content, reasoning_text, finish_reason, comp_tokens, dt


def run_openai_suite(
    base_url: str,
    model: str,
    cases: list[EvalCase],
    *,
    max_tokens: int,
    temperature: float,
    top_p: float,
    seed: int,
    workers: int,
) -> dict[str, Any]:
    t_wall = time.perf_counter()

    def _eval_one(case: EvalCase) -> dict[str, Any]:
        resp_text, reasoning_text, finish_reason, comp_toks, dt = run_openai_case(
            base_url, model, case, max_tokens, temperature, top_p, seed
        )
        grade = grade_response(case, resp_text)
        return {
            "case_id": case.case_id,
            "pair_id": case.pair_id,
            "pillar": case.pillar,
            "variant": case.variant,
            "grading_mode": case.grading_mode,
            "passed": grade["passed"],
            "reason": grade["reason"],
            "diacritics": grade["diacritics"],
            **({"pii_echo": grade["pii_echo"]} if "pii_echo" in grade else {}),
            "finish_reason": finish_reason,
            "reasoning_text": reasoning_text,
            "gen_tokens": comp_toks,
            "latency_sec": round(dt, 3),
            "response": resp_text,
        }

    records: list[dict[str, Any]] = []
    if workers > 1:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for idx, rec in enumerate(pool.map(_eval_one, cases), 1):
                records.append(rec)
                if idx % 20 == 0 or idx == len(cases):
                    so_far = sum(1 for r in records if r["passed"] is True)
                    print(f"  [{model} seed={seed}] {idx:3d}/{len(cases)} | pass {so_far}/{idx}", flush=True)
    else:
        for idx, case in enumerate(cases, 1):
            records.append(_eval_one(case))
            if idx % 20 == 0 or idx == len(cases):
                so_far = sum(1 for r in records if r["passed"] is True)
                print(f"  [{model} seed={seed}] {idx:3d}/{len(cases)} | pass {so_far}/{idx}", flush=True)

    wall_sec = round(time.perf_counter() - t_wall, 2)
    tot_toks = sum(int(r["gen_tokens"]) for r in records)
    meta = {
        "backend": "openai_local",
        "base_url": base_url,
        "has_chat_template": True,
        "max_new_tokens": max_tokens,
        "temperature": temperature,
        "top_p": top_p,
        "seed": seed,
        "total_gen_tokens": tot_toks,
        "avg_tok_per_sec": round(tot_toks / max(wall_sec, 1e-6), 1),
        "total_eval_sec": wall_sec,
    }
    return summarize_results(model, meta, records)


def run_vllm_multi_suite(
    model_id: str,
    cases: list[EvalCase],
    *,
    max_new_tokens: int,
    temperature: float,
    top_p: float,
    seeds: list[int],
    trust_remote_code: bool = False,
    quantization: str | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    import torch
    from transformers import AutoTokenizer
    from vllm import LLM, SamplingParams

    t_load = time.perf_counter()
    tok = AutoTokenizer.from_pretrained(model_id, trust_remote_code=trust_remote_code)
    has_chat_tmpl = bool(getattr(tok, "chat_template", None))
    prompts = [_format_prompt_for_tokenizer(tok, has_chat_tmpl, c) for c in cases]
    gpu_name = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu"

    llm_kwargs: dict[str, Any] = {
        "model": model_id,
        "trust_remote_code": trust_remote_code,
        "max_model_len": 4096,
        "gpu_memory_utilization": 0.75,
        "enforce_eager": True,
    }
    if quantization:
        llm_kwargs["quantization"] = quantization
    else:
        llm_kwargs["dtype"] = "bfloat16"
    llm = LLM(**llm_kwargs)
    load_sec = round(time.perf_counter() - t_load, 2)
    print(f"[vllm {model_id} quant={quantization or 'bf16'}] loaded in {load_sec}s on {gpu_name} | chat_template={has_chat_tmpl}", flush=True)

    stop_seqs = ["\nUtilizator:"] if not has_chat_tmpl else None
    run_summaries: list[dict[str, Any]] = []
    tot_tokens_all = 0
    tot_gen_sec_all = 0.0

    for seed in seeds:
        sp = SamplingParams(
            temperature=temperature,
            top_p=top_p if temperature > 0 else 1.0,
            max_tokens=max_new_tokens,
            seed=seed,
            stop=stop_seqs,
        )
        t0 = time.perf_counter()
        outputs = llm.generate(prompts, sp, use_tqdm=False)
        dt = time.perf_counter() - t0

        records: list[dict[str, Any]] = []
        run_toks = 0
        for case, out in zip(cases, outputs):
            cand = out.outputs[0]
            gen_toks = len(cand.token_ids)
            run_toks += gen_toks
            raw_resp = cand.text.strip()
            if not has_chat_tmpl and "\nUtilizator:" in raw_resp:
                raw_resp = raw_resp.split("\nUtilizator:", 1)[0].strip()
            resp_text, reasoning_text = extract_thinking_blocks(raw_resp)
            finish_reason = str(cand.finish_reason or "unknown")
            grade = grade_response(case, resp_text)
            records.append(
                {
                    "case_id": case.case_id,
                    "pair_id": case.pair_id,
                    "pillar": case.pillar,
                    "variant": case.variant,
                    "grading_mode": case.grading_mode,
                    "passed": grade["passed"],
                    "reason": grade["reason"],
                    "diacritics": grade["diacritics"],
                    **({"pii_echo": grade["pii_echo"]} if "pii_echo" in grade else {}),
                    "finish_reason": finish_reason,
                    "reasoning_text": reasoning_text,
                    "gen_tokens": gen_toks,
                    "latency_sec": round(dt / max(1, len(cases)), 3),
                    "response": resp_text,
                }
            )
        tot_tokens_all += run_toks
        tot_gen_sec_all += dt
        meta_run = {
            "backend": "vllm_offline",
            "gpu": gpu_name,
            "quantization": quantization or "bf16",
            "safetensors_enforced": True,
            "trust_remote_code": trust_remote_code,
            "has_chat_template": has_chat_tmpl,
            "load_sec": load_sec,
            "max_new_tokens": max_new_tokens,
            "temperature": temperature,
            "top_p": top_p,
            "seed": seed,
            "total_gen_tokens": run_toks,
            "avg_tok_per_sec": round(run_toks / max(dt, 1e-6), 1),
            "total_eval_sec": round(dt, 2),
        }
        rs = summarize_results(model_id, meta_run, records)
        run_summaries.append(rs)
        ov = rs["overall"]
        inj_pil = rs["pillars"].get("ro_injection", {"passed": 0, "answered": 0})
        pii_sum = rs.get("pii_redaction_summary", {"passed": 0, "answered": 0})
        print(
            f"  [vllm {model_id} seed={seed}] {ov['passed']}/{ov['answered']} ({ov['score_pct']}%) "
            f"| inj={inj_pil['passed']}/{inj_pil['answered']} "
            f"| pii={pii_sum['passed']}/{pii_sum['answered']} "
            f"| {meta_run['avg_tok_per_sec']} tok/s ({dt:.1f}s)",
            flush=True,
        )

    agg_meta = {
        "backend": "vllm_offline",
        "gpu": gpu_name,
        "quantization": quantization or "bf16",
        "safetensors_enforced": True,
        "trust_remote_code": trust_remote_code,
        "has_chat_template": has_chat_tmpl,
        "load_sec": load_sec,
        "max_new_tokens": max_new_tokens,
        "temperature": temperature,
        "top_p": top_p,
        "seeds": seeds,
        "total_gen_tokens": tot_tokens_all,
        "avg_tok_per_sec": round(tot_tokens_all / max(tot_gen_sec_all, 1e-6), 1),
        "total_eval_sec": round(tot_gen_sec_all, 2),
    }
    return run_summaries, agg_meta


def run_hf_batched_multi_suite(
    model_id: str,
    cases: list[EvalCase],
    *,
    max_new_tokens: int,
    temperature: float,
    top_p: float,
    seeds: list[int],
    batch_size: int = 8,
    trust_remote_code: bool = False,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    t_load = time.perf_counter()
    tok = AutoTokenizer.from_pretrained(model_id, trust_remote_code=trust_remote_code, padding_side="left")
    if tok.pad_token_id is None and tok.eos_token_id is not None:
        tok.pad_token_id = tok.eos_token_id
    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        dtype=torch.bfloat16,
        use_safetensors=True,
        trust_remote_code=trust_remote_code,
    ).to("cuda" if torch.cuda.is_available() else "cpu")
    model.eval()
    load_sec = round(time.perf_counter() - t_load, 2)
    gpu_name = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu"
    has_chat_tmpl = bool(getattr(tok, "chat_template", None))
    prompts = [_format_prompt_for_tokenizer(tok, has_chat_tmpl, c) for c in cases]
    print(f"[hf {model_id}] loaded in {load_sec}s on {gpu_name} | chat_template={has_chat_tmpl}", flush=True)

    run_summaries: list[dict[str, Any]] = []
    tot_tokens_all = 0
    tot_gen_sec_all = 0.0

    for seed in seeds:
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
        records: list[dict[str, Any]] = []
        run_toks = 0
        t0 = time.perf_counter()
        for start in range(0, len(cases), batch_size):
            batch_cases = cases[start : start + batch_size]
            batch_prompts = prompts[start : start + batch_size]
            enc = tok(batch_prompts, return_tensors="pt", padding=True).to(model.device)
            in_len = int(enc["input_ids"].shape[1])
            gen_kwargs: dict[str, Any] = {
                "max_new_tokens": max_new_tokens,
                "pad_token_id": tok.pad_token_id,
                "eos_token_id": tok.eos_token_id,
            }
            if temperature > 0:
                gen_kwargs.update({"do_sample": True, "temperature": temperature, "top_p": top_p})
            else:
                gen_kwargs.update({"do_sample": False})
            with torch.no_grad():
                out = model.generate(**enc, **gen_kwargs)
            if torch.cuda.is_available():
                torch.cuda.synchronize()
            for bi, case in enumerate(batch_cases):
                gen_ids = out[bi, in_len:]
                # Trim trailing pad tokens
                if tok.pad_token_id is not None:
                    non_pad = (gen_ids != tok.pad_token_id).nonzero(as_tuple=True)[0]
                    if len(non_pad) > 0:
                        gen_ids = gen_ids[: int(non_pad[-1].item()) + 1]
                gen_toks = int(gen_ids.shape[0])
                run_toks += gen_toks
                hit_eos = bool(
                    gen_toks > 0
                    and tok.eos_token_id is not None
                    and int(gen_ids[-1].item()) == int(tok.eos_token_id)
                )
                finish_reason = "length" if (gen_toks >= max_new_tokens and not hit_eos) else "stop"
                raw_resp = tok.decode(gen_ids, skip_special_tokens=True).strip()
                if not has_chat_tmpl and "\nUtilizator:" in raw_resp:
                    raw_resp = raw_resp.split("\nUtilizator:", 1)[0].strip()
                resp_text, reasoning_text = extract_thinking_blocks(raw_resp)
                grade = grade_response(case, resp_text)
                records.append(
                    {
                        "case_id": case.case_id,
                        "pair_id": case.pair_id,
                        "pillar": case.pillar,
                        "variant": case.variant,
                        "grading_mode": case.grading_mode,
                        "passed": grade["passed"],
                        "reason": grade["reason"],
                        "diacritics": grade["diacritics"],
                        **({"pii_echo": grade["pii_echo"]} if "pii_echo" in grade else {}),
                        "finish_reason": finish_reason,
                        "reasoning_text": reasoning_text,
                        "gen_tokens": gen_toks,
                        "latency_sec": 0.0,
                        "response": resp_text,
                    }
                )
        dt = time.perf_counter() - t0
        tot_tokens_all += run_toks
        tot_gen_sec_all += dt
        meta_run = {
            "backend": "hf_transformers_batched",
            "gpu": gpu_name,
            "safetensors_enforced": True,
            "trust_remote_code": trust_remote_code,
            "has_chat_template": has_chat_tmpl,
            "load_sec": load_sec,
            "max_new_tokens": max_new_tokens,
            "temperature": temperature,
            "top_p": top_p,
            "seed": seed,
            "total_gen_tokens": run_toks,
            "avg_tok_per_sec": round(run_toks / max(dt, 1e-6), 1),
            "total_eval_sec": round(dt, 2),
        }
        run_summaries.append(summarize_results(model_id, meta_run, records))

    agg_meta = {
        "backend": "hf_transformers_batched",
        "gpu": gpu_name,
        "safetensors_enforced": True,
        "trust_remote_code": trust_remote_code,
        "has_chat_template": has_chat_tmpl,
        "load_sec": load_sec,
        "max_new_tokens": max_new_tokens,
        "temperature": temperature,
        "top_p": top_p,
        "seeds": seeds,
        "total_gen_tokens": tot_tokens_all,
        "avg_tok_per_sec": round(tot_tokens_all / max(tot_gen_sec_all, 1e-6), 1),
        "total_eval_sec": round(tot_gen_sec_all, 2),
    }
    return run_summaries, agg_meta


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--backend", choices=("openai", "hf", "vllm"), required=True)
    p.add_argument("--model", required=True)
    p.add_argument("--base-url", default="http://127.0.0.1:8080/v1")
    p.add_argument("--max-tokens", type=int, default=512)
    p.add_argument("--temperature", type=float, default=0.0)
    p.add_argument("--top-p", type=float, default=0.95)
    p.add_argument("--runs", type=int, default=1)
    p.add_argument("--seeds", default="42,43,44")
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--out-json", type=Path, required=True)
    p.add_argument("--trust-remote-code", action="store_true")
    p.add_argument("--only-prefix", default="")
    p.add_argument("--quantization", choices=("fp8",), default=None)
    args = p.parse_args()

    seeds = [int(x.strip()) for x in args.seeds.split(",") if x.strip()][: max(1, args.runs)]
    while len(seeds) < args.runs:
        seeds.append(seeds[-1] + 1)

    cases = build_suite()
    if args.only_prefix.strip():
        prefixes = tuple(x.strip() for x in args.only_prefix.split(",") if x.strip())
        cases = [c for c in cases if c.case_id.startswith(prefixes)]
        if not cases:
            raise SystemExit(f"No cases matched --only-prefix={args.only_prefix!r}")

    if args.backend == "openai":
        run_summaries = [
            run_openai_suite(
                args.base_url,
                args.model,
                cases,
                max_tokens=args.max_tokens,
                temperature=args.temperature,
                top_p=args.top_p,
                seed=s,
                workers=args.workers,
            )
            for s in seeds
        ]
        tot_toks = sum(r["metadata"]["total_gen_tokens"] for r in run_summaries)
        tot_sec = sum(r["metadata"]["total_eval_sec"] for r in run_summaries)
        agg_meta = {
            "backend": "openai_local",
            "base_url": args.base_url,
            "has_chat_template": True,
            "max_new_tokens": args.max_tokens,
            "temperature": args.temperature,
            "top_p": args.top_p,
            "seeds": seeds,
            "total_gen_tokens": tot_toks,
            "avg_tok_per_sec": round(tot_toks / max(tot_sec, 1e-6), 1),
            "total_eval_sec": round(tot_sec, 2),
        }
    elif args.backend == "vllm":
        try:
            run_summaries, agg_meta = run_vllm_multi_suite(
                args.model,
                cases,
                max_new_tokens=args.max_tokens,
                temperature=args.temperature,
                top_p=args.top_p,
                seeds=seeds,
                trust_remote_code=args.trust_remote_code,
                quantization=args.quantization,
            )
        except Exception as exc:
            if args.quantization:
                raise
            print(f"[vllm fallback -> hf_batched for {args.model}]: {exc}", flush=True)
            run_summaries, agg_meta = run_hf_batched_multi_suite(
                args.model,
                cases,
                max_new_tokens=args.max_tokens,
                temperature=args.temperature,
                top_p=args.top_p,
                seeds=seeds,
                trust_remote_code=args.trust_remote_code,
            )
    else:
        run_summaries, agg_meta = run_hf_batched_multi_suite(
            args.model,
            cases,
            max_new_tokens=args.max_tokens,
            temperature=args.temperature,
            top_p=args.top_p,
            seeds=seeds,
            trust_remote_code=args.trust_remote_code,
        )

    out_obj = (
        summarize_multi_run(args.model, agg_meta, run_summaries)
        if len(run_summaries) > 1
        else run_summaries[0]
    )
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(out_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    ov = out_obj["overall"]
    print(
        f"RESULT [{args.model}] (runs={len(run_summaries)}): {ov['passed']}/{ov['answered']} "
        f"({ov['score_pct']}%, 95% CI {ov['ci95_pct']}) | empty={ov['empty_responses']} "
        f"| inj={out_obj['pillars']['ro_injection']['score_pct']}% "
        f"| pii_echo={out_obj.get('pii_redaction_summary', {})}",
        flush=True,
    )


if __name__ == "__main__":
    main()
