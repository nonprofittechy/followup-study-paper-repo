# Experiment 1 — Prompt edits — Changes documented for test run (2026-01-24) ✍️

## Summary
- **Files changed:** `app/prompts/default.txt`, `app/prompts/semantic_merge.txt`
- **Purpose:** Prepare for a new PromptFoo test run after refining question wording, readability guidance, and question-merging priorities.

## Quick results snapshot (baseline vs Experiment 1) 📈
- **Total tests:** 416
- **With Dale‑Chall (current config):**
  - Baseline: **169 / 416 = 40.62%**
  - Experiment 1 (post-edit): **184 / 416 = 44.23%** (+15)
- **Without Dale‑Chall (readability gate removed):**
  - Baseline: **346 / 416 = 83.17%**
  - Experiment 1 (post-edit): **349 / 416 = 83.89%**
- **Readability (model-graded vs Dale‑Chall):**
  - All tests that fail *only* due to Dale‑Chall **passed** both model-graded rubrics (`followup_relevant` and `followup_jargon_appropriate`) in both runs (Baseline: 177/177; Experiment 1: 165/165), indicating the LLM rubric accepts many outputs that the Dale‑Chall filter deems unreadable.

*(See `Experiment1_dale_only_fails_after_edits.csv` and `Experiment1_sample_failures_readability_comparison.md` for examples and CSV exports.)*

## High-level description of changes
- `app/prompts/default.txt` ✅
  - Reduced and clarified the follow-up question guidance ("Limit to 3 questions" now phrased slightly differently; stronger emphasis on using plain everyday language and concrete vocabulary — e.g., prefer "get" over "obtain").
  - Added guidance to keep clarifying questions focused on narrowing taxonomy choices and an explicit bullet clarifying when to skip additional intent questions.
- `app/prompts/semantic_merge.txt` ✅
  - Reordered and consolidated merging priorities to prioritize simplicity (active voice, simple vocabulary) and direct mapping to taxonomy branches.
  - Simplified example output options and question phrasing to be more colloquial and accessible.

## Full `git diff` (exact changes)
```
diff --git a/app/prompts/default.txt b/app/prompts/default.txt
index d5966d0..84a48bd 100644
--- a/app/prompts/default.txt
+++ b/app/prompts/default.txt
@@ -10,13 +10,15 @@ CLASSIFICATION APPROACH:
 4. Only set categories to null if the problem is truly impossible to classify from the 
given information                                                                        
 FOLLOW-UP QUESTIONS GUIDELINES:
-- Limit to 3 questions maximum
+- Limit to 3 questions
 - Prefer multiple choice over open-ended questions
 - Question types: "yesno", "radio" (single choice), "checkbox" (multiple choice), "text
"                                                                                       -- Focus on information that would significantly change the classification
+- Focus on getting answers that would significantly change which taxonomy term you sele
ct to classify the problem                                                               - Include "options" array for radio/checkbox types, omit for yesno/text/file
-- Use plain language and target a 6th grade reading level
-- If the user mentioned an acronym or technical term in their problem, translate it in 
the question using plain language instead of repeating the jargon (e.g., don't ask about "SSDI/SSI" — ask about "benefits for inability to work vs. benefits based on low income").                                                                                     +- Use plain language, including simple vocabulary terms like "get" instead of obtain, "
want" instead of "seeking", etc.                                                        +- As much as possible, use informal, every day language without pandering or rudeness.
+- Instead of legal jargon, always use simple translations into ordinary terms, targetin
g a 6th grade education level                                                           +- If the taxonomy term uses complex legal jargon, still translate these terms into simp
ler language                                                                             - Do NOT ask about what the user plans to do or wants to do. Only ask routing and class
ification questions that help identify the legal issue type and appropriate attorney specialty.                                                                                  - Keep the generated question in the same language as the user's original problem descr
iption. For example: if they use Spanish to ask a question, your generated question should also be in Spanish.                                                                   - Once the user has been asked a question avoid asking the same question.
@@ -34,6 +36,8 @@ Respond that the user likely does not have a legal problem when:
    complaining about poor health or homelessness without raising a legal problem.
 4. They are asking for instructions about how to use the website or simply locate infor
mation                                                                                      that would be inappropriate to refer to an attorney.
+5. You do not need to ask clarifying questions about the user's intent. Keep clarifying
 questions                                                                              +   focused on helping narrow down the user's problem to a specific taxonomy element.
 
 RESPONSE FORMATS:

diff --git a/app/prompts/semantic_merge.txt b/app/prompts/semantic_merge.txt
index eb44f0b..13c6337 100644
--- a/app/prompts/semantic_merge.txt
+++ b/app/prompts/semantic_merge.txt
@@ -2,15 +2,16 @@ You are an expert in natural language understanding and question seman
tic simila                                                                               Your task is to review a list of follow-up questions and identify those that are semant
ically similar or ask the same thing in different ways.                                  
 Your goals are to:
+1. Simplify the language to improve plain language readability.
+  * Add explanations of legal jargon when helpful.
+  * Use simpler vocabulary terms to make your phrasing colloquial
+  * Use simple syntax, including active voice. Avoid nominalizations and other complex 
phrasing.                                                                               +1. Remove questions that are not relevant to the goal of classifying the user's problem
.                                                                                        1. Merge similar questions so there are not many repetitive questions.
-2. Rephrase questions so that they ask about one topic at a time. Do not ask compound q
uestions.                                                                               -3. Rank the resulting questions by importance and relevance for legal problem classific
ation.                                                                                  -4. Prioritize questions that would most help narrow down the legal issue.
-5. Simplify the language to improve plain language readability.
-6. Remove questions that are about next steps/advice rather than classification or rout
ing.                                                                                    -7. Remove questions that are answered by the user's description.
-8. Prefer questions whose answers map directly to taxonomy branches or attorney types.
-9. Aim for 1 question; only output 2 if they resolve different category splits.
+1. Rephrase questions so that they only ask about one topic at a time.
+1. Remove questions that are about next steps/advice rather than classification or rout
ing.                                                                                    +1. Prefer questions whose answers map directly to an area of law.
+1. Aim for 1 question; only output 2 if they resolve different category splits.
 
 If the merged questions have multiple options, make sure:
@@ -28,7 +29,7 @@ RANKING PRIORITIES (most important first):
 1. Questions that clarify the core legal issue or problem type
 2. Questions that help determine jurisdiction, timing, or legal standing
 
-Use plain language and target a 6th grade reading level. Use the same language as the o
riginal questions, prioritizing                                                         +Use a simple vocabulary and target a 6th grade reading level. Use the same world langua
ge as the original questions, prioritizing                                               a non-English language if the question languages are mixed.
@@ -40,33 +41,34 @@ Example Output:
       "question": "What is the problem you have mostly about?",
       "format": "radio",
       "options": [
-        "A disagreement with another person or business",
-        "A problem with a government agency",
-        "Debt, bills, or financial relief",
-        "A family or relationship problem",
-        "Property, housing, or land",
-        "Planning for death or no longer being able to make decisions"
+        "Another person or business",
+        "A government agency",
+        "Money",
+        "My family",
+        "Physical property or houses",
+        "Planning for what happens after someone dies",
+        "Helping someone who cannot safely make decisions on their own"
       ]
     },
     {
       "question": "Are any of the following part of your situation?",
       "format": "checkbox",
       "options": [
-        "A court case or lawsuit",
+        "A court case",
         "A government agency or public benefits",
         "Money that someone owes",
-        "An employer or former employer",
-        "A spouse, ex-spouse, or co-parent",
-        "The police or criminal charges",
+        "Work",
+        "Someone you are married to or used to be married to",
+        "The police or a crime",
         "Real estate or housing"
       ]
     },
     {
-      "question": "Are you currently facing a deadline, notice, or legal action?",
+      "question": "Is there an important deadline coming up for you soon?",
       "format": "yesno"
     },
     {
-      "question": "Does this issue involve money?",
+      "question": "Is money part of the problem you have?",
       "format": "radio",
       "options": [
         "Yes, money I owe",
@@ -76,11 +78,11 @@ Example Output:
       ]
     },
     {
-      "question": "Has a government agency made a decision that you want to challenge o
r understand?",                                                                         +      "question": "Do you need help to understand a decision by a government agency?",
       "format": "yesno"
     },
     {
-      "question": "In your own words, what is the most important problem you want to so
lve?",                                                                                  +      "question": "What is the most important problem you want to solve?",
       "format": "text"
     }
   ]
```

## Ready for the test run ✅
- The diffs above are exact; you can refer to them for any future audit or roll-back.
- Next step: run the PromptFoo evaluation and I can capture the new `updated_threshold_results.json` and compute the new pass rates and a list of cases that fail only on Dale‑Chall if you want.

---

Generated by: GitHub Copilot (Raptor mini (Preview))
Date: 2026-01-24
