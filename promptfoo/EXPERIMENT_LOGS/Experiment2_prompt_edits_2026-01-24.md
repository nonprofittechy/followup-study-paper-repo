# Experiment 2 — Prompt Edits Documentation (2026-01-24)

## Summary
- **Files changed:** `app/prompts/default.txt`, `app/prompts/semantic_merge.txt`
- **Purpose:** Implement 4 priority prompt changes to reduce jargon failures and redundant questions

## Changes Overview

### Change 1: Explicit Glossing Instruction
Add requirement to always include parenthetical explanations for legal terms.

### Change 2: Word Substitution List  
Provide explicit list of simpler word alternatives for common legal terms.

### Change 3: Anti-Redundancy Instruction
Explicitly instruct not to ask questions the user already answered.

### Change 4: Few-Shot Examples
Add good/bad question examples to guide generation.

---

## Full Diffs

### `app/prompts/default.txt`

```diff
 FOLLOW-UP QUESTIONS GUIDELINES:
 - Limit to 3 questions
 - Prefer multiple choice over open-ended questions
 - Question types: "yesno", "radio" (single choice), "checkbox" (multiple choice), "text"
 - Focus on getting answers that would significantly change which taxonomy term you select to classify the problem
 - Include "options" array for radio/checkbox types, omit for yesno/text/file
 - Use plain language, including simple vocabulary terms like "get" instead of obtain, "want" instead of "seeking", etc.
 - As much as possible, use informal, every day language without pandering or rudeness.
 - Instead of legal jargon, always use simple translations into ordinary terms, targeting a 6th grade education level
 - If the taxonomy term uses complex legal jargon, still translate these terms into simpler language
+- When you must use a legal term, ALWAYS add a plain-English explanation in parentheses:
+  Examples: "guardianship (legal right to make decisions for someone)", "executor (person who handles the estate)", "foreclosure (losing your home because of unpaid mortgage)"
+- NEVER use acronyms (SSA, SSI, EEOC, FMLA, ADA) without spelling them out AND explaining what they mean.
+- Use these simpler words instead of formal legal terms:
+  • "found guilty" instead of "convicted"
+  • "court order to stay away" instead of "restraining order"
+  • "person who handles the estate" instead of "executor"
+  • "green card holder" instead of "lawful permanent resident"
+  • "which state or court" instead of "jurisdiction"
+  • "benefits" instead of "SSI/SSDI" (unless user used the acronym)
+  • "end your marriage" instead of "divorce" (unless user used the word)
+- Before including a question, check: did the user already answer this? If yes, do NOT ask it.
+  Example: If user says "my landlord won't return my deposit", do NOT ask "Is this about a security deposit?"
+- Generate the MINIMUM number of questions needed. If the issue is clear, generate 0-1 questions.
 - Do NOT ask about what the user plans to do or wants to do. Only ask routing and classification questions that help identify the legal issue type and appropriate attorney specialty.
 - Keep the generated question in the same language as the user's original problem description. For example: if they use Spanish to ask a question, your generated question should also be in Spanish.
 - Once the user has been asked a question avoid asking the same question.
+
+EXAMPLES OF GOOD FOLLOW-UP QUESTIONS:
+✓ "Are you looking for help with a work injury, or a problem with how you're treated at work?"
+  (Clear, simple, two distinct options)
+✓ "Did the other driver have insurance?"
+  (Short, direct, yes/no)
+✓ "Who owns the home — you, your spouse, or both of you?"
+  (Plain words, covers all options)
+
+EXAMPLES OF BAD FOLLOW-UP QUESTIONS (DO NOT GENERATE THESE):
+✗ "Are you seeking representation for a personal injury claim or workers' compensation matter?"
+  (Too formal: "seeking representation", "matter")
+✗ "Was the defendant convicted of a felony?"
+  (Jargon: "defendant", "convicted", "felony" — user may not know these)
+✗ "Do you have an existing court order regarding custody or visitation?"
+  (If user already said they have a custody order, don't ask)
+✗ "Are you married to a lawful permanent resident?"
+  (Use "green card holder" instead)
```

### `app/prompts/semantic_merge.txt`

```diff
 Your goals are to:
 1. Simplify the language to improve plain language readability.
   * Add explanations of legal jargon when helpful.
   * Use simpler vocabulary terms to make your phrasing colloquial
   * Use simple syntax, including active voice. Avoid nominalizations and other complex phrasing.
+  * When using a legal term, add a parenthetical explanation: "guardianship (right to make decisions for someone)"
+  * Use these simpler words: "found guilty" not "convicted", "green card holder" not "lawful permanent resident", "court order to stay away" not "restraining order"
 1. Remove questions that are not relevant to the goal of classifying the user's problem.
+  * Check: did the user already answer this in their description? If yes, remove the question.
 1. Merge similar questions so there are not many repetitive questions.
 1. Rephrase questions so that they only ask about one topic at a time.
 1. Remove questions that are about next steps/advice rather than classification or routing.
 1. Prefer questions whose answers map directly to an area of law.
 1. Aim for 1 question; only output 2 if they resolve different category splits.
+
+FINAL CHECK before returning:
+1. Read each question aloud — if it sounds stiff or formal, rewrite it conversationally.
+2. Does any question repeat something the user already told us? Remove it.
+3. Does any question use a word the user didn't use AND lacks a parenthetical explanation? Fix it.
+4. Are there any acronyms without explanations? Spell them out and explain.
```

---

## Expected Impact
Based on Experiment 1 analysis:
- **Jargon failures:** 102 → target reduction of 30-50%
- **Relevance failures:** 20 → target reduction of 50%
- **Overall pass rate:** 44.23% → target 48-52%

---

Generated by: GitHub Copilot (Claude Opus 4.5)
Date: 2026-01-24


---

## Experiment 2 — Eval Results Summary (2026-01-24)

- Run compared:
  - Baseline: `eval-1YV-2026-01-23T22:29:05`
  - After edits: `eval-loB-2026-01-24T16:45:28`
- Total tests: **416**
- Passing (baseline): **169 / 416 = 40.62%**
- Passing (after): **239 / 416 = 57.45%**  (+70 cases, +16.83pp)

### Dale–Chall impact
- Dale-only failures (baseline → after): **177 → 135** (-42)
- Pass rate without Dale–Chall: **83.17% → 89.90%** (+6.73pp)

### Supporting files
- `promptfoo/EXPERIMENT_LOGS/Experiment2_followup_questions_eval_postedit_2026-01-24.md`
- `promptfoo/EXPERIMENT_LOGS/Experiment2_dale_only_fails_after_edits.csv`
- `promptfoo/EXPERIMENT_LOGS/Experiment2_sample_failures_readability_comparison.md`
- `promptfoo/EXPERIMENT_LOGS/Experiment2_flipped_examples.md`
- `promptfoo/EXPERIMENT_LOGS/Experiment2_non_dale_failure_analysis_2026-01-24.md`
- `promptfoo/EXPERIMENT_LOGS/Experiment2_non_dale_failure_modes.csv`
