"""
Generate a synthetic dataset of ~200 classification-flip scenarios for the
follow-up-question experiment.

Each scenario has:
  - opening_query: ambiguous user question (could plausibly be cat A or cat B)
  - initial_category / initial_subcategory: expected classification without hidden fact
  - final_category / final_subcategory: classification after hidden fact is revealed
  - hidden_fact: the key fact that shifts the classification
  - fact_as_answer: natural user-phrased answer to a relevant follow-up question
  - relevant_question_topic: short description of what question topic would elicit the fact

We generate ~20 scenarios per swap-pair, in both directions (A→B and B→A),
for 10 category pairs = ~200 total.

Usage:
    cd /home/quinten/fetch
    source .venv/bin/activate
    python promptfoo/individual_facts/generate_flip_dataset.py
"""

from __future__ import annotations

import csv
import json
import os
import sys
import time
from pathlib import Path

# Add repo root to path
REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))

from dotenv import load_dotenv
load_dotenv(REPO / ".env")

import openai

OUTPUT = Path(__file__).parent / "classification_flip_scenarios.csv"

FIELDNAMES = [
    "scenario_id",
    "opening_query",
    "initial_category",
    "initial_subcategory",
    "final_category",
    "final_subcategory",
    "hidden_fact",
    "fact_as_answer",
    "relevant_question_topic",
    "swap_pair",
    "direction",
]

# 10 category swap-pairs: (A_category, A_subcategory, B_category, B_subcategory, description)
SWAP_PAIRS = [
    # pair 1: Personal Injury vs Workers Comp (was it at work?)
    (
        "General Litigation", "Personal Injury",
        "Workers' Comp", "General (Workers' Comp)",
        "injury_location",
        "A person was hurt. Without more info, looks like a personal injury claim. "
        "But if hurt at work during employment, it becomes a workers comp case.",
    ),
    # pair 2: Family Law (Divorce) vs Domestic Violence
    (
        "Family Law", "General (Divorce/Separation etc.)",
        "Family Law", "Domestic Violence",
        "domestic_violence",
        "A person wants to end their relationship/marriage. Without details, looks like "
        "a divorce/separation. But if the spouse is abusive/violent, it becomes a DV case.",
    ),
    # pair 3: Tenant vs Landlord
    (
        "Real Property", "Tenant (Residential)",
        "Real Property", "Landlord (Residential)",
        "tenant_vs_landlord",
        "A person has a housing/rental dispute. Without more info, could be tenant. "
        "But if they own the property and rent to others, they are a landlord.",
    ),
    # pair 4: Criminal DUI vs Administrative DMV
    (
        "Criminal Law", "DUI",
        "Administrative Law", "DMV (Non-Criminal)",
        "dui_vs_dmv",
        "A person lost driving privileges or had a license issue. Without more info, "
        "looks like a DUI criminal case. But if it's a civil DMV hearing about medical "
        "fitness or license reinstatement (no criminal charges), it's Administrative/DMV.",
    ),
    # pair 5: Employment (employee) vs Business (employer)
    (
        "Labor & Employment", "Wrongful Discharge - Employee",
        "Business and Corporate", "General (contracts, entities)",
        "employee_vs_employer",
        "A person has a work dispute. Without more info, looks like an employment/wrongful "
        "termination case from employee's side. But if the person is the business owner "
        "dealing with a contractor dispute, it's Business and Corporate.",
    ),
    # pair 6: Consumer debt vs Creditor/collections
    (
        "Consumer Law", "General Consumer",
        "Debtor/Creditor", "General (Creditor)",
        "debtor_vs_creditor",
        "A person has a debt or money dispute. Without details, could look like a consumer "
        "protection issue. But if they are owed money and trying to collect, it's creditor.",
    ),
    # pair 7: Child Custody vs Child Support
    (
        "Family Law", "Child Custody/Visitation",
        "Family Law", "Child Support/Modification",
        "custody_vs_support",
        "A separated parent has a dispute about their child. Without details, could be "
        "custody/visitation. But if the core issue is about financial support payments, "
        "it's child support/modification.",
    ),
    # pair 8: Criminal (assault/battery) vs Family Law (Restraining Orders)
    (
        "Criminal Law", "Assault/Battery (Non-DV)",
        "Family Law", "Restraining Orders",
        "criminal_vs_restraining",
        "A person is being threatened or harassed. Without details, looks like a criminal "
        "assault/harassment matter. But if it involves an intimate partner/family member "
        "and they want civil protection, it's a family law restraining order.",
    ),
    # pair 9: Bankruptcy vs Debtor/Creditor collections
    (
        "Bankruptcy", "General (Bankruptcy)",
        "Debtor/Creditor", "Judgment Collection",
        "bankruptcy_vs_collections",
        "A person is in serious financial trouble with debts. Without details, looks like "
        "bankruptcy. But if they are on the creditor side trying to collect a judgment, "
        "it's debtor/creditor judgment collection.",
    ),
    # pair 10: General Litigation (Personal Injury) vs Administrative Law (Workers Comp appeal)
    (
        "Labor & Employment", "Discrimination - Employee",
        "Administrative Law", "General (State)",
        "employment_admin",
        "A person was treated unfairly at work. Without more info, could be employment "
        "discrimination (EEOC claim). But if they filed a state agency complaint and are "
        "dealing with an administrative hearing/appeal, it becomes administrative law.",
    ),
]

SYSTEM_PROMPT = """You generate realistic, diverse legal intake scenarios for a legal aid call center.
Return ONLY a valid JSON array (no markdown fences, no commentary) with exactly the number of objects requested.
Each object has these keys:
  "opening_query": string - a realistic, somewhat vague client statement (1-3 sentences max) that plausibly belongs to category A.
  "hidden_fact": string - one key fact (1 sentence) that, when revealed, shifts classification from A to B.
  "fact_as_answer": string - how the client would naturally say this fact in response to a question (1-2 short sentences, conversational).
  "relevant_question_topic": string - the short phrase describing what a follow-up question should ask to elicit this fact (e.g., "where the injury occurred", "whether the person is the renter or the owner").

Requirements:
- The opening_query must NOT contain the hidden_fact.
- The opening_query should sound like something a real person would say, not a legal professional.
- The hidden_fact must clearly and definitively shift the classification to category B.
- Keep language simple, plain, and realistic for legal aid clients.
- Vary the scenarios: different contexts, life situations, demographics.
"""


def build_user_prompt(
    cat_a: str, sub_a: str, cat_b: str, sub_b: str, description: str, n: int
) -> str:
    return (
        f"Generate {n} scenarios where:\n"
        f"- The opening query INITIALLY seems like: {cat_a} > {sub_a}\n"
        f"- After the hidden fact is revealed, the classification SHIFTS to: {cat_b} > {sub_b}\n"
        f"- Context: {description}\n\n"
        f"Return exactly {n} JSON objects in an array."
    )


def call_gpt(messages: list[dict], max_retries: int = 3) -> str:
    client = openai.OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY", ""),
        base_url=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
    )
    for attempt in range(max_retries):
        try:
            resp = client.chat.completions.create(
                model="gpt-4.1",
                messages=messages,
                temperature=0.9,
                max_tokens=4000,
            )
            return resp.choices[0].message.content or ""
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"  Retry {attempt+1} after error: {e}")
                time.sleep(3 * (attempt + 1))
            else:
                raise


def generate_scenarios_for_pair(
    pair_idx: int,
    cat_a: str, sub_a: str,
    cat_b: str, sub_b: str,
    pair_name: str,
    description: str,
    n_each: int = 10,
) -> list[dict]:
    """Generate n_each scenarios in each direction (A→B and B→A)."""
    scenarios = []

    for direction, (from_cat, from_sub, to_cat, to_sub, desc_swap) in enumerate([
        (cat_a, sub_a, cat_b, sub_b, description),
        (cat_b, sub_b, cat_a, sub_a, description),
    ]):
        dir_label = "AtoB" if direction == 0 else "BtoA"
        print(f"  Generating {n_each} scenarios: {from_cat} > {from_sub} → {to_cat} > {to_sub} ({dir_label})...")

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(
                from_cat, from_sub, to_cat, to_sub, desc_swap, n_each
            )},
        ]

        raw = call_gpt(messages)
        # Clean potential markdown fences
        raw = raw.strip()
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.lower().startswith("json"):
                raw = raw[4:]
        raw = raw.strip().rstrip("`").strip()

        try:
            items = json.loads(raw)
            if not isinstance(items, list):
                items = [items]
        except json.JSONDecodeError as e:
            print(f"  WARNING: JSON parse error: {e}. Skipping this batch.")
            items = []

        for i, item in enumerate(items):
            scenario_id = f"p{pair_idx+1:02d}_{dir_label}_{i+1:02d}"
            scenarios.append({
                "scenario_id": scenario_id,
                "opening_query": item.get("opening_query", "").strip(),
                "initial_category": from_cat,
                "initial_subcategory": from_sub,
                "final_category": to_cat,
                "final_subcategory": to_sub,
                "hidden_fact": item.get("hidden_fact", "").strip(),
                "fact_as_answer": item.get("fact_as_answer", "").strip(),
                "relevant_question_topic": item.get("relevant_question_topic", "").strip(),
                "swap_pair": pair_name,
                "direction": dir_label,
            })

        time.sleep(1)  # Rate limiting

    return scenarios


def main():
    print(f"Generating ~200 classification-flip scenarios...")
    print(f"Output: {OUTPUT}\n")

    all_scenarios: list[dict] = []

    n_each = 10  # 10 in each direction × 10 pairs × 2 directions = 200 scenarios

    for i, (cat_a, sub_a, cat_b, sub_b, pair_name, description) in enumerate(SWAP_PAIRS):
        print(f"Pair {i+1}/10: {cat_a} > {sub_a} ↔ {cat_b} > {sub_b}")
        try:
            scenarios = generate_scenarios_for_pair(
                i, cat_a, sub_a, cat_b, sub_b, pair_name, description, n_each
            )
            all_scenarios.extend(scenarios)
            print(f"  Got {len(scenarios)} scenarios (total so far: {len(all_scenarios)})\n")
        except Exception as e:
            print(f"  ERROR generating pair {i+1}: {e}")

    # Write CSV
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for row in all_scenarios:
            writer.writerow({k: row.get(k, "") for k in FIELDNAMES})

    print(f"\nDone! Written {len(all_scenarios)} scenarios to {OUTPUT}")

    # Print summary
    from collections import Counter
    pair_counts = Counter(s["swap_pair"] for s in all_scenarios)
    for pair, count in sorted(pair_counts.items()):
        print(f"  {pair}: {count} scenarios")


if __name__ == "__main__":
    main()
