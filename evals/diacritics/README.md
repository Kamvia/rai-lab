# Romanian Diacritics Evaluation (`evals/diacritics/`)

## Dataset & Harness (100% Original, Apache 2.0)

- **`pairs_108.jsonl`:** **108 original hand-written Romanian reading-comprehension pairs** authored in this repository (`evals/diacritics/build_pairs_108.py`, `9` everyday/institutional domains × `12` items, validated with `run_multi.load_pairs_jsonl()`).
- **`run_multi.py`:** Self-contained OpenAI-compatible and local vLLM/HF evaluator with `--control` (`108 original + 108 plain + 108 repeat = 324 prompts`), reporting both strict exact-span accuracy (`score_exact_match`) and word-boundary match accuracy (`score_boundary_match`) with 95% Wilson CIs.
- **Results:** `results/diacritics/DIACRITICS_108_REPORT.md` and https://huggingface.co/datasets/ursuciprian/rai-diacritics-108.

## Summary of `n = 108` Results

- Across all three instruction-tuned models evaluated on `108` pairs (`Qwen4-35B-A3B`, `RoLlama3.1-8b-Instruct`, `RoGemma2-9b-Instruct`), stripping diacritics from Romanian reading-comprehension questions produces **near-zero boundary-match accuracy change** (`+0.0 pp`, `-1.9 pp`, `+0.9 pp` — all within overlapping 95% Wilson CIs).
- `RoGemma2-9b-Instruct` hit `max_tokens=128` on `324/324` prompts under vLLM (verbose formatting prevented strict exact-span matches while boundary-match accuracy remained `92.6% -> 93.5%`).
- `faur-ai/LLMic_v2` (base model without chat template) scored `36.1% -> 30.6%` (`-5.6 pp` boundary, `117/324` truncated).
