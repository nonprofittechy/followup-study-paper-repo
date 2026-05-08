# Selection Eval Summary

- Provider: `baseline-context-aware`
- Source: `selection_eval_baseline_context_aware_2026-04-19T10_11_03.json`
- Cases: `430`

## incorrect_results

- Pass rate: `7/11` (63.6%)
- Average score: `0.667`

### Failing Cases

- `incorrect_hiding_eviction_criminal`: score `0.500`; labels `Criminal Law > Misdemeanor, General Litigation > Actions Against Police`
- `incorrect_tree_county_scuffle`: score `0.333`; labels `General Litigation > Property Damage, Criminal Law > Misdemeanor`
- `incorrect_dv_plus_dmv`: score `0.500`; labels `Family Law > Restraining Orders, General Litigation > Stalking Orders`
- `incorrect_business_vs_prof_licensing`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Health Law/HIPAA`

## osb_accuracy

- Pass rate: `371/419` (88.5%)
- Average score: `0.854`
- Exact matches: `345`
- Partial top-level matches: `26`
- Misses: `48`

### Failing Cases

- `osb_0003`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Debtor/Creditor > Judgment Collection`
- `osb_0018`: score `0.000`; labels `Business and Corporate > Non-Profit, Administrative Law > General (State)`
- `osb_0028`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Consumer Law > General`
- `osb_0033`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Business and Corporate > Agriculture/Farm`
- `osb_0046`: score `0.000`; labels `Labor & Employment > Whistleblowers - Employee, Business and Corporate > Restaurants/OLCC`
- `osb_0057`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Business and Corporate > Litigation`
- `osb_0065`: score `0.000`; labels `Business and Corporate > Restaurants/OLCC, Real Property > General (Commercial)`
- `osb_0069`: score `0.000`; labels `General Litigation > Neighbor Disputes/Nuisance, General Litigation > Stalking Orders`
- `osb_0117`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Business and Corporate > Other`
- `osb_0118`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Business and Corporate > Other`

## Incorrect Results Detail

- `incorrect_hiding_eviction_criminal` [FAIL] score `0.500`: `Criminal Law > Misdemeanor, General Litigation > Actions Against Police`
  Notes: Should preserve both criminal and housing tracks.
- `incorrect_tree_county_scuffle` [FAIL] score `0.333`: `General Litigation > Property Damage, Criminal Law > Misdemeanor`
  Notes: Should not collapse a mixed civil/criminal/government prompt to property only.
- `incorrect_divorce_eviction_criminal` [PASS] score `0.667`: `Family Law > General (Divorce/Separation etc.), Real Property > Tenant (Residential)`
  Notes: Short multi-issue prompt should surface more than one issue family.
- `incorrect_work_injury_fired_deported` [PASS] score `0.667`: `Workers' Comp > State, Labor & Employment > Wrongful Discharge - Employee`
  Notes: Should preserve both work and immigration signals.
- `incorrect_guardianship_poa_injury_ticket` [PASS] score `0.667`: `Wills & Trusts > Power of Attorney, General Litigation > Personal Injury`
  Notes: Should surface multiple distinct issue clusters.
- `incorrect_dv_plus_dmv` [FAIL] score `0.500`: `Family Law > Restraining Orders, General Litigation > Stalking Orders`
  Notes: Should keep both domestic-violence and DMV/license tracks.
- `incorrect_city_council_program` [PASS] score `1.000`: `Administrative Law > General (Local/Municipal), Administrative Law > Welfare`
  Notes: Municipal/government cue should be preserved.
- `incorrect_vet_benefits_nursing_license_will` [PASS] score `1.000`: `Administrative Law > Professional Licensing, Wills & Trusts > General (Wills/Trusts/Estates)`
  Notes: Should not lose wills/estate issue when admin issues are present.
- `incorrect_child_support_keyword` [PASS] score `1.000`: `Family Law > Child Support/Modification, Family Law > Other`
  Notes: Child support should outrank unrelated keyword drift.
- `incorrect_business_vs_prof_licensing` [FAIL] score `0.000`: `Business and Corporate > General (contracts, entities), Health Law/HIPAA`
  Notes: Professional-licensing/admin cue should beat generic business wording.
- `incorrect_securities_signal` [PASS] score `1.000`: `Business and Corporate > Securities, Taxation > Personal Income`
  Notes: Explicit securities cue should map cleanly.
