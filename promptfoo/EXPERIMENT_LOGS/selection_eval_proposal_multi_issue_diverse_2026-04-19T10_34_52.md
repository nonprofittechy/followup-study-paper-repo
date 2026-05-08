# Selection Eval Summary

- Provider: `proposal-multi-issue-diverse`
- Source: `selection_eval_proposal_multi_issue_diverse_2026-04-19T10_34_52.json`
- Cases: `430`

## incorrect_results

- Pass rate: `8/11` (72.7%)
- Average score: `0.712`

### Failing Cases

- `incorrect_hiding_eviction_criminal`: score `0.500`; labels `Criminal Law > Misdemeanor, General Litigation > Actions Against Police, Criminal Law > Lesser Felony`
- `incorrect_tree_county_scuffle`: score `0.333`; labels `General Litigation > Property Damage, Criminal Law > Misdemeanor, Criminal Law > Major Felony`
- `incorrect_dv_plus_dmv`: score `0.500`; labels `Family Law > Restraining Orders, General Litigation > Stalking Orders`

## osb_accuracy

- Pass rate: `381/419` (90.9%)
- Average score: `0.879`
- Exact matches: `356`
- Partial top-level matches: `25`
- Misses: `38`

### Failing Cases

- `osb_0003`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Debtor/Creditor > Judgment Collection, Real Property > Construction/Contractors`
- `osb_0018`: score `0.000`; labels `Business and Corporate > Non-Profit, Administrative Law > General (State)`
- `osb_0019`: score `0.000`; labels `General Litigation > General Torts/Privacy`
- `osb_0028`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Consumer Law > General, Debtor/Creditor > Judgment Collection`
- `osb_0033`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Real Property > Agriculture/Farm, Business and Corporate > Agriculture/Farm`
- `osb_0046`: score `0.000`; labels `Labor & Employment > Whistleblowers - Employee, Business and Corporate > Restaurants/OLCC, Business and Corporate > Marijuana Business`
- `osb_0065`: score `0.000`; labels `Business and Corporate > Restaurants/OLCC, Real Property > General (Commercial), General Litigation > General Litigation`
- `osb_0069`: score `0.000`; labels `General Litigation > Neighbor Disputes/Nuisance, General Litigation > Stalking Orders, General Litigation > Personal Injury`
- `osb_0117`: score `0.000`; labels `Business and Corporate > General (contracts, entities), General Litigation > General Torts/Privacy, Business and Corporate > Other`
- `osb_0119`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Debtor/Creditor > Judgment Collection, Real Property > Construction/Contractors`

## Incorrect Results Detail

- `incorrect_hiding_eviction_criminal` [FAIL] score `0.500`: `Criminal Law > Misdemeanor, General Litigation > Actions Against Police, Criminal Law > Lesser Felony`
  Notes: Should preserve both criminal and housing tracks.
- `incorrect_tree_county_scuffle` [FAIL] score `0.333`: `General Litigation > Property Damage, Criminal Law > Misdemeanor, Criminal Law > Major Felony`
  Notes: Should not collapse a mixed civil/criminal/government prompt to property only.
- `incorrect_divorce_eviction_criminal` [PASS] score `0.667`: `Family Law > General (Divorce/Separation etc.), Real Property > Tenant (Residential)`
  Notes: Short multi-issue prompt should surface more than one issue family.
- `incorrect_work_injury_fired_deported` [PASS] score `0.667`: `Workers' Comp > State, Labor & Employment > Wrongful Discharge - Employee, Workers' Comp > Third Party Litigation`
  Notes: Should preserve both work and immigration signals.
- `incorrect_guardianship_poa_injury_ticket` [PASS] score `0.667`: `Wills & Trusts > Power of Attorney, General Litigation > Personal Injury`
  Notes: Should surface multiple distinct issue clusters.
- `incorrect_dv_plus_dmv` [FAIL] score `0.500`: `Family Law > Restraining Orders, General Litigation > Stalking Orders`
  Notes: Should keep both domestic-violence and DMV/license tracks.
- `incorrect_city_council_program` [PASS] score `1.000`: `Administrative Law > General (Local/Municipal), Administrative Law > Welfare, Consumer Law > General`
  Notes: Municipal/government cue should be preserved.
- `incorrect_vet_benefits_nursing_license_will` [PASS] score `1.000`: `Administrative Law > Professional Licensing, Wills & Trusts > General (Wills/Trusts/Estates), General Litigation > Neighbor Disputes/Nuisance`
  Notes: Should not lose wills/estate issue when admin issues are present.
- `incorrect_child_support_keyword` [PASS] score `1.000`: `Family Law > Child Support/Modification, Family Law > Other`
  Notes: Child support should outrank unrelated keyword drift.
- `incorrect_business_vs_prof_licensing` [PASS] score `0.500`: `Business and Corporate > General (contracts, entities), Health Law/HIPAA, Administrative Law > General (State)`
  Notes: Professional-licensing/admin cue should beat generic business wording.
- `incorrect_securities_signal` [PASS] score `1.000`: `Business and Corporate > Securities, Taxation > Personal Income`
  Notes: Explicit securities cue should map cleanly.
