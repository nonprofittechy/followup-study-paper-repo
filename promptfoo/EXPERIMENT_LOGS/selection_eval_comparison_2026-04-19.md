# Selection Eval Comparison 2026-04-19

## Runs

- Baseline: [selection_eval_baseline_context_aware_2026-04-19T10_11_03.json](/home/quinten/fetch/promptfoo/EXPERIMENT_LOGS/selection_eval_baseline_context_aware_2026-04-19T10_11_03.json)
- Baseline summary: [selection_eval_baseline_context_aware_2026-04-19T10_11_03.md](/home/quinten/fetch/promptfoo/EXPERIMENT_LOGS/selection_eval_baseline_context_aware_2026-04-19T10_11_03.md)
- Proposal 1: [selection_eval_proposal_adaptive_window_2026-04-19T10_31_27.json](/home/quinten/fetch/promptfoo/EXPERIMENT_LOGS/selection_eval_proposal_adaptive_window_2026-04-19T10_31_27.json)
- Proposal 1 summary: [selection_eval_proposal_adaptive_window_2026-04-19T10_31_27.md](/home/quinten/fetch/promptfoo/EXPERIMENT_LOGS/selection_eval_proposal_adaptive_window_2026-04-19T10_31_27.md)
- Proposal 2: [selection_eval_proposal_multi_issue_diverse_2026-04-19T10_34_52.json](/home/quinten/fetch/promptfoo/EXPERIMENT_LOGS/selection_eval_proposal_multi_issue_diverse_2026-04-19T10_34_52.json)
- Proposal 2 summary: [selection_eval_proposal_multi_issue_diverse_2026-04-19T10_34_52.md](/home/quinten/fetch/promptfoo/EXPERIMENT_LOGS/selection_eval_proposal_multi_issue_diverse_2026-04-19T10_34_52.md)
- Proposal 3: [selection_eval_proposal_multi_issue_singleton_rescue_2026-04-19T10_58_06.json](/home/quinten/fetch/promptfoo/EXPERIMENT_LOGS/selection_eval_proposal_multi_issue_singleton_rescue_2026-04-19T10_58_06.json)
- Proposal 3 summary: [selection_eval_proposal_multi_issue_singleton_rescue_2026-04-19T10_58_06.md](/home/quinten/fetch/promptfoo/EXPERIMENT_LOGS/selection_eval_proposal_multi_issue_singleton_rescue_2026-04-19T10_58_06.md)

## Metrics

| Variant | OSB pass | OSB avg score | OSB exact | Targeted pass | Targeted avg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline context-aware | 371/419 (88.5%) | 0.854 | 345 | 7/11 (63.6%) | 0.667 |
| Proposal 1 adaptive window | 368/419 (87.8%) | 0.847 | 342 | 8/11 (72.7%) | 0.712 |
| Proposal 2 multi-issue diverse | 381/419 (90.9%) | 0.879 | 356 | 8/11 (72.7%) | 0.712 |
| Proposal 3 singleton rescue | 388/419 (92.6%) | 0.893 | 360 | 10/11 (90.9%) | 0.864 |

## Short Analysis

### Baseline context-aware

- This establishes the new semantic-merge baseline with original-problem context included.
- It performed reasonably on overall classification and fixed several targeted spreadsheet cases, but still missed:
  - criminal + housing overlap,
  - criminal + property + government overlap,
  - DMV issue preservation,
  - the counseling-practice / professional-licensing case.
- Runtime was longest because it populated the provider cache and still encountered at least one transient Gemini 503.

### Proposal 1 adaptive window

- This helped the targeted suite by widening the surfaced label slate.
- It partially recovered the counseling-practice case by surfacing `Administrative Law > General (State)` as a third label.
- It also added useful third labels in several targeted multi-issue prompts.
- But it regressed overall OSB accuracy and exact-match count. The wider window seems to introduce extra non-primary labels often enough to hurt the main benchmark.

### Proposal 2 multi-issue diverse

- This matched Proposal 1 on the targeted suite while improving overall OSB accuracy above baseline.
- It gave the best overall result of the three runs:
  - best OSB pass rate,
  - best average score,
  - best exact-match count.
- It appears to preserve useful issue diversity when the prompt looks multi-issue, without broadly widening the label slate for ordinary single-issue prompts.

### Proposal 3 singleton rescue

- This builds on Proposal 2 and only intervenes when the prompt looks mixed and the selected slate still duplicates one top level.
- It rescues one additional distinct issue from the top-scoring tail instead of widening the whole label window.
- It improved both benchmark and targeted performance relative to Proposal 2:
  - OSB pass rate rose from `381/419` to `388/419`,
  - exact matches rose from `356` to `360`,
  - targeted pass rate rose from `8/11` to `10/11`.
- It fixed:
  - `incorrect_hiding_eviction_criminal`
  - `incorrect_dv_plus_dmv`
- The main remaining miss is `incorrect_tree_county_scuffle`, where the model stack still does not generate a strong government-admin label candidate to rescue.

## Recommendation

- Keep the context-aware semantic merge baseline.
- Keep Proposal 2 in the history as the simpler diversity-only selector.
- Prefer Proposal 3 (`multi_issue_singleton_rescue`) for the next iteration. It is the best result so far on both the spreadsheet slice and the main benchmark.
- Do not adopt Proposal 1 by itself without more guardrails, because the benchmark regression is not worth the targeted gains.

## Remaining Gaps

The remaining hard spreadsheet case is:

- `incorrect_tree_county_scuffle`

That one looks less like label-slate sizing and more like:

- criminal routing dominating over parallel civil/admin issues,
- government-actor cues not generating a strong enough administrative candidate,
- weak property cues arriving too low in the ranking unless explicitly rescued.
