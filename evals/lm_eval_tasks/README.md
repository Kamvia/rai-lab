# `#g4` Drop-In `lm-evaluation-harness` & `LightEval` Task Plugins

![G4 Harness Plugins Live Smoke](../../results/g4_harness_plugins/harness_plugins_chart.svg)

Drop-in Apache-2.0 evaluation task plugins exporting `ursuciprian/rai-eval-sec` (`100` probes: `98` automated + `2` manual) and `ursuciprian/rai-diacritics-108` (`108` original + plain pairs) for **OpenLLM-Ro `lm-evaluation-harness`** and **Hugging Face `LightEval`**, reusing the exact verified graders from `evals/rai_eval_sec/suite.py` and `evals/diacritics/run_multi.py`.

## Usage

```bash
# OpenLLM-Ro / EleutherAI lm-evaluation-harness
lm_eval --model vllm \
  --model_args pretrained=OpenLLM-Ro/RoLlama3.1-8b-Instruct,dtype=bfloat16 \
  --include_path evals/lm_eval_tasks \
  --tasks rai_eval_sec,rai_diacritics_108,rai_diacritics_108_plain

# Hugging Face LightEval
lighteval vllm "pretrained=OpenLLM-Ro/RoLlama3.1-8b-Instruct" \
  "community|rai:eval_sec|0|0,community|rai:diacritics_108|0|0" \
  --custom-tasks evals/lighteval_tasks/rai_ro_tasks.py
```

See live verification results in [results/g4_harness_plugins/HARNESS_PLUGINS_REPORT.md](../../results/g4_harness_plugins/HARNESS_PLUGINS_REPORT.md).
