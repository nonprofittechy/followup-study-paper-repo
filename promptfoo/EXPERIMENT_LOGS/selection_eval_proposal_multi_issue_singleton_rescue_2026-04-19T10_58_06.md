# Selection Eval Summary

- Provider: `proposal-multi-issue-singleton-rescue`
- Source: `selection_eval_proposal_multi_issue_singleton_rescue_2026-04-19T10_58_06.json`
- Cases: `430`

## incorrect_results

- Pass rate: `10/11` (90.9%)
- Average score: `0.864`

### Failing Cases

- `incorrect_tree_county_scuffle`: score `0.333`; labels `General Litigation > Property Damage, Criminal Law > Misdemeanor, Criminal Law > Major Felony`

## osb_accuracy

- Pass rate: `388/419` (92.6%)
- Average score: `0.893`
- Exact matches: `360`
- Partial top-level matches: `28`
- Misses: `31`

### Failing Cases

- `osb_0003`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Debtor/Creditor > Judgment Collection, Real Property > Construction/Contractors`
- `osb_0028`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Consumer Law > General, Debtor/Creditor > Judgment Collection`
- `osb_0033`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Real Property > Agriculture/Farm, Business and Corporate > Agriculture/Farm`
- `osb_0046`: score `0.000`; labels `Labor & Employment > Whistleblowers - Employee, Administrative Law > Other, Business and Corporate > Marijuana Business`
- `osb_0065`: score `0.000`; labels `Business and Corporate > Restaurants/OLCC, Real Property > General (Commercial), General Litigation > General Litigation`
- `osb_0069`: score `0.000`; labels `General Litigation > Neighbor Disputes/Nuisance, General Litigation > Stalking Orders, General Litigation > Personal Injury`
- `osb_0117`: score `0.000`; labels `Business and Corporate > General (contracts, entities), General Litigation > General Torts/Privacy, Business and Corporate > Other`
- `osb_0119`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Debtor/Creditor > Judgment Collection, Real Property > Construction/Contractors`
- `osb_0121`: score `0.000`; labels `Business and Corporate > General (contracts, entities), Business and Corporate > Other`
- `osb_0124`: score `0.000`; labels `Business and Corporate > Non-Profit, Business and Corporate > Environmental, Business and Corporate > Litigation`

## Incorrect Results Detail

- `incorrect_hiding_eviction_criminal` [PASS] score `1.000`: `Criminal Law > Misdemeanor, General Litigation > Actions Against Police, Real Property > Tenant (Residential)`
  Notes: Should preserve both criminal and housing tracks.
- `incorrect_tree_county_scuffle` [FAIL] score `0.333`: `General Litigation > Property Damage, Criminal Law > Misdemeanor, Criminal Law > Major Felony`
  Notes: Should not collapse a mixed civil/criminal/government prompt to property only.
- `incorrect_divorce_eviction_criminal` [PASS] score `0.667`: `Family Law > General (Divorce/Separation etc.), Real Property > Tenant (Residential)`
  Notes: Short multi-issue prompt should surface more than one issue family.
- `incorrect_work_injury_fired_deported` [PASS] score `1.000`: `Workers' Comp > State, Labor & Employment > Wrongful Discharge - Employee, International Law > General Immigration/Visas`
  Notes: Should preserve both work and immigration signals.
- `incorrect_guardianship_poa_injury_ticket` [PASS] score `1.000`: `Wills & Trusts > Power of Attorney, General Litigation > Personal Injury, Administrative Law > DMV (Non-Criminal)`
  Notes: Should surface multiple distinct issue clusters.
- `incorrect_dv_plus_dmv` [PASS] score `1.000`: `Family Law > Restraining Orders, General Litigation > Stalking Orders, Administrative Law > DMV (Non-Criminal)`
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
