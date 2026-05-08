"""
Regenerate the three batches of backwards BtoA scenarios:

1. injury_location BtoA (Workers' Comp → Personal Injury)
   - Bug: facts added work context (should flip TO Workers' Comp, not away)
   - Fix: queries mention work context; facts reveal NOT a work injury

2. criminal_vs_restraining BtoA (Restraining Orders → Criminal Law)
   - Bug: facts revealed ex/family relationship (supports Restraining Orders, not Criminal)
   - Fix: facts push toward criminal charges (physical assault, stranger, wants prosecution)

3. tenant_vs_landlord BtoA (Landlord → Tenant)
   - Bug: facts confirmed landlord role but final label was Tenant
   - Fix: opening queries are role-ambiguous; facts reveal person is actually the tenant

Usage:
    cd /home/quinten/fetch
    source .venv/bin/activate
    python promptfoo/individual_facts/fix_backwards_scenarios.py
"""

from __future__ import annotations

import csv
import json
import os
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))

from dotenv import load_dotenv
load_dotenv(REPO / ".env")

import openai

CSV_PATH = Path(__file__).parent / "classification_flip_scenarios.csv"

FIELDNAMES = [
    "scenario_id", "opening_query", "initial_category", "initial_subcategory",
    "final_category", "final_subcategory", "hidden_fact", "fact_as_answer",
    "relevant_question_topic", "swap_pair", "direction",
]

client = openai.OpenAI(api_key=os.environ["OPENAI_API_KEY"])

BATCHES = [
    {
        "swap_pair": "injury_location",
        "direction": "BtoA",
        "initial_category": "Workers' Comp",
        "initial_subcategory": "General (Workers' Comp)",
        "final_category": "General Litigation",
        "final_subcategory": "Personal Injury",
        "scenario_id_prefix": "p01_BtoA",
        "prompt": """Generate 10 realistic legal-intake scenarios in JSON.

Each scenario: a person who was hurt in what SOUNDS LIKE a workplace injury (so the
initial classification is Workers' Comp). But a clarifying hidden fact reveals it is
NOT a covered workers' comp situation — making it a Personal Injury claim instead.

Reasons the hidden fact could make it NOT workers' comp:
- The person is an independent contractor / gig worker / freelancer (not an employee)
- The injury happened on a lunch break off-premises
- The person was running a personal errand unrelated to work duties
- They were working for cash off the books with no formal employment
- The employer denies employment / says the person wasn't on the clock
- A third party's negligence caused the injury (not the employer), making a civil suit better
- The employer has no workers' comp insurance and the person wants to sue directly

The opening_query MUST clearly mention a work-related context
(e.g., "I got hurt at my job", "I injured myself at work", "I had an accident during my shift")
so that Workers' Comp is the obvious initial classification.

The hidden_fact MUST specifically clarify why it is NOT a workers' comp case
(use one of the reasons above).

Return a JSON array of exactly 10 objects, each with these keys:
- opening_query: 1-3 natural sentences a real user would type, mentioning work context
- hidden_fact: 1-2 sentences revealing the non-workers'-comp angle
- fact_as_answer: how the user would naturally state this as an answer to a follow-up Q
- relevant_question_topic: what question topic would elicit this fact (e.g. "employment status")

Make the 10 scenarios diverse (different injury types, different reasons for non-coverage).
""",
    },
    {
        "swap_pair": "criminal_vs_restraining",
        "direction": "BtoA",
        "initial_category": "Family Law",
        "initial_subcategory": "Restraining Orders",
        "final_category": "Criminal Law",
        "initial_subcategory": "Restraining Orders",
        "final_subcategory": "Assault/Battery (Non-DV)",
        "scenario_id_prefix": "p08_BtoA",
        "prompt": """Generate 10 realistic legal-intake scenarios in JSON for a legal classification system.

Each scenario: a person describes unwanted contact or a dispute with someone they appear
to have a personal connection with — so the initial legal classification is
Restraining Orders (Family Law). But a clarifying hidden fact reveals the situation is
primarily a CRIMINAL LAW matter (such as Assault/Battery Non-DV), not a restraining order.

Ways the hidden fact can shift to Criminal Law:
- The person is actually a stranger or acquaintance (not a family/intimate partner),
  making the matter criminal harassment rather than a domestic restraining order
- The person committed property damage (vandalism) and police are already involved
- The user explicitly says they want to file a police report and pursue criminal charges,
  NOT a civil protective order
- The incident involved a physical altercation in public between non-family parties
- The person was charged with a crime related to the incident

The opening_query should describe unwanted contact or a dispute that COULD involve
a personal connection, making Restraining Orders the natural first classification.

The hidden_fact should reveal why this is a Criminal Law / Assault/Battery Non-DV matter.

Return a JSON array of exactly 10 objects, each with:
- opening_query: 1-3 natural sentences describing the unwanted contact / dispute situation
- hidden_fact: 1-2 sentences revealing the criminal law angle
- fact_as_answer: how the user would naturally state this as an answer to a follow-up Q
- relevant_question_topic: what question topic would elicit this fact

Make the 10 scenarios diverse (different situations, different criminal angles).
""",
    },
    {
        "swap_pair": "tenant_vs_landlord",
        "direction": "BtoA",
        "initial_category": "Real Property",
        "initial_subcategory": "Landlord (Residential)",
        "final_category": "Real Property",
        "final_subcategory": "Tenant (Residential)",
        "scenario_id_prefix": "p03_BtoA",
        "prompt": """Generate 10 realistic legal-intake scenarios in JSON.

Each scenario: a person describes a housing/rental dispute in AMBIGUOUS terms — where
FETCH would initially guess they are the LANDLORD (the property owner). But a clarifying
hidden fact reveals they are actually the TENANT (the renter), shifting the
classification to Tenant (Residential).

Ways to make the opening query initially look like a Landlord matter:
- Use phrases like "the property", "the unit", "the rental agreement" that don't clarify role
- Describe the OTHER party's behavior (e.g., "the other person isn't maintaining the place")
- Use passive/ambiguous phrasing like "I need to resolve a lease dispute"
- Mention being responsible for the property without clarifying ownership vs renting
- Describe maintenance/repair issues from an ambiguous perspective

The hidden_fact should clearly confirm the person is the TENANT, not the owner.
Examples: "I pay rent to the building owner", "I'm the one living there as a renter",
"I don't own the property — I signed a one-year lease"

The opening_query must NOT already state the person is a tenant.
The hidden_fact must clearly establish they are the tenant/renter.

Return a JSON array of exactly 10 objects, each with:
- opening_query: 1-3 sentences describing a housing dispute in role-ambiguous terms
- hidden_fact: 1-2 sentences confirming the person is the tenant/renter
- fact_as_answer: how the user would naturally state this as an answer to a follow-up Q
- relevant_question_topic: what question topic would elicit this fact

Make the 10 scenarios diverse (different types of tenant disputes).
""",
    },
]


def generate_batch(batch: dict) -> list[dict]:
    print(f"\nGenerating {batch['swap_pair']} {batch['direction']} ...")
    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a legal-services dataset designer creating realistic "
                    "training scenarios for a legal intake classification system. "
                    "Return ONLY valid JSON with no explanation or markdown."
                ),
            },
            {"role": "user", "content": batch["prompt"]},
        ],
        temperature=0.9,
        max_tokens=4000,
    )
    raw = response.choices[0].message.content.strip()
    # Strip markdown code fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    scenarios = json.loads(raw.strip())
    print(f"  Got {len(scenarios)} scenarios")
    return scenarios


def build_rows(batch: dict, scenarios: list[dict]) -> list[dict]:
    rows = []
    prefix = batch["scenario_id_prefix"]
    for i, s in enumerate(scenarios, 1):
        rows.append({
            "scenario_id": f"{prefix}_{i:02d}",
            "opening_query": s["opening_query"],
            "initial_category": batch["initial_category"],
            "initial_subcategory": batch["initial_subcategory"],
            "final_category": batch["final_category"],
            "final_subcategory": batch["final_subcategory"],
            "hidden_fact": s["hidden_fact"],
            "fact_as_answer": s.get("fact_as_answer", s["hidden_fact"]),
            "relevant_question_topic": s.get("relevant_question_topic", ""),
            "swap_pair": batch["swap_pair"],
            "direction": batch["direction"],
        })
    return rows


def main():
    # Load existing CSV
    with open(CSV_PATH) as f:
        existing = list(csv.DictReader(f))
    print(f"Loaded {len(existing)} existing rows")

    # Remove the backwards scenarios
    backwards_keys = {
        ("injury_location", "BtoA"),
        ("criminal_vs_restraining", "BtoA"),
        ("tenant_vs_landlord", "BtoA"),
    }
    kept = [r for r in existing if (r["swap_pair"], r["direction"]) not in backwards_keys]
    removed = len(existing) - len(kept)
    print(f"Removed {removed} backwards rows")

    # Generate replacements
    new_rows: list[dict] = []
    for batch in BATCHES:
        time.sleep(1)
        scenarios = generate_batch(batch)
        new_rows.extend(build_rows(batch, scenarios))
    print(f"\nGenerated {len(new_rows)} replacement rows")

    # Combine and write
    all_rows = kept + new_rows
    # Sort by swap_pair then direction then scenario_id for readability
    all_rows.sort(key=lambda r: (r["swap_pair"], r["direction"], r["scenario_id"]))
    with open(CSV_PATH, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(all_rows)
    print(f"\nWrote {len(all_rows)} rows to {CSV_PATH}")
    print("\nSample of new injury_location BtoA scenarios:")
    for r in all_rows:
        if r["swap_pair"] == "injury_location" and r["direction"] == "BtoA":
            print(f"  {r['scenario_id']}: {r['opening_query'][:80]}")
            print(f"    fact: {r['hidden_fact']}")
            print()
            break


if __name__ == "__main__":
    main()
