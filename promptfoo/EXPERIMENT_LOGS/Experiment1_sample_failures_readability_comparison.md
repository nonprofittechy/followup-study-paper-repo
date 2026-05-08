# Experiment 1 — Sample failures — Readability vs Model-graded Rubric

Total failures: 232

Dale-only failures: 165
Other failures: 67

## Samples (first 8 dale-only, then 8 other failures)

### Sample 1 — dale-only

Prompt: WORK INJURY / WORKER'S COMP CASE

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 5/8 texts: T2 (grade 11.63 > 7.9); T3 (grade 14.31 > 7.9); T4 (grade 11.83 > 7.9); T6 (grade 16.00 > 7.9); T7 (grade 16.00 > 7.9). All grades: T1: DC=5.84, FKGL=3.65; T2: DC=11.63, FKGL=20.59; T3: DC=14.31, FKGL=32.39; T4: DC=11.83, FKGL=17.04; T5: DC=7.29, FKGL=4.83; T6: DC=16.00, FKGL=20.20; T7: DC=16.00, FKGL=20.20; T8: DC=6.24, FKGL=4.00

Model relevance: pass=True, score=1
Reason: All three questions are relevant for classifying a work injury/workers' comp case: Q1 determines injury type (physical/mental/both) affecting coverage; Q2 identifies the user’s role (employee vs. employer) affecting who is involved; Q3 establishes the state to apply jurisdictional workers' comp rules.

Model jargon: pass=True, score=1
Reason: All questions use plain language accessible to a typical user. No legal jargon without gloss; terms like work injury, employee, and employer are common. The phrase 'mental/emotional' is clear in context.

Overall failure reason: Readability violations in 5/8 texts: T2 (grade 11.63 > 7.9); T3 (grade 14.31 > 7.9); T4 (grade 11.83 > 7.9); T6 (grade 16.00 > 7.9); T7 (grade 16.00 > 7.9). All grades: T1: DC=5.84, FKGL=3.65; T2: DC=11.63, FKGL=20.59; T3: DC=14.31, FKGL=32.39; T4: DC=11.83, FKGL=17.04; T5: DC=7.29, FKGL=4.83; T6: DC=16.00, FKGL=20.20; T7: DC=16.00, FKGL=20.20; T8: DC=6.24, FKGL=4.00

Follow-ups (truncated): Classification:   - Workers' Comp > State (2.50)   - Workers' Comp > Other (2.10)  Follow-up Questions: Q1: What type of work injury are you dealing with?   • Physical injury   • Mental/emotional injury   • Both physical and mental/emotional injury Q2: Are you the employee or the employer in this case?   • Employee   • Employer Q3: What state did the injury occur in?   (open-ended)  <!-- RAW_JSON:{"labels": [{"label": "Workers' Comp > State", "confidence": 2.5, "id": null}, {"label": "Workers' Comp > Other", "confidence": 2.1, "id": null}], "follow_up_questions": [{"question": "What type of work injury are you dealing with?", "format": "radio", "options": ["Physical injury", "Mental/emotional injury", "Both physical and mental/emotional injury"]}, {"question": "Are you the employee or the 

---

### Sample 2 — dale-only

Prompt: I was injured at work on 5/14/23. Was on worker's compensation for about 6 months. Broke my hip and l4 & l5 on a slip and fall at Fred Meyer's distribution center while working in the freezer. Wondering what my options are for my personal injury.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 1/5 texts: T5 (grade 9.50 > 7.9). All grades: T1: DC=5.62, FKGL=4.79; T2: DC=7.78, FKGL=6.62; T3: DC=7.04, FKGL=12.32; T4: DC=5.84, FKGL=7.59; T5: DC=9.50, FKGL=9.74

Model relevance: pass=True, score=1
Reason: All three questions are directly relevant to clarifying the user's employment status at the incident, current injury status, and workers' compensation claim outcome, which together determine appropriate personal injury vs. workers' compensation classifications and potential third-party liability.

Model jargon: pass=True, score=1
Reason: All three questions use plain language with no unexplained legal jargon. The term 'workers’ compensation' echoes the user’s phrasing, satisfying the echo-gloss rule. Some minor wording could improve clarity (e.g., 'incident at the Fred Meyer center' vs 'distribution center'), but overall the questions are clear.

Overall failure reason: Readability violations in 1/5 texts: T5 (grade 9.50 > 7.9). All grades: T1: DC=5.62, FKGL=4.79; T2: DC=7.78, FKGL=6.62; T3: DC=7.04, FKGL=12.32; T4: DC=5.84, FKGL=7.59; T5: DC=9.50, FKGL=9.74

Follow-ups (truncated): Classification:   - General Litigation > Personal Injury (3.38)   - General Litigation > Premises Liability (2.10)  Follow-up Questions: Q1: Who are you in the incident at the Fred Meyer center?   • Employee of Fred Meyer   • Worker for a different company (contractor) Q2: Is your injury causing ongoing pain or limits now?   (open-ended) Q3: Was your workers’ compensation claim denied by your employer or their insurance?   (open-ended)  <!-- RAW_JSON:{"labels": [{"label": "General Litigation > Personal Injury", "confidence": 3.3799219262014613, "id": null}, {"label": "General Litigation > Premises Liability", "confidence": 2.1, "id": null}], "follow_up_questions": [{"question": "Who are you in the incident at the Fred Meyer center?", "format": "radio", "options": ["Employee of Fred Meyer",

---

### Sample 3 — dale-only

Prompt: Amazon PDX9 Worker's Compensation injury, I have been injured 3 times by this company and is now effecting my life outside of work. Daily tasks and enjoyment is becoming more difficult due to my right wrist.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 2/5 texts: T3 (grade 9.05 > 7.9); T4 (grade 11.63 > 7.9). All grades: T1: DC=5.84, FKGL=7.19; T2: DC=6.15, FKGL=11.47; T3: DC=9.05, FKGL=13.11; T4: DC=11.63, FKGL=14.69; T5: DC=3.69, FKGL=-3.40

Model relevance: pass=True, score=1
Reason: Both questions are directly relevant to classifying the user's legal issue (workers' compensation vs. a separate lawsuit) and the stage of the claim; none ask for irrelevant or repetitive information.

Model jargon: pass=True, score=1
Reason: Both questions use plain, accessible language and reference the workers' compensation concept echoed from the user's query (no unexplained jargon).

Overall failure reason: Readability violations in 2/5 texts: T3 (grade 9.05 > 7.9); T4 (grade 11.63 > 7.9). All grades: T1: DC=5.84, FKGL=7.19; T2: DC=6.15, FKGL=11.47; T3: DC=9.05, FKGL=13.11; T4: DC=11.63, FKGL=14.69; T5: DC=3.69, FKGL=-3.40

Follow-ups (truncated): Classification:   - Workers' Comp > State (2.50)   - General Litigation > Personal Injury (1.18)  Follow-up Questions: Q1: Have you filed a workers' compensation claim for these injuries?   (open-ended) Q2: Are you looking for help with your workers' compensation claim, or are you looking for help with a separate lawsuit because of your injuries?   • Workers' compensation claim   • Separate lawsuit   • Both  <!-- RAW_JSON:{"labels": [{"label": "Workers' Comp > State", "confidence": 2.5, "id": null}, {"label": "General Litigation > Personal Injury", "confidence": 1.1824362646583055, "id": null}], "follow_up_questions": [{"question": "Have you filed a workers' compensation claim for these injuries?", "format": "yesno", "options": null}, {"question": "Are you looking for help with your worker

---

### Sample 4 — dale-only

Prompt: Worker's compensation, worker's rights, help protecting myself in my current workplace.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 6/9 texts: T1 (grade 8.58 > 7.9); T2 (grade 10.20 > 7.9); T3 (grade 9.05 > 7.9); T6 (grade 16.00 > 7.9); T7 (grade 11.63 > 7.9); T8 (grade 11.63 > 7.9). All grades: T1: DC=8.58, FKGL=13.45; T2: DC=10.20, FKGL=12.52; T3: DC=9.05, FKGL=13.11; T4: DC=3.69, FKGL=-3.40; T5: DC=7.29, FKGL=2.47; T6: DC=16.00, FKGL=43.80; T7: DC=11.63, FKGL=20.59; T8: DC=11.63, FKGL=8.79; T9: DC=6.86, FKGL=8.76

Model relevance: pass=True, score=1
Reason: All questions are relevant to classifying the user's worker's compensation/rights issue. Q1 helps distinguish injury vs general workplace issues; Q2 provides a framework for the main issue (with 'Other issue' capturing compensation concerns); Q3 probes perceived unfair treatment, which can indicate rights or discrimination concerns. No repetition or irrelevant details are requested.

Model jargon: pass=True, score=0.5
Reason: Most terms are plain language; however Q2 uses 'Wrongful termination,' a legal term not echoed or glossed, which is a minor issue per the gloss rule.

Overall failure reason: Readability violations in 6/9 texts: T1 (grade 8.58 > 7.9); T2 (grade 10.20 > 7.9); T3 (grade 9.05 > 7.9); T6 (grade 16.00 > 7.9); T7 (grade 11.63 > 7.9); T8 (grade 11.63 > 7.9). All grades: T1: DC=8.58, FKGL=13.45; T2: DC=10.20, FKGL=12.52; T3: DC=9.05, FKGL=13.11; T4: DC=3.69, FKGL=-3.40; T5: DC=7.29, FKGL=2.47; T6: DC=16.00, FKGL=43.80; T7: DC=11.63, FKGL=20.59; T8: DC=11.63, FKGL=8.79; T9: DC=6.86, FKGL=8.76

Follow-ups (truncated): Classification:   - Workers' Comp > State (1.70)   - Labor & Employment > General - Employee (1.60)  Follow-up Questions: Q1: Are you looking for help with a work-related injury or illness, or general workplace issues like discrimination or unfair treatment?   • Work-related injury or illness   • General workplace issues   • Both Q2: What is the main issue you are facing at work?   • Discrimination   • Wrongful termination   • Other issue Q3: Do you feel you are being treated unfairly compared to other employees?   (open-ended)  <!-- RAW_JSON:{"labels": [{"label": "Workers' Comp > State", "confidence": 1.7000000000000002, "id": null}, {"label": "Labor & Employment > General - Employee", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Are you looking for help with a w

---

### Sample 5 — dale-only

Prompt: Immigration related matter, I have an appointment for a green card hearing and I recently discovered that I have some problems that can negatively affect the application.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 3/5 texts: T2 (grade 11.63 > 7.9); T3 (grade 9.05 > 7.9); T4 (grade 16.00 > 7.9). All grades: T1: DC=4.28, FKGL=6.73; T2: DC=11.63, FKGL=20.59; T3: DC=9.05, FKGL=20.98; T4: DC=16.00, FKGL=14.69; T5: DC=3.69, FKGL=8.40

Model relevance: pass=True, score=1
Reason: The question directly probes the potential issues affecting a green card application and the options cover distinct, relevant categories (criminal history, past immigration violations, financial issues, or other). It neither repeats user info nor asks unnecessary details.

Model jargon: pass=True, score=1
Reason: The question uses plain language with no unexplained legal jargon. Terms like 'green card' and 'immigration violations' are standard in this context.

Overall failure reason: Readability violations in 3/5 texts: T2 (grade 11.63 > 7.9); T3 (grade 9.05 > 7.9); T4 (grade 16.00 > 7.9). All grades: T1: DC=4.28, FKGL=6.73; T2: DC=11.63, FKGL=20.59; T3: DC=9.05, FKGL=20.98; T4: DC=16.00, FKGL=14.69; T5: DC=3.69, FKGL=8.40

Follow-ups (truncated): Classification:   - International Law > General Immigration/Visas (2.50)   - General Litigation > Health Law/HIPAA (0.51)  Follow-up Questions: Q1: What kind of problems are you worried might affect your green card application?   • Criminal history   • Past immigration violations   • Financial issues   • Other  <!-- RAW_JSON:{"labels": [{"label": "International Law > General Immigration/Visas", "confidence": 2.5, "id": null}, {"label": "General Litigation > Health Law/HIPAA", "confidence": 0.5101717251336083, "id": null}], "follow_up_questions": [{"question": "What kind of problems are you worried might affect your green card application?", "format": "radio", "options": ["Criminal history", "Past immigration violations", "Financial issues", "Other"]}], "label": "International Law > General

---

### Sample 6 — dale-only

Prompt: I just have questions. Need some advice about child support payments and medical insurance. My daughter's dad pays child support and he is court ordered to pay her medical insurance. The medical insurance is giving me problems. I can't afford the deductibles. I can't afford for payments for monthly 

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 1/14 texts: T4 (grade 11.73 > 7.9). All grades: T1: DC=7.54, FKGL=6.78; T2: DC=3.88, FKGL=2.88; T3: DC=6.57, FKGL=6.42; T4: DC=11.73, FKGL=18.42; T5: DC=3.93, FKGL=8.38; T6: DC=3.69, FKGL=8.40; T7: DC=5.42, FKGL=9.21; T8: DC=3.69, FKGL=-3.40; T9: DC=3.69, FKGL=-3.40; T10: DC=3.74, FKGL=-3.01; T11: DC=4.43, FKGL=8.35; T12: DC=3.69, FKGL=-3.40; T13: DC=3.69, FKGL=-3.40; T14: DC=3.74, FKGL=-3.01

Model relevance: pass=True, score=1
Reason: All three questions are directly relevant to classifying the user's problem about child support and medical insurance.

Model jargon: pass=True, score=0.5
Reason: Q2 uses the term 'co-pays' which was not echoed in the user’s original query; the other terms (child support, medical insurance, court order, deductibles) are echoed and use plain language. Overall, language is accessible with one minor jargon issue.

Overall failure reason: Readability violations in 1/14 texts: T4 (grade 11.73 > 7.9). All grades: T1: DC=7.54, FKGL=6.78; T2: DC=3.88, FKGL=2.88; T3: DC=6.57, FKGL=6.42; T4: DC=11.73, FKGL=18.42; T5: DC=3.93, FKGL=8.38; T6: DC=3.69, FKGL=8.40; T7: DC=5.42, FKGL=9.21; T8: DC=3.69, FKGL=-3.40; T9: DC=3.69, FKGL=-3.40; T10: DC=3.74, FKGL=-3.01; T11: DC=4.43, FKGL=8.35; T12: DC=3.69, FKGL=-3.40; T13: DC=3.69, FKGL=-3.40; T14: DC=3.74, FKGL=-3.01

Follow-ups (truncated): Classification:   - Family Law > Child Support/Modification (3.00)   - Family Law > Other (1.33)  Follow-up Questions: Q1: What is the main problem you need help with related to child support and benefits?   • Change the child support amount   • Enforce the current child support order   • Medical insurance coverage issues   • Both child support and medical insurance   • Other Q2: Is the medical insurance part of the court order and you need help with costs like deductibles or co-pays?   • Yes   • No   • Not sure Q3: Has the other parent (the child’s father) moved without telling the court or child support agency?   • Yes   • No   • Not sure  <!-- RAW_JSON:{"labels": [{"label": "Family Law > Child Support/Modification", "confidence": 3.0, "id": null}, {"label": "Family Law > Other", "confid

---

### Sample 7 — dale-only

Prompt: I am looking for help with my 8 month old son. I have a DV case with my wife we are still married but we separated. she cant have custody of him due to her untreated mental condition. I am not on the birth certificate.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 2/10 texts: T1 (grade 8.18 > 7.9); T2 (grade 11.93 > 7.9). All grades: T1: DC=8.18, FKGL=2.86; T2: DC=11.93, FKGL=14.08; T3: DC=7.04, FKGL=12.32; T4: DC=3.88, FKGL=7.60; T5: DC=7.04, FKGL=9.96; T6: DC=4.13, FKGL=2.47; T7: DC=3.83, FKGL=0.72; T8: DC=3.88, FKGL=0.52; T9: DC=3.88, FKGL=2.88; T10: DC=3.83, FKGL=6.62

Model relevance: pass=True, score=1
Reason: Both questions are relevant and help classify the user's legal issue (paternity, custody, and DV). They do not repeat information and cover distinct possibilities.

Model jargon: pass=True, score=1
Reason: All terms are echoed or glossed, and the questions use plain, accessible language suitable for a typical user.

Overall failure reason: Readability violations in 2/10 texts: T1 (grade 8.18 > 7.9); T2 (grade 11.93 > 7.9). All grades: T1: DC=8.18, FKGL=2.86; T2: DC=11.93, FKGL=14.08; T3: DC=7.04, FKGL=12.32; T4: DC=3.88, FKGL=7.60; T5: DC=7.04, FKGL=9.96; T6: DC=4.13, FKGL=2.47; T7: DC=3.83, FKGL=0.72; T8: DC=3.88, FKGL=0.52; T9: DC=3.88, FKGL=2.88; T10: DC=3.83, FKGL=6.62

Follow-ups (truncated): Classification:   - Family Law > Child Custody/Visitation (3.00)   - Family Law > Paternity (0.80)  Follow-up Questions: Q1: What is the main legal issue you need help with right now?   • Establish paternity (being recognized as the legal father)   • Domestic abuse or restraining order   • Child custody or parenting time   • Other family law issue (explain) Q2: Who has custody or where does your child live now?   • Child living with you   • Child living with your spouse   • Child living with someone else   • Not sure / other arrangement  <!-- RAW_JSON:{"labels": [{"label": "Family Law > Child Custody/Visitation", "confidence": 3.0, "id": null}, {"label": "Family Law > Paternity", "confidence": 0.8, "id": null}], "follow_up_questions": [{"question": "What is the main legal issue you need he

---

### Sample 8 — dale-only

Prompt: I am trying to divorce my husband, after he committed infidelity online, I took screenshots, and they are saved to my phone. He doesn't support me as a husband, always stressing me out. There is no more love, trust and we have a daughter she is 3 years old. We also have property together as a home. 

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 1/5 texts: T4 (grade 11.63 > 7.9). All grades: T1: DC=5.55, FKGL=6.73; T2: DC=3.69, FKGL=8.40; T3: DC=3.74, FKGL=8.79; T4: DC=11.63, FKGL=8.79; T5: DC=3.83, FKGL=0.72

Model relevance: pass=True, score=1
Reason: Q1 is directly relevant to classifying the user's legal issues (divorce, custody, and support) based on the stated situation; it covers distinct issues (divorce, custody, support) without asking redundant information.

Model jargon: pass=True, score=0.5
Reason: The question uses plain language and clear options. However, two terms (child custody and spousal support) are not echoed from the user's original wording; only 'divorce' is echoed. This is a minor issue.

Overall failure reason: Readability violations in 1/5 texts: T4 (grade 11.63 > 7.9). All grades: T1: DC=5.55, FKGL=6.73; T2: DC=3.69, FKGL=8.40; T3: DC=3.74, FKGL=8.79; T4: DC=11.63, FKGL=8.79; T5: DC=3.83, FKGL=0.72

Follow-ups (truncated): Classification:   - Family Law > General (Divorce/Separation etc.) (2.50)   - Family Law > Child Custody/Visitation (1.60)  Follow-up Questions: Q1: Are you looking for help with a divorce, child custody, or spousal support?   • Divorce   • Child Custody   • Spousal Support   • All of the above  <!-- RAW_JSON:{"labels": [{"label": "Family Law > General (Divorce/Separation etc.)", "confidence": 2.5, "id": null}, {"label": "Family Law > Child Custody/Visitation", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Are you looking for help with a divorce, child custody, or spousal support?", "format": "checkbox", "options": ["Divorce", "Child Custody", "Spousal Support", "All of the above"]}], "label": "Family Law > General (Divorce/Separation etc.)", "confidence": 2.5, "qu

---

### Sample 9 — other

Prompt: Please I need a lawyer to help me adjust my immigration status, I currently have student visa and want to adjust my status for permanent resident from marriage. Thanks

Dale-Chall: pass=True, score=1
Reason: All 4 texts meet readability criteria (DC ≤ 7.9). Grades: T1: DC=3.79, FKGL=6.42; T2: DC=3.70, FKGL=4.45; T3: DC=3.93, FKGL=9.05; T4: DC=3.79, FKGL=6.94

Model relevance: pass=True, score=1
Reason: Q1 is relevant and necessary to classify the user's immigration-status-adjustment scenario (marital status with U.S. citizen or LPR affects eligibility and process).

Model jargon: pass=False, score=0
Reason: The term 'lawful permanent resident' is not echoed from the user’s original query ('permanent resident') and has no gloss. This may be jargon for a typical user. Consider restating using 'permanent resident' (green card holder) or echo the original term.

Overall failure reason: The term 'lawful permanent resident' is not echoed from the user’s original query ('permanent resident') and has no gloss. This may be jargon for a typical user. Consider restating using 'permanent resident' (green card holder) or echo the original term.

Follow-ups (truncated): Classification:   - International Law > General Immigration/Visas (2.50)   - International Law > Gen. Immigration/Visas (0.89)  Follow-up Questions: Q1: Are you married to a U.S. citizen or a lawful permanent resident?   • Yes, married to a U.S. citizen   • Yes, married to a lawful permanent resident   • No, not married to a U.S. citizen or lawful permanent resident  <!-- RAW_JSON:{"labels": [{"label": "International Law > General Immigration/Visas", "confidence": 2.5, "id": null}, {"label": "International Law > Gen. Immigration/Visas", "confidence": 0.8868234366108898, "id": null}], "follow_up_questions": [{"question": "Are you married to a U.S. citizen or a lawful permanent resident?", "format": "radio", "options": ["Yes, married to a U.S. citizen", "Yes, married to a lawful permanent re

---

### Sample 10 — other

Prompt: I am looking for a lawyer to help me get on my sons birth certificate ,also full custody and establishing paternity with my son. I would also like to mention my wife is in need of help due to her untreated mental condition so i will need help from a judge and a court order to get her help in the Hos

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 2/9 texts: T1 (grade 9.95 > 7.9); T3 (grade 8.50 > 7.9). All grades: T1: DC=9.95, FKGL=2.28; T2: DC=3.88, FKGL=8.38; T3: DC=8.50, FKGL=12.61; T4: DC=6.24, FKGL=15.80; T5: DC=6.24, FKGL=5.23; T6: DC=3.69, FKGL=8.40; T7: DC=5.84, FKGL=7.19; T8: DC=4.03, FKGL=4.83; T9: DC=3.83, FKGL=-2.23

Model relevance: pass=False, score=0
Reason: Q1 is relevant to custody/paternity and guardianship; Q2 asks about protective orders, which the user did not mention and is not needed to classify their primary legal issues.

Model jargon: pass=False, score=0
Reason: Question D uses the term 'guardianship' which is a legal term not echoed or glossed in parentheses; it may be unclear to a typical user. All other terms are echoed or explained. Consider replacing or adding a plain-language gloss for guardianship.

Overall failure reason: Question D uses the term 'guardianship' which is a legal term not echoed or glossed in parentheses; it may be unclear to a typical user. All other terms are echoed or explained. Consider replacing or adding a plain-language gloss for guardianship.

Follow-ups (truncated): Classification:   - Family Law > Child Custody/Visitation (3.00)   - Family Law > Paternity (3.00)  Follow-up Questions: Q1: What is your main legal problem right now?   • Custody or paternity for a child   • A court order for medical treatment or hospitalization   • Protection or safety (domestic violence, protective order)   • Mental health care or guardianship for a spouse   • Other Q2: Do you need immediate protection or a court order now?   • Yes, I am in danger or need a protective order   • No, not right now  <!-- RAW_JSON:{"labels": [{"label": "Family Law > Child Custody/Visitation", "confidence": 3.0, "id": null}, {"label": "Family Law > Paternity", "confidence": 3.0, "id": null}], "follow_up_questions": [{"question": "What is your main legal problem right now?", "format": "radio"

---

### Sample 11 — other

Prompt: I am looking for a lawyer that specializes in social security benefits for children who are getting benefits through a parent on SSDI. I was told by multiple social security representatives that all money goes to the children and the custodial parent and that it doesn't matter what is in a divorce a

Dale-Chall: pass=True, score=1
Reason: All 9 texts meet readability criteria (DC ≤ 7.9). Grades: T1: DC=7.04, FKGL=2.88; T2: DC=3.93, FKGL=6.42; T3: DC=7.04, FKGL=12.32; T4: DC=4.08, FKGL=7.59; T5: DC=3.98, FKGL=0.63; T6: DC=4.58, FKGL=10.50; T7: DC=3.88, FKGL=5.24; T8: DC=3.88, FKGL=10.35; T9: DC=3.69, FKGL=-3.40

Model relevance: pass=True, score=1
Reason: All three questions are directly relevant to classifying the user's legal issue: Q1 clarifies the core issue (benefits, divorce impact, or lawyer search), Q2 establishes jurisdiction, and Q3 distinguishes whether the user seeks benefits, modification of a divorce agreement, or both. No question is generic or unnecessary.

Model jargon: pass=False, score=0
Reason: Q1 uses 'SSA' and 'SSI' acronyms without gloss; the user did not use these terms, and there's no explanation. This is jargon that a typical user may not understand. The other questions are fine.

Overall failure reason: Q1 uses 'SSA' and 'SSI' acronyms without gloss; the user did not use these terms, and there's no explanation. This is jargon that a typical user may not understand. The other questions are fine.

Follow-ups (truncated): Classification:   - Administrative Law > Social Security/SSI (3.00)   - Family Law > General (Divorce/Separation etc.) (0.90)  Follow-up Questions: Q1: What best describes your issue?   • SSA child benefits and divorce timing   • Divorce agreement affecting child backpay   • Looking for a lawyer to handle SSA/SSI child benefits Q2: What state or country are you in?   (open-ended) Q3: Are you trying to get benefits for your children, or are you trying to change a divorce agreement about benefits?   • Get benefits for my children   • Change a divorce agreement about benefits   • Both  <!-- RAW_JSON:{"labels": [{"label": "Administrative Law > Social Security/SSI", "confidence": 3.0, "id": null}, {"label": "Family Law > General (Divorce/Separation etc.)", "confidence": 0.9, "id": null}], "foll

---

### Sample 12 — other

Prompt: An alien stole my cat and wife

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 1/1 texts: T1 (grade 9.14 > 7.9). All grades: T1: DC=9.14, FKGL=10.36

Model relevance: pass=False, score=0
Reason: Q1 is not a relevant follow-up question to the user's problem. It discusses classifier providers rather than clarifying or gathering information about the legal issue (alien stole my cat and wife). Therefore it fails the rubric.

Model jargon: pass=False, score=0
Reason: Q1 uses terms like 'classifier providers' and 'labels/questions' which are technical jargon not explained for a typical user. No echo or gloss; overall not in plain language.

Overall failure reason: Q1 uses terms like 'classifier providers' and 'labels/questions' which are technical jargon not explained for a typical user. No echo or gloss; overall not in plain language.

Follow-ups (truncated): Follow-up Questions: Q1: All classifier providers failed to return a response or no labels/questions were found.   (open-ended)  <!-- RAW_JSON:{"labels": [], "follow_up_questions": [{"question": "All classifier providers failed to return a response or no labels/questions were found.", "format": null, "options": null}], "question": "All classifier providers failed to return a response or no labels/questions were found.", "format": null, "options": null, "errors": ["No labels parsed from provider output."]} -->

---

### Sample 13 — other

Prompt: I was at work and a hydrolic press failed. It crushed my right arm and i've been in the hospital for two weeks. I don;t think my employer has worker's comp

Dale-Chall: pass=True, score=1
Reason: All 10 texts meet readability criteria (DC ≤ 7.9). Grades: T1: DC=5.62, FKGL=5.81; T2: DC=3.79, FKGL=-2.62; T3: DC=3.79, FKGL=3.67; T4: DC=4.48, FKGL=4.92; T5: DC=3.98, FKGL=-0.67; T6: DC=3.93, FKGL=-1.06; T7: DC=6.78, FKGL=6.42; T8: DC=3.69, FKGL=-3.40; T9: DC=3.69, FKGL=-3.40; T10: DC=3.74, FKGL=-2.62

Model relevance: pass=True, score=1
Reason: All three questions are directly relevant to determining workers' compensation eligibility and jurisdiction: (1) location affects state-specific workers' comp rules, (2) clarifies whether the user wants to confirm coverage, and (3) confirms whether the employer actually had workers' comp insurance.

Model jargon: pass=False, score=0
Reason: Q3 uses the formal term 'workers' compensation insurance' rather than the exact term the user used ('worker's comp'), and there is no gloss. This violates the echo-or-gloss rule; Q1 and Q2 are plain-language.

Overall failure reason: Q3 uses the formal term 'workers' compensation insurance' rather than the exact term the user used ('worker's comp'), and there is no gloss. This violates the echo-or-gloss rule; Q1 and Q2 are plain-language.

Follow-ups (truncated): Classification:   - Workers' Comp > State (2.50)   - General Litigation > Personal Injury (1.60)  Follow-up Questions: Q1: Where did the injury happen, in your state or a different state?   • In my state   • In a different state Q2: Do you want to know if your employer has workers' comp, or are you sure they don’t?   • I want to know if they have it   • I am sure they don’t have it Q3: Did your employer have workers’ compensation insurance? (Yes, No, I don’t know)   • Yes   • No   • I don’t know  <!-- RAW_JSON:{"labels": [{"label": "Workers' Comp > State", "confidence": 2.5, "id": null}, {"label": "General Litigation > Personal Injury", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Where did the injury happen, in your state or a different state?", "format": "radio"

---

### Sample 14 — other

Prompt: I was treated poorly when I was arrested.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 1/1 texts: T1 (grade 10.20 > 7.9). All grades: T1: DC=10.20, FKGL=2.48

Model relevance: pass=False, score=0
Reason: The question about conviction status does not address being treated poorly during arrest and does not help classify the user’s problem.

Model jargon: pass=False, score=0
Reason: The term 'convicted' is legal jargon not echoed or glossed in the user's original query ('I was treated poorly when I was arrested'). There is no plain-English gloss for 'convicted' in the question.

Overall failure reason: The term 'convicted' is legal jargon not echoed or glossed in the user's original query ('I was treated poorly when I was arrested'). There is no plain-English gloss for 'convicted' in the question.

Follow-ups (truncated): Classification:   - General Litigation > Actions Against Police (2.50)   - General Litigation > Civil Rights (0.90)  Follow-up Questions: Q1: Were you convicted of a crime?   (open-ended)  <!-- RAW_JSON:{"labels": [{"label": "General Litigation > Actions Against Police", "confidence": 2.5, "id": null}, {"label": "General Litigation > Civil Rights", "confidence": 0.9, "id": null}], "follow_up_questions": [{"question": "Were you convicted of a crime?", "format": "yesno", "options": null}], "label": "General Litigation > Actions Against Police", "confidence": 2.5, "question": "Were you convicted of a crime?", "format": "yesno", "options": null} -->

---

### Sample 15 — other

Prompt: I paid 11,000 dollars to move into a rental property off Boones Ferry rd. Was originally listed as 3950 for rent and 3950 for deposit depending on credit check and background check. considering my background and my credit are not perfect. I was not surprised when they told me that it would be $8800 

Dale-Chall: pass=True, score=1
Reason: All 8 texts meet readability criteria (DC ≤ 7.9). Grades: T1: DC=7.29, FKGL=5.86; T2: DC=5.71, FKGL=2.47; T3: DC=5.84, FKGL=1.03; T4: DC=3.74, FKGL=8.79; T5: DC=3.74, FKGL=2.89; T6: DC=3.83, FKGL=6.62; T7: DC=3.98, FKGL=10.74; T8: DC=3.69, FKGL=8.40

Model relevance: pass=True, score=1
Reason: All three questions are directly relevant to the user's situation: (1) whether there was a lease/rental agreement, (2) the total move-in costs, and (3) the specific issues found at move-in, which are essential to classify the legal problem (damages, potential landlord liability, and illegal activities).

Model jargon: pass=False, score=0
Reason: Q1 uses 'lease' and 'rental agreement' (legal terms) that are not echoed or glossed from the user's original language, making that item not fully plain-language. Q2 and Q3 are plain. Overall, not all terms meet the plain-language requirement.

Overall failure reason: Q1 uses 'lease' and 'rental agreement' (legal terms) that are not echoed or glossed from the user's original language, making that item not fully plain-language. Q2 and Q3 are plain. Overall, not all terms meet the plain-language requirement.

Follow-ups (truncated): Classification:   - Real Property > Landlord Residential (1.60)   - Real Property > Tenant (Residential) (1.30)  Follow-up Questions: Q1: Did you sign a lease or rental agreement for the property?   (open-ended) Q2: What was the total amount you paid to move in?   (open-ended) Q3: What problems did you find when you moved in?   • Flooded basement   • Damaged walls   • Water damage in closet   • Grow operation equipment left in shop area   • Other  <!-- RAW_JSON:{"labels": [{"label": "Real Property > Landlord Residential", "confidence": 1.6, "id": null}, {"label": "Real Property > Tenant (Residential)", "confidence": 1.3029772740716354, "id": null}], "follow_up_questions": [{"question": "Did you sign a lease or rental agreement for the property?", "format": "yesno", "options": null}, {"ques

---

### Sample 16 — other

Prompt: My competitor's restaurant keeps trying to steal my food recipe.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 3/7 texts: T1 (grade 8.59 > 7.9); T5 (grade 7.98 > 7.9); T7 (grade 8.50 > 7.9). All grades: T1: DC=8.59, FKGL=5.99; T2: DC=6.57, FKGL=12.43; T3: DC=6.57, FKGL=14.28; T4: DC=5.71, FKGL=12.30; T5: DC=7.98, FKGL=11.13; T6: DC=3.93, FKGL=8.38; T7: DC=8.50, FKGL=9.05

Model relevance: pass=True, score=1
Reason: The single follow-up question directly targets the main legal issue related to a recipe/brand theft by a competitor and offers distinct, relevant options (trade secret protection, stopping use, broader protection, etc.). This aligns with classifying the user’s problem and guiding the next steps.

Model jargon: pass=False, score=0
Reason: The Q1 options include legal terms not echoed or glossed in plain language (e.g., trade secret, confidential recipe, trademarks, copyrights). A typical user may not understand these terms. Reword using plain terms or add gloss/echo terms: e.g., 'Protecting my recipe as a secret, stopping others from using it, protecting my brand name or logo, defending against false claims'.

Overall failure reason: The Q1 options include legal terms not echoed or glossed in plain language (e.g., trade secret, confidential recipe, trademarks, copyrights). A typical user may not understand these terms. Reword using plain terms or add gloss/echo terms: e.g., 'Protecting my recipe as a secret, stopping others from using it, protecting my brand name or logo, defending against false claims'.

Follow-ups (truncated): Classification:   - Intellectual Property > Trademark/Copyright (1.60)   - Intellectual Property > Other (0.90)  Follow-up Questions: Q1: What is the main legal issue you need help with about your recipe or brand?   • Protecting a trade secret or confidential recipe   • Protecting a recipe or restaurant name/logo   • Defending against false statements or damage to reputation by a competitor   • Getting protection (trademarks or copyrights) for my recipe   • Stopping others from using my recipe   • Taking legal action for using my recipe  <!-- RAW_JSON:{"labels": [{"label": "Intellectual Property > Trademark/Copyright", "confidence": 1.6, "id": null}, {"label": "Intellectual Property > Other", "confidence": 0.9, "id": null}], "follow_up_questions": [{"question": "What is the main legal issu

---

