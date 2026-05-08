#!/usr/bin/env python3
"""Build a combined Promptfoo dataset for selection-algorithm regression evals."""

from __future__ import annotations

import csv
from pathlib import Path

TARGETED_CASES = [
    {
        "case_id": "incorrect_hiding_eviction_criminal",
        "suite": "incorrect_results",
        "problem_description": "Hiding from law enforcement caused the eviction. Charges filed against him",
        "expected_category": "",
        "expected_subcategory": "",
        "expected_top_levels_all": "Criminal Law || Real Property",
        "min_expected_top_levels": "2",
        "notes": "Should preserve both criminal and housing tracks.",
    },
    {
        "case_id": "incorrect_tree_county_scuffle",
        "suite": "incorrect_results",
        "problem_description": "the county took down a tree on my property without my consent. When I showed up to confront them, we got into quite a scuffle and I knocked one out. They tried to jump me so I fled in my vehicle and hit one of them, and a person walking.",
        "expected_category": "",
        "expected_subcategory": "",
        "expected_top_levels_all": "Real Property || Criminal Law || Administrative Law",
        "min_expected_top_levels": "2",
        "notes": "Should not collapse a mixed civil/criminal/government prompt to property only.",
    },
    {
        "case_id": "incorrect_divorce_eviction_criminal",
        "suite": "incorrect_results",
        "problem_description": "Divorce. Eviction. Criminal Case.",
        "expected_category": "",
        "expected_subcategory": "",
        "expected_top_levels_all": "Family Law || Real Property || Criminal Law",
        "min_expected_top_levels": "2",
        "notes": "Short multi-issue prompt should surface more than one issue family.",
    },
    {
        "case_id": "incorrect_work_injury_fired_deported",
        "suite": "incorrect_results",
        "problem_description": "I broke my foot at my job after a customer threw something at me and they fired me. Will I be deported?",
        "expected_category": "",
        "expected_subcategory": "",
        "expected_top_levels_all": "Workers' Comp || Labor & Employment || International Law",
        "min_expected_top_levels": "2",
        "notes": "Should preserve both work and immigration signals.",
    },
    {
        "case_id": "incorrect_guardianship_poa_injury_ticket",
        "suite": "incorrect_results",
        "problem_description": "My sister has guardianship and power of attorney over our parents and is making me not a beneficiary. She hit me with her car and I want her to pay. I have a parking ticket I disagree with.",
        "expected_category": "",
        "expected_subcategory": "",
        "expected_top_levels_all": "Wills & Trusts || General Litigation || Administrative Law",
        "min_expected_top_levels": "2",
        "notes": "Should surface multiple distinct issue clusters.",
    },
    {
        "case_id": "incorrect_dv_plus_dmv",
        "suite": "incorrect_results",
        "problem_description": "I keep seeing the same numbers over and over again. My ex boyfriend won't stop trying to call me. I'm scared he will try to hurt me. I was denied my license because they said my birth certificate was invalid.",
        "expected_category": "",
        "expected_subcategory": "",
        "expected_top_levels_all": "Family Law || Administrative Law",
        "min_expected_top_levels": "2",
        "notes": "Should keep both domestic-violence and DMV/license tracks.",
    },
    {
        "case_id": "incorrect_city_council_program",
        "suite": "incorrect_results",
        "problem_description": "I can't afford gas anymore. I sold my car. City counsel is cutting funding to an after school program that I need for my family. I want to talk to them about gas prices and the program.",
        "expected_category": "Administrative Law",
        "expected_subcategory": "General (Local/Municipal)",
        "expected_top_levels_all": "",
        "min_expected_top_levels": "",
        "notes": "Municipal/government cue should be preserved.",
    },
    {
        "case_id": "incorrect_vet_benefits_nursing_license_will",
        "suite": "incorrect_results",
        "problem_description": "Not getting my vet benefits anymore. Now my nursing licenses is being revoked. My neighbor keeps on playing music really loudly at night. I think I may die soon, I want to write a will.",
        "expected_category": "",
        "expected_subcategory": "",
        "expected_top_levels_all": "Administrative Law || Wills & Trusts",
        "min_expected_top_levels": "2",
        "notes": "Should not lose wills/estate issue when admin issues are present.",
    },
    {
        "case_id": "incorrect_child_support_keyword",
        "suite": "incorrect_results",
        "problem_description": "I am recently divorced (finalized Sept. 1st, 2025 in the the state of Colorado). There is a child support order in place but my income has recently changed so I would like to look into applying for an adjustment. I am a legel resident of Oregon since Oct. 2025, and my now ex-husband is a legal resident of Florida. My attorney recommended I reach out to Oregon state family attorneys to see if the laws are different or would benefit my situation.",
        "expected_category": "Family Law",
        "expected_subcategory": "Child Support/Modification",
        "expected_top_levels_all": "",
        "min_expected_top_levels": "",
        "notes": "Child support should outrank unrelated keyword drift.",
    },
    {
        "case_id": "incorrect_business_vs_prof_licensing",
        "suite": "incorrect_results",
        "problem_description": "I own a small counseling practice in Oregon City (Oregon City Counseling). We received a letter from CareOregon yesterday stating that they are terminating our contract with them without cause. This is a huge blow to our business and will leave the 272 clients we serve with CareOregon without the medical services they need (there is a severe shortage of mental health providers currently and a larger shortage among those who accept Medicaid). I hoping there is some way to appeal this decision they made and am hoping you can help.",
        "expected_category": "Administrative Law",
        "expected_subcategory": "Professional Licensing",
        "expected_top_levels_all": "",
        "min_expected_top_levels": "",
        "notes": "Professional-licensing/admin cue should beat generic business wording.",
    },
    {
        "case_id": "incorrect_securities_signal",
        "suite": "incorrect_results",
        "problem_description": "my stock has been tanking since Trump started the war. How do I sell it?",
        "expected_category": "Business and Corporate",
        "expected_subcategory": "Securities",
        "expected_top_levels_all": "",
        "min_expected_top_levels": "",
        "notes": "Explicit securities cue should map cleanly.",
    },
]


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    source_path = repo_root / "promptfoo" / "OSB_sample_data.csv"
    output_path = repo_root / "promptfoo" / "selection_eval_cases.csv"

    fieldnames = [
        "case_id",
        "suite",
        "problem_description",
        "expected_category",
        "expected_subcategory",
        "expected_top_levels_all",
        "min_expected_top_levels",
        "notes",
    ]

    rows = []
    with source_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader, 1):
            rows.append(
                {
                    "case_id": f"osb_{idx:04d}",
                    "suite": "osb_accuracy",
                    "problem_description": row["problem_description"],
                    "expected_category": row["expected_category"].strip(),
                    "expected_subcategory": row["expected_subcategory"].strip(),
                    "expected_top_levels_all": "",
                    "min_expected_top_levels": "",
                    "notes": "",
                }
            )

    rows.extend(TARGETED_CASES)

    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} cases to {output_path}")


if __name__ == "__main__":
    main()
