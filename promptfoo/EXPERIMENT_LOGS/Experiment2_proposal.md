# Experiment 2 — Proposed Changes to Improve Question Quality

Based on close analysis of the experiment logs comparing baseline (169/416 = 40.62%) to Experiment 1 (184/416 = 44.23%), here are targeted proposals to further improve follow-up question quality.

---

## Executive Summary

| Metric | Baseline | Exp 1 | Delta |
|--------|----------|-------|-------|
| Overall pass rate | 40.62% | 44.23% | +3.61pp |
| Dale-only failures | 177 | 165 | -12 |
| Non-Dale failures | 55 | 67 | +12 |

**Key insight:** The Experiment 1 prompt changes helped readability modestly, but non-Dale failures (jargon: 102, relevance: 20) actually increased slightly. The remaining 165 Dale-only failures pass all model-graded rubrics, indicating tension between the algorithmic readability metric and semantic quality.

---

## Root Cause Analysis

### 1. Dale-Chall Failures (71% of all failures)
The Dale-Chall formula penalizes:
- **Multi-syllable words** — even common ones like "compensation", "discrimination", "restraining"
- **Compound options** — legal options often require multiple concepts ("Workers' compensation claim", "Separate lawsuit")
- **Proper nouns and technical names** — "Fred Meyer", "OLCC", "SSI" count as unfamiliar

**Evidence from logs:** Questions like "Are you the employee or employer?" score Dale-Chall 11.63+ despite being crystal clear to humans.

### 2. Jargon Failures (89.5% of non-Dale failures)
Common patterns:
- **Legal terms not echoed:** "lawful permanent resident" when user said "permanent resident"
- **Acronyms without gloss:** "SSA", "SSI", "EEOC", "FMLA" without explanation
- **Technical terms without context:** "guardianship", "eminent domain", "foreclosure", "bankruptcy"
- **Formal synonyms:** "convicted" instead of "found guilty", "jurisdiction" instead of "which court"

### 3. Relevance Failures (17.5% of non-Dale failures)
Common patterns:
- **Redundant questions:** Asking what the user already stated (e.g., "Is the original issue about unpaid rent from a tenant?" when user said exactly that)
- **Off-topic probing:** Asking about protective orders when user only mentioned custody
- **Internal jargon leaking:** "All classifier providers failed to return a response" shown to user

### 4. Sentence Length Failures (1.8% — rare but notable)
- Long compound questions with multiple clauses
- Questions over 40 words average

---

## Proposed Changes for Experiment 2

### A. Structural Changes (Pipeline-level)

#### A1. Add Post-Generation Jargon Glossing Step
**Rationale:** Rather than relying solely on prompt instructions, add a lightweight post-processing step that:
1. Detects legal terms not present in user input
2. Appends parenthetical glosses automatically

**Implementation:**
```python
LEGAL_GLOSSES = {
    "lawful permanent resident": "green card holder",
    "eminent domain": "government taking private land",
    "guardianship": "legal right to make decisions for someone",
    "foreclosure": "losing your home because of unpaid mortgage",
    "bankruptcy": "legal process to deal with debt you can't pay",
    "executor": "person who handles the estate",
    "SSA": "Social Security Administration",
    "SSI": "Supplemental Security Income (benefits for low income)",
    "EEOC": "Equal Employment Opportunity Commission",
    ...
}
```

**Location:** Add to `app/services/classification_service.py` after semantic merge, before final output.

#### A2. Add Redundancy Detection
**Rationale:** 17.5% of non-Dale failures ask users to repeat info they already provided.

**Implementation:** Before returning questions, check if any question's core concept appears in the user's original text. Flag for removal or rephrase.

```python
def is_redundant(question: str, user_input: str) -> bool:
    # Extract key entities from question options
    # Check if user already stated this information
    ...
```

#### A3. Failsafe for Empty/Error Responses
**Rationale:** One failure showed "All classifier providers failed to return a response" — internal message leaking to user.

**Implementation:** Add guard in classification service to return a graceful fallback question instead of debug messages.

---

### B. Prompt-Level Changes

#### B1. Enhanced `default.txt` — Explicit Glossing Instruction
**Current:**
```
- Instead of legal jargon, always use simple translations into ordinary terms
```

**Proposed:**
```
- When you must use a legal term, ALWAYS add a plain-English explanation in parentheses.
  Examples:
  • "guardianship (legal right to make decisions for someone)"
  • "executor (person who handles the estate after someone dies)"
  • "foreclosure (losing your home because of unpaid mortgage)"
- NEVER use acronyms (SSA, SSI, EEOC, FMLA) without spelling them out AND explaining what they mean.
```

#### B2. Enhanced `default.txt` — Anti-Redundancy Instruction
**Add new bullet:**
```
- Before including a question, check: did the user already answer this? If yes, do NOT ask it.
  Example: If user says "my landlord won't return my deposit", do NOT ask "Is this about a security deposit?"
```

#### B3. Enhanced `default.txt` — Word Choice Substitutions
**Add explicit substitution list:**
```
- Use these simpler words instead of formal ones:
  • "found guilty" instead of "convicted"
  • "court order to stay away" instead of "restraining order"  
  • "person who handles the estate" instead of "executor"
  • "green card holder" instead of "lawful permanent resident"
  • "which court" instead of "jurisdiction"
  • "benefits" instead of "SSI/SSDI" (unless user used acronym)
```

#### B4. Enhanced `semantic_merge.txt` — Merge Quality Check
**Add to merge goals:**
```
Before finalizing merged questions:
1. Read each question aloud — if it sounds stiff or formal, rewrite it conversationally.
2. Check: Does any question repeat something the user already told us? Remove it.
3. Check: Does any question use a word the user didn't use AND lacks a parenthetical explanation? Fix it.
```

#### B5. Question Count Guidance
**Observation:** Some cases generate 3 questions when 1-2 would suffice. More questions = more chances to fail readability.

**Proposed addition to `default.txt`:**
```
- Generate the MINIMUM number of questions needed to classify the problem:
  • If the user's issue is already clear, generate 0-1 questions
  • If there's one key ambiguity, generate 1 question
  • Only generate 2-3 questions if genuinely unclear between multiple categories
```

---

### C. Sequencing / Flow Changes

#### C1. Two-Pass Question Generation
**Rationale:** Current single-pass generation often produces questions that pass semantic checks but fail readability. 

**Proposed flow:**
1. **Pass 1 (Current):** Generate initial classification + questions
2. **Pass 2 (New):** Send questions through a "simplification" prompt that:
   - Rewrites each question at 6th grade level
   - Adds glosses for any legal terms
   - Removes redundant questions
   - Combines options where possible

**Tradeoff:** Adds latency + cost. Consider making this optional based on initial Dale-Chall score.

#### C2. Example-Driven Few-Shot Prompting
**Rationale:** Current prompts describe rules but don't show examples of good vs. bad questions.

**Proposed addition to `default.txt`:**
```
EXAMPLES OF GOOD FOLLOW-UP QUESTIONS:
✓ "Are you looking for help with a work injury, or a problem with how you're treated at work?"
  (Clear, simple, two distinct options)

✓ "Did the other driver have insurance?"
  (Short, direct, yes/no)

✓ "Who owns the home — you, your spouse, or both of you?"
  (Plain words, covers all options)

EXAMPLES OF BAD FOLLOW-UP QUESTIONS:
✗ "Are you seeking representation for a personal injury claim or workers' compensation matter?"
  (Too formal: "seeking representation", "matter")

✗ "Was the defendant convicted of a felony?"
  (Jargon: "defendant", "convicted", "felony" — user may not know these)

✗ "Do you have an existing court order regarding custody or visitation?"
  (If user already said they have a custody order, don't ask)
```

---

### D. Evaluation Config Adjustments (Optional, for consideration)

#### D1. Relax Dale-Chall to 8.5 (currently 7.9)
**Rationale:** 165 tests fail ONLY on Dale-Chall while passing all semantic rubrics. A 7.9 threshold is ~9th grade; 8.5 is ~10th grade. Many legally accurate questions that humans find clear score 8-9.

**Risk:** May allow some genuinely hard-to-read questions through. Mitigation: Keep sentence length check as secondary gate.

#### D2. Add LLM-Graded "Echo Check" Assertion
**Rationale:** The jargon rubric relies on LLM judgment of "echo-or-gloss." An explicit programmatic check could catch more:
```python
def check_echo_or_gloss(question: str, user_input: str, term: str) -> bool:
    # Return True if term appears in user_input OR has parenthetical gloss in question
    ...
```

---

## Recommended Implementation Order

| Priority | Change | Effort | Expected Impact |
|----------|--------|--------|-----------------|
| 1 | B1-B3: Prompt glossing + anti-redundancy instructions | Low | Medium (+5-10 tests) |
| 2 | B4-B5: Merge quality + question count | Low | Low-Medium (+3-5 tests) |
| 3 | C2: Few-shot examples in prompt | Low | Medium (+5-8 tests) |
| 4 | A1: Post-generation glossing service | Medium | Medium-High (+10-15 tests) |
| 5 | A3: Failsafe for error messages | Low | Low (+1-2 tests) |
| 6 | C1: Two-pass generation | High | High (+15-25 tests) |
| 7 | D1: Relax Dale-Chall threshold | Config only | High (+30-50 tests if relaxed) |

---

## Proposed Experiment 2 Scope

For the next evaluation run, implement **Priority 1-3** (prompt-level changes only, minimal code changes):

1. Update `default.txt` with explicit glossing instruction + word substitution list
2. Update `default.txt` with anti-redundancy instruction
3. Update `default.txt` with minimum question count guidance
4. Update `default.txt` with good/bad examples
5. Update `semantic_merge.txt` with merge quality checklist

**Expected outcome:** +10-20 passing tests (44% → 47-49%)

---

## Appendix: Specific Question Rewrites for Testing

Here are manual rewrites of the most common failure patterns to validate the approach:

| Original (Fails) | Rewrite (Should Pass) |
|------------------|----------------------|
| "Are you married to a U.S. citizen or a lawful permanent resident?" | "Are you married to a U.S. citizen or a green card holder?" |
| "Were you convicted of a crime?" | "Were you found guilty of a crime?" |
| "Do you have an existing court order regarding custody or visitation?" | "Do you already have a court order about who the child lives with or when each parent sees them?" |
| "Are you seeking representation for eminent domain?" | "Is the government trying to take your land?" |
| "Q1: All classifier providers failed to return a response" | "What is the main legal problem you need help with?" (fallback) |
| "Is the original issue about unpaid rent from a tenant?" (when user said this) | *Remove question entirely* |

---

Generated by: GitHub Copilot (Claude Opus 4.5)
Date: 2026-01-24
