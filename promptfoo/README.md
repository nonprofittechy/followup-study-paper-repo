# Follow-up Question Evaluation (Promptfoo)

This folder contains the Promptfoo eval config and helpers for follow-up question quality.
Human review/rating should be done in the Promptfoo web UI (promptfoo.dev), not via local HTML exports.

## Quick Start

```bash
cd /home/quinten/fetch
npx promptfoo eval -c promptfoo/followup_questions_eval.yaml
```

> Note: Promptfoo's Python worker must have optional packages available for readability assertions.
> If needed:
>
> ```bash
> .venv/bin/python -m pip install scireadability nltk
> ```
>
> To skip the preflight check, set `RUN_EVAL_FORCE=1` when using `./promptfoo/run_eval.sh`.

## Files

- `followup_questions_eval.yaml` — main eval config (heuristics + LLM rubrics + readability)
- `followup_questions_only.csv` — problem descriptions used as test cases
- `promptfoo_classifier_provider.py` — provider wrapper used by Promptfoo
- `assertions/` — custom heuristic and readability assertions
- `config/legal_easy_words.txt` — custom easy-word list for readability

## Human Review

Use the Promptfoo web UI for review and rating. This repo no longer generates or maintains local HTML review forms.
