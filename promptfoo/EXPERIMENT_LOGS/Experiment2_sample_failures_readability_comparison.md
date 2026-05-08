# Experiment 2 — Sample failures — Readability vs Model-graded Rubric

Total failures: 177

Dale-only failures: 135
Other failures: 42

## Samples (first 8 dale-only, then 8 other failures)

### Sample 1 — dale-only

Prompt: I was injured at work on 5/14/23. Was on worker's compensation for about 6 months. Broke my hip and l4 & l5 on a slip and fall at Fred Meyer's distribution center while working in the freezer. Wondering what my options are for my personal injury.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 3/11 texts: T1 (grade 9.95 > 7.9); T2 (grade 8.59 > 7.9); T9 (grade 10.20 > 7.9). All grades: T1: DC=9.95, FKGL=2.28; T2: DC=8.59, FKGL=11.50; T3: DC=7.78, FKGL=12.52; T4: DC=3.74, FKGL=2.89; T5: DC=5.46, FKGL=4.20; T6: DC=3.74, FKGL=8.79; T7: DC=6.57, FKGL=2.31; T8: DC=5.46, FKGL=11.78; T9: DC=10.20, FKGL=2.88; T10: DC=3.69, FKGL=-3.40; T11: DC=3.74, FKGL=-3.01

Model relevance: pass=True, score=1
Reason: All three questions are relevant: Q1 clarifies whether the user seeks a civil personal injury claim in addition to workers' comp, Q2 determines whether the issue is, or includes, treatment at work, and Q3 checks if a workers' comp claim has already been filed or related actions. No repetition or unnecessary items.

Model jargon: pass=True, score=1
Reason: All terms are plain language or explicitly glossed/echoed from the user's wording: 'personal injury' echoed; 'workers' compensation' concept is reflected as 'workers' comp' in the options; the rest uses simple language. No unexplained jargon.

Overall failure reason: 1

Follow-ups (truncated): Classification: - General Litigation > Personal Injury (3.38) - Workers' Comp > State (2.50) Follow-up Questions: Q1: What is your main legal issue right now? • Civil personal injury case against an employer or third party (in addition to workers' comp) • Workers' compensation claim only • Something else Q2: Do you need help with a work injury or how you’re treated at work? • Work injury • Problem with how I’m treated at work Q3: Have you started a workers' compensation claim or talked to the workers' compensation board/agency? • Yes, claim filed or contacted • No • Not sure <!-- RAW_JSON:{"labels": [{"label": "General Litigation > Personal Injury", "confidence": 3.3799219262014613, "id": null}, {"label": "Workers' Comp > State", "confidence": 2.5, "id": null}], "follow_up_questions": [{"question": "What is your main legal issue right now?", "format": "radio", "options": ["Civil personal injury case against an employer or third party (in addition to workers' comp)", "Workers' compensation claim only", "Something else"]}, {"question": "Do you need help with a work injury or how you\u2019re treated at work?", "format": "radio", "options": ["Work injury", "Problem with how I\u2019m...

---

### Sample 2 — dale-only

Prompt: I need to speak to someone about a potential Workman's Comp claim. I have tendonitis in my right hand due to small-scale manufacturing. This occurred under the employment of Company C. C has since sold all equipment and turned over all leases to Company H and is also franchising the brand to Company H, but Company C is no longer my employer. I am now in the employ of Company H. Technically, I'm guessing C is the party the claim would attach to, but I am unsure of how to proceed and I do not want to fill out surgical paperwork until I have a better understanding of how to proceed. I am in significant pain and this is starting to limit my ability to participate in certain aspects of my job

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 1/9 texts: T6 (grade 11.63 > 7.9). All grades: T1: DC=5.62, FKGL=4.79; T2: DC=7.78, FKGL=9.96; T3: DC=7.78, FKGL=9.96; T4: DC=7.04, FKGL=7.60; T5: DC=6.49, FKGL=5.21; T6: DC=11.63, FKGL=8.79; T7: DC=6.57, FKGL=2.31; T8: DC=3.69, FKGL=-3.40; T9: DC=7.05, FKGL=9.08

Model relevance: pass=True, score=1
Reason: All three questions are relevant to classify the user's workers' compensation issue and determine the correct party and insurer, without requesting information already provided.

Model jargon: pass=True, score=0.5
Reason: Q1 uses 'case rooted', which is not plain language and may confuse; while Q2 and Q3 are clear, the term 'workers' compensation' is not an exact echo of the original 'Workman's Comp' and is not glossed or explained, making the language partially non-echoed/jargony.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Workers' Comp > State (2.50) - Workers' Comp > Employers (1.60) Follow-up Questions: Q1: Where did the injury happen and where is your case rooted? • Injury happened at Company C • Injury happened at Company H • Injury happened at both places Q2: Are you looking for help with a work injury or how you’re treated at work? • Work injury • Problem with how I'm treated at work • Both Q3: Do you know if your employer still has workers' compensation insurance? (open-ended) <!-- RAW_JSON:{"labels": [{"label": "Workers' Comp > State", "confidence": 2.5, "id": null}, {"label": "Workers' Comp > Employers", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Where did the injury happen and where is your case rooted?", "format": "radio", "options": ["Injury happened at Company C", "Injury happened at Company H", "Injury happened at both places"]}, {"question": "Are you looking for help with a work injury or how you\u2019re treated at work?", "format": "radio", "options": ["Work injury", "Problem with how I'm treated at work", "Both"]}, {"question": "Do you know if your employer still has workers' compensation insurance?", "format": "yesno", "options": nul...

---

### Sample 3 — dale-only

Prompt: Amazon PDX9 Worker's Compensation injury, I have been injured 3 times by this company and is now effecting my life outside of work. Daily tasks and enjoyment is becoming more difficult due to my right wrist.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 1/3 texts: T2 (grade 9.05 > 7.9). All grades: T1: DC=7.16, FKGL=6.73; T2: DC=9.05, FKGL=5.25; T3: DC=6.57, FKGL=2.31

Model relevance: pass=True, score=1
Reason: The question directly helps classify the user's legal issue (workers' comp claim vs workplace treatment problem) without asking for unnecessary details.

Model jargon: pass=True, score=1
Reason: All terms are in plain language with no unexplained legal jargon. The options use simple phrasing that reflects the user’s situation, and there are no terms requiring echo/gloss clarification.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Workers' Comp > State (2.50) - Workers' Comp > Employers (1.60) Follow-up Questions: Q1: Are you looking for help with a work injury claim, or a problem with how you're treated at work? • Work injury claim • Problem with how I'm treated at work <!-- RAW_JSON:{"labels": [{"label": "Workers' Comp > State", "confidence": 2.5, "id": null}, {"label": "Workers' Comp > Employers", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Are you looking for help with a work injury claim, or a problem with how you're treated at work?", "format": "radio", "options": ["Work injury claim", "Problem with how I'm treated at work"]}], "label": "Workers' Comp > State", "confidence": 2.5, "question": "Are you looking for help with a work injury claim, or a problem with how you're treated at work?", "format": "radio", "options": ["Work injury claim", "Problem with how I'm treated at work"]} -->

---

### Sample 4 — dale-only

Prompt: Worker's compensation, worker's rights, help protecting myself in my current workplace.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 2/3 texts: T2 (grade 11.63 > 7.9); T3 (grade 10.20 > 7.9). All grades: T1: DC=7.27, FKGL=6.51; T2: DC=11.63, FKGL=8.79; T3: DC=10.20, FKGL=2.88

Model relevance: pass=True, score=1
Reason: The question helps classify whether the user's issue is a work injury (likely implicating workers' compensation) or a problem with how they are treated at work (workplace rights/protections). Both are relevant to the stated goals, and the options are distinct and do not repeat information.

Model jargon: pass=True, score=1
Reason: Q1 uses plain, accessible language with no unexplained legal jargon. Terms are common ("work injury", "treatment at work") and the sentence is simple in structure.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Labor & Employment > General - Employee (2.50) - Workers' Comp > State (1.70) Follow-up Questions: Q1: Are you looking for help with a work injury, or a problem with how you're treated at work? • Work injury • Problem with treatment at work <!-- RAW_JSON:{"labels": [{"label": "Labor & Employment > General - Employee", "confidence": 2.5, "id": null}, {"label": "Workers' Comp > State", "confidence": 1.7000000000000002, "id": null}], "follow_up_questions": [{"question": "Are you looking for help with a work injury, or a problem with how you're treated at work?", "format": "radio", "options": ["Work injury", "Problem with treatment at work"]}], "label": "Labor & Employment > General - Employee", "confidence": 2.5, "question": "Are you looking for help with a work injury, or a problem with how you're treated at work?", "format": "radio", "options": ["Work injury", "Problem with treatment at work"]} -->

---

### Sample 5 — dale-only

Prompt: I just have questions. Need some advice about child support payments and medical insurance. My daughter's dad pays child support and he is court ordered to pay her medical insurance. The medical insurance is giving me problems. I can't afford the deductibles. I can't afford for payments for monthly visits for anything that she needs to have done. He does pay child support. It was remodified I believe in 2021 and he is still paying the minimum amount. They told him he could pay when COVID hit. He still isn't paying the original amount. I did talk to child support. He lives in Montana. He did not tell child support or anybody that he moved. He is remarried now. I do have questions. There are other things I do have questions about pertaining this

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 2/9 texts: T6 (grade 9.05 > 7.9); T7 (grade 11.73 > 7.9). All grades: T1: DC=5.41, FKGL=8.39; T2: DC=3.79, FKGL=5.25; T3: DC=3.79, FKGL=17.05; T4: DC=3.69, FKGL=-3.40; T5: DC=5.41, FKGL=10.56; T6: DC=9.05, FKGL=9.18; T7: DC=11.73, FKGL=9.57; T8: DC=3.74, FKGL=-3.01; T9: DC=4.23, FKGL=6.73

Model relevance: pass=True, score=1
Reason: All three questions directly target classifying the user’s issue: whether the problem concerns child support vs medical insurance, whether to modify or enforce the order, and whether the order changed since 2021. They are specific and non-redundant.

Model jargon: pass=True, score=0.5
Reason: Mostly plain-language questions that echo user terms. Minor issue: Q1 uses 'medical insurance payments' instead of the exact term 'medical insurance' from the original query; other terms like 'child support', 'order', and 'modify/enforce' align with user language.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Family Law > Child Support/Modification (3.00) - Family Law > Other (1.33) Follow-up Questions: Q1: What is the main problem you need help with: child support payments, medical insurance payments, or both? • Child support payments • Medical insurance payments • Both Q2: Are you trying to change the child support/medical insurance order, or just enforce the current order? • Modify the order • Enforce the existing order • Not sure Q3: Did the court order for child support or medical insurance change since 2021? (open-ended) <!-- RAW_JSON:{"labels": [{"label": "Family Law > Child Support/Modification", "confidence": 3.0, "id": null}, {"label": "Family Law > Other", "confidence": 1.3250002723326488, "id": null}], "follow_up_questions": [{"question": "What is the main problem you need help with: child support payments, medical insurance payments, or both?", "format": "radio", "options": ["Child support payments", "Medical insurance payments", "Both"]}, {"question": " Are you trying to change the child support/medical insurance order, or just enforce the current order?", "format": "radio", "options": ["Modify the order", "Enforce the existing order", "Not sure"]}, {"...

---

### Sample 6 — dale-only

Prompt: I am looking for help with my 8 month old son. I have a DV case with my wife we are still married but we separated. she cant have custody of him due to her untreated mental condition. I am not on the birth certificate.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 3/8 texts: T1 (grade 9.95 > 7.9); T2 (grade 13.01 > 7.9); T3 (grade 9.05 > 7.9). All grades: T1: DC=9.95, FKGL=2.28; T2: DC=13.01, FKGL=12.43; T3: DC=9.05, FKGL=13.11; T4: DC=3.74, FKGL=8.79; T5: DC=6.57, FKGL=10.35; T6: DC=3.69, FKGL=8.40; T7: DC=5.50, FKGL=10.10; T8: DC=6.40, FKGL=10.48

Model relevance: pass=True, score=1
Reason: All three questions are directly relevant to classifying the user's legal issue (domestic violence, custody, and paternity) and do not request unnecessary details; they help determine scope of relief and next steps.

Model jargon: pass=True, score=1
Reason: All terms are either echoed from the user's wording or accompanied by plain-language glosses (e.g., paternity = legal fatherhood; guardianship = who makes decisions for the child). Sentences are clear and free of unexplained jargon.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Family Law > Child Custody/Visitation (3.00) - Family Law > Domestic Violence (1.60) Follow-up Questions: Q1: What is your main legal issue right now? • Establish paternity (legal fatherhood) for my child • Domestic violence case • Child custody • Both domestic violence and child custody • Other Q2: Are you currently pursuing custody for your son or asking for a custody ruling? (open-ended) Q3: Do you already have a court order about custody or guardianship (who makes decisions for the child)? (open-ended) <!-- RAW_JSON:{"labels": [{"label": "Family Law > Child Custody/Visitation", "confidence": 3.0, "id": null}, {"label": "Family Law > Domestic Violence", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "What is your main legal issue right now?", "format": "radio", "options": ["Establish paternity (legal fatherhood) for my child", "Domestic violence case", "Child custody", "Both domestic violence and child custody", "Other"]}, {"question": "Are you currently pursuing custody for your son or asking for a custody ruling?", "format": "yesno", "options": null}, {"question": "Do you already have a court order about custody or guardianship (who...

---

### Sample 7 — dale-only

Prompt: on SSDI now for 10+ years. I can no-longer live on the 1,300.00/month. I am both afraid of loosing my check and staying on it. I recently found out I can attempt part-time work/self employment... but run loosing my check; while I am asked to re-apply? Can I change SSDI into regular SS now that I am 62?

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 4/6 texts: T1 (grade 11.10 > 7.9); T2 (grade 16.00 > 7.9); T3 (grade 11.73 > 7.9); T6 (grade 9.37 > 7.9). All grades: T1: DC=11.10, FKGL=18.53; T2: DC=16.00, FKGL=24.12; T3: DC=11.73, FKGL=18.42; T4: DC=3.74, FKGL=-2.62; T5: DC=7.00, FKGL=10.45; T6: DC=9.37, FKGL=14.51

Model relevance: pass=True, score=1
Reason: The three questions directly address the user’s stated issues: (1) whether they are on SSDI or SSI (which affects work and eligibility rules), (2) their concern about losing benefits if they work part-time or start self-employment, and (3) whether they can switch from SSDI to regular Social Security retirement benefits at age 62. All are relevant and help classify and tailor potential legal guidance; no question is generic or unnecessary.

Model jargon: pass=True, score=1
Reason: All three questions use plain, accessible language with no unexplained jargon. The terms SSDI/SSI are echoed or glossed appropriately; Q2 and Q3 are clear and user-friendly.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Administrative Law > SSD (2.50) - Administrative Law > Social Security/SSI (2.10) Follow-up Questions: Q1: Are you asking about Social Security Disability Insurance (SSDI) or Supplemental Security Income (SSI)? • Social Security Disability Insurance (SSDI) • Supplemental Security Income (SSI) • I'm not sure Q2: Are you concerned about losing your disability benefits if you try to work part-time or start your own business? (open-ended) Q3: Are you asking if you can switch from disability benefits to regular Social Security retirement benefits now that you are 62? (open-ended) <!-- RAW_JSON:{"labels": [{"label": "Administrative Law > SSD", "confidence": 2.5, "id": null}, {"label": "Administrative Law > Social Security/SSI", "confidence": 2.1, "id": null}], "follow_up_questions": [{"question": "Are you asking about Social Security Disability Insurance (SSDI) or Supplemental Security Income (SSI)?", "format": "radio", "options": ["Social Security Disability Insurance (SSDI)", "Supplemental Security Income (SSI)", "I'm not sure"]}, {"question": "Are you concerned about losing your disability benefits if you try to work part-time or start your own business?", "format...

---

### Sample 8 — dale-only

Prompt: Major car accident - DUII

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 3/12 texts: T2 (grade 9.05 > 7.9); T3 (grade 14.31 > 7.9); T10 (grade 16.00 > 7.9). All grades: T1: DC=7.54, FKGL=7.70; T2: DC=9.05, FKGL=5.25; T3: DC=14.31, FKGL=13.11; T4: DC=3.69, FKGL=-3.40; T5: DC=5.07, FKGL=3.86; T6: DC=3.83, FKGL=0.72; T7: DC=6.57, FKGL=5.24; T8: DC=3.69, FKGL=8.40; T9: DC=7.59, FKGL=8.90; T10: DC=16.00, FKGL=20.20; T11: DC=3.79, FKGL=13.11; T12: DC=3.74, FKGL=-3.01

Model relevance: pass=True, score=1
Reason: All three questions directly aid classifying the user's legal issue (criminal DUII vs. personal injury claim, the user's role in the crash, and whether there were injuries or only property damage).

Model jargon: pass=True, score=1
Reason: All questions use plain language. Legal terms are echoed (DUII) or include a gloss in parentheses (e.g., 'party to the crash' with examples). Score: 1.

Overall failure reason: 1

Follow-ups (truncated): Classification: - General Litigation > Personal Injury (3.55) - Criminal Law > DUII/DWS (3.00) Follow-up Questions: Q1: Are you dealing with a DUII criminal case, a personal injury claim from the crash, or both? • DUII criminal case • Personal injury claim • Both Q2: Were you the driver or a party to the crash (e.g., injured party, other driver)? • You were the driver • You were injured party/other driver • Other Q3: Did the crash involve injuries or property damage only? • Injuries • Property damage only • Not sure <!-- RAW_JSON:{"labels": [{"label": "General Litigation > Personal Injury", "confidence": 3.5474717467862376, "id": null}, {"label": "Criminal Law > DUII/DWS", "confidence": 3.0, "id": null}], "follow_up_questions": [{"question": "Are you dealing with a DUII criminal case, a personal injury claim from the crash, or both?", "format": "radio", "options": ["DUII criminal case", "Personal injury claim", "Both"]}, {"question": "Were you the driver or a party to the crash (e.g., injured party, other driver)?", "format": "radio", "options": ["You were the driver", "You were injured party/other driver", "Other"]}, {"question": "Did the crash involve injuries or property dama...

---

### Sample 9 — other

Prompt: Immigration related matter, I have an appointment for a green card hearing and I recently discovered that I have some problems that can negatively affect the application.

Dale-Chall: pass=True, score=1
Reason: No follow-up questions generated (questions are optional)

Model relevance: pass=False, score=0
Reason: The output claims no follow-up questions are needed, but the user's brief description does not provide enough information to classify the immigration issue. To accurately classify and guide intake, follow-up questions are needed about the specific problems, type of green card application, current status, and potential consequences.

Model jargon: pass=True, score=1
Reason: No follow-up questions needed (valid outcome)

Overall failure reason: 1

Follow-ups (truncated): Classification: - International Law > General Immigration/Visas (2.50) - General Litigation > Health Law/HIPAA (0.51) (No follow-up questions) <!-- RAW_JSON:{"labels": [{"label": "International Law > General Immigration/Visas", "confidence": 2.5, "id": null}, {"label": "General Litigation > Health Law/HIPAA", "confidence": 0.5101717251336083, "id": null}], "follow_up_questions": [], "label": "International Law > General Immigration/Visas", "confidence": 2.5} -->

---

### Sample 10 — other

Prompt: Please I need a lawyer to help me adjust my immigration status, I currently have student visa and want to adjust my status for permanent resident from marriage. Thanks

Dale-Chall: pass=True, score=1
Reason: All 4 texts meet readability criteria (DC ≤ 7.9). Grades: T1: DC=3.83, FKGL=6.22; T2: DC=3.65, FKGL=8.79; T3: DC=3.93, FKGL=10.35; T4: DC=3.74, FKGL=2.89

Model relevance: pass=True, score=1
Reason: Q1 directly informs eligibility for marriage-based adjustment of status by asking about the spouse's citizenship/LPR status and whether the user is married; it helps classify the user's problem without unnecessary information.

Model jargon: pass=False, score=0
Reason: The term 'U.S. citizen' is not echoed or glossed (while 'lawful permanent resident' is glossed as 'green card holder'). The glossary rule isn't satisfied for all terms, so this fails the rubric.

Overall failure reason: 1

Follow-ups (truncated): Classification: - International Law > General Immigration/Visas (2.50) - International Law > Gen. Immigration/Visas (0.89) Follow-up Questions: Q1: Are you married to a U.S. citizen or a lawful permanent resident (green card holder)? • U.S. citizen • Lawful permanent resident (green card holder) • Not married <!-- RAW_JSON:{"labels": [{"label": "International Law > General Immigration/Visas", "confidence": 2.5, "id": null}, {"label": "International Law > Gen. Immigration/Visas", "confidence": 0.8868234366108898, "id": null}], "follow_up_questions": [{"question": "Are you married to a U.S. citizen or a lawful permanent resident (green card holder)?", "format": "radio", "options": ["U.S. citizen", "Lawful permanent resident (green card holder)", "Not married"]}], "label": "International Law > General Immigration/Visas", "confidence": 2.5, "question": "Are you married to a U.S. citizen or a lawful permanent resident (green card holder)?", "format": "radio", "options": ["U.S. citizen", "Lawful permanent resident (green card holder)", "Not married"]} -->

---

### Sample 11 — other

Prompt: I am looking for a lawyer to help me get on my sons birth certificate ,also full custody and establishing paternity with my son. I would also like to mention my wife is in need of help due to her untreated mental condition so i will need help from a judge and a court order to get her help in the Hospital where she is currently at.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 2/7 texts: T5 (grade 8.23 > 7.9); T6 (grade 14.46 > 7.9). All grades: T1: DC=4.63, FKGL=9.08; T2: DC=3.88, FKGL=5.24; T3: DC=3.88, FKGL=5.24; T4: DC=3.98, FKGL=2.31; T5: DC=8.23, FKGL=15.33; T6: DC=14.46, FKGL=12.32; T7: DC=6.24, FKGL=4.00

Model relevance: pass=False, score=0
Reason: Q2 repeats information the user already provided (they say 'my wife'); redundant questions violate the instruction that questions should not ask to repeat information. While Q1 and Q3 are relevant, the set is not entirely compliant.

Model jargon: pass=True, score=1
Reason: Questions are in plain language and do not introduce unexplained legal jargon. Guardianship is glossed as a plain-English term in parentheses, and other terms like birth certificate and court order are straightforward.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Family Law > Paternity (3.00) - Family Law > Child Custody/Visitation (3.00) Follow-up Questions: Q1: Are you looking for help with your son's birth certificate, or are you looking to change a name on a birth certificate? • Help with son's birth certificate • Change name on birth certificate Q2: Are you married to your son's mother? (open-ended) Q3: Are you trying to get legal control (guardianship) over your wife's medical decisions, or are you trying to get a court order for her to receive treatment for her mental health condition? • Legal control over wife's medical decisions • Court order for wife to receive treatment <!-- RAW_JSON:{"labels": [{"label": "Family Law > Paternity", "confidence": 3.0, "id": null}, {"label": "Family Law > Child Custody/Visitation", "confidence": 3.0, "id": null}], "follow_up_questions": [{"question": "Are you looking for help with your son's birth certificate, or are you looking to change a name on a birth certificate?", "format": "radio", "options": ["Help with son's birth certificate", "Change name on birth certificate"]}, {"question": "Are you married to your son's mother?", "format": "yesno", "options": null}, {"question": "...

---

### Sample 12 — other

Prompt: I am trying to divorce my husband, after he committed infidelity online, I took screenshots, and they are saved to my phone. He doesn't support me as a husband, always stressing me out. There is no more love, trust and we have a daughter she is 3 years old. We also have property together as a home. But when I was pregnant with my daughter he was never there, until the day she was born. And now that I live still in the house, he been so cold taking screenshots from my conversations I have with friends. This is just a toxic relationship.

Dale-Chall: pass=True, score=1
Reason: All 5 texts meet readability criteria (DC ≤ 7.9). Grades: T1: DC=5.45, FKGL=11.76; T2: DC=3.79, FKGL=5.25; T3: DC=3.83, FKGL=6.62; T4: DC=7.04, FKGL=7.60; T5: DC=3.83, FKGL=0.72

Model relevance: pass=True, score=1
Reason: Q1 is directly relevant to determining the user's legal needs (ending marriage, child custody, and support), covering distinct potential relief and not asking extraneous details.

Model jargon: pass=False, score=0
Reason: Not all terms are echoed or glossed. 'Custody' and 'financial support' are legal terms not directly echoed or explained in the original message, which could confuse a typical user.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Family Law > General (Divorce/Separation etc.) (2.50) - Family Law > Child Custody/Visitation (2.50) Follow-up Questions: Q1: Are you looking for help with ending your marriage, deciding on custody for your daughter, or getting financial support from your husband? • Ending my marriage • Custody for my daughter • Financial support from my husband • All of the above <!-- RAW_JSON:{"labels": [{"label": "Family Law > General (Divorce/Separation etc.)", "confidence": 2.5, "id": null}, {"label": "Family Law > Child Custody/Visitation", "confidence": 2.5, "id": null}], "follow_up_questions": [{"question": "Are you looking for help with ending your marriage, deciding on custody for your daughter, or getting financial support from your husband?", "format": "checkbox", "options": ["Ending my marriage", "Custody for my daughter", "Financial support from my husband", "All of the above"]}], "label": "Family Law > General (Divorce/Separation etc.)", "confidence": 2.5, "question": "Are you looking for help with ending your marriage, deciding on custody for your daughter, or getting financial support from your husband?", "format": "checkbox", "options": ["Ending my marriage",...

---

### Sample 13 — other

Prompt: Denied SSD, FILED FOR SSI BY MYSELF, DENIED BUT A PLETHORA OF OF MEDICAL RECORDS, IMAGING AND AN M.D. DETERMINATION OF ""Disabled, cannot perform gainful employment"" with 5 very detailed pages was completely overlooked & was included with my return paperwork. Now I am looking at major back surgery, etc...... and a well known ssi/ssd lawyer refused my case for past drug abuse over 2 years ago!!!! Help

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 1/9 texts: T1 (grade 9.35 > 7.9). All grades: T1: DC=9.35, FKGL=3.65; T2: DC=3.69, FKGL=-3.40; T3: DC=3.69, FKGL=-3.40; T4: DC=3.74, FKGL=-2.62; T5: DC=3.98, FKGL=-1.06; T6: DC=3.69, FKGL=-3.40; T7: DC=3.69, FKGL=-3.40; T8: DC=3.69, FKGL=-3.40; T9: DC=3.98, FKGL=5.68

Model relevance: pass=False, score=0
Reason: Q2 asks about which benefits were filed for, but the user already stated they were denied SSD and filed for SSI. This makes Q2 redundant. Q1 and Q3 are relevant to classification.

Model jargon: pass=True, score=1
Reason: All questions use plain language; acronyms SSD/SSI are echoed from the user’s original query, and there is no unexplained legal jargon. The syntax is clear for a typical user.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Administrative Law > Social Security/SSI (2.10) - Administrative Law > SSD (1.60) Follow-up Questions: Q1: Did you appeal the denial of your SSD claim? • Yes • No • I'm not sure Q2: Did you file for SSI or SSD? • SSI • SSD • Both Q3: Have you already had the back surgery? (open-ended) <!-- RAW_JSON:{"labels": [{"label": "Administrative Law > Social Security/SSI", "confidence": 2.1, "id": null}, {"label": "Administrative Law > SSD", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Did you appeal the denial of your SSD claim?", "format": "radio", "options": ["Yes", "No", "I'm not sure"]}, {"question": "Did you file for SSI or SSD?", "format": "radio", "options": ["SSI", "SSD", "Both"]}, {"question": "Have you already had the back surgery?", "format": "yesno", "options": null}], "label": "Administrative Law > Social Security/SSI", "confidence": 2.1, "question": "Did you appeal the denial of your SSD claim?", "format": "radio", "options": ["Yes", "No", "I'm not sure"]} -->

---

### Sample 14 — other

Prompt: I was treated poorly when I was arrested.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 4/5 texts: T1 (grade 9.14 > 7.9); T2 (grade 13.36 > 7.9); T3 (grade 10.20 > 7.9); T5 (grade 9.20 > 7.9). All grades: T1: DC=9.14, FKGL=7.57; T2: DC=13.36, FKGL=8.38; T3: DC=10.20, FKGL=0.52; T4: DC=3.79, FKGL=-2.62; T5: DC=9.20, FKGL=0.63

Model relevance: pass=False, score=0
Reason: Q1 is relevant to determining next steps in a police-misconduct scenario, but Q2 (Were you found guilty of a crime?) does not aid in classifying or triaging the user's problem and is unnecessary for this intake. Not all questions are relevant.

Model jargon: pass=False, score=0
Reason: Q1 uses 'lawsuit' and 'police misconduct' which are legal terms not echoed from the user's input, and there is no gloss/plain-language explanation. This makes Q1 less accessible. Q2 is clear. Overall, not all terms meet the echo-or-gloss rule.

Overall failure reason: 1

Follow-ups (truncated): Classification: - General Litigation > Actions Against Police (2.50) - General Litigation > Civil Rights (0.90) Follow-up Questions: Q1: Do you want to pursue a lawsuit for police misconduct, or file a complaint only? • Pursue a lawsuit for police misconduct • File a complaint but not sue • Not sure yet Q2: Were you found guilty of a crime? (open-ended) <!-- RAW_JSON:{"labels": [{"label": "General Litigation > Actions Against Police", "confidence": 2.5, "id": null}, {"label": "General Litigation > Civil Rights", "confidence": 0.9, "id": null}], "follow_up_questions": [{"question": "Do you want to pursue a lawsuit for police misconduct, or file a complaint only?", "format": "radio", "options": ["Pursue a lawsuit for police misconduct", "File a complaint but not sue", "Not sure yet"]}, {"question": "Were you found guilty of a crime?", "format": "yesno", "options": null}], "label": "General Litigation > Actions Against Police", "confidence": 2.5, "question": "Do you want to pursue a lawsuit for police misconduct, or file a complaint only?", "format": "radio", "options": ["Pursue a lawsuit for police misconduct", "File a complaint but not sue", "Not sure yet"]} -->

---

### Sample 15 — other

Prompt: My competitor's restaurant keeps trying to steal my food recipe.

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 2/4 texts: T1 (grade 7.90 > 7.9); T3 (grade 9.05 > 7.9). All grades: T1: DC=7.90, FKGL=12.27; T2: DC=3.79, FKGL=6.62; T3: DC=9.05, FKGL=3.67; T4: DC=3.74, FKGL=-2.62

Model relevance: pass=True, score=1
Reason: The follow-up question is relevant to classify the user's legal issue; it asks whether the recipe is protected as a trade secret or as registered IP (trademark/copyright), which guides the appropriate legal category and next steps.

Model jargon: pass=False, score=0
Reason: Q1 uses legal terms 'trademark' and 'copyright' without echo from the user or an immediate gloss, making them unexplained jargon for a typical user. To meet the plain-language requirement, either echo the terms from the user or provide simple explanations (e.g., 'legal protections such as a trademark or copyright').

Overall failure reason: 1

Follow-ups (truncated): Classification: - Intellectual Property > Other (1.70) - Business and Corporate > Restaurants/OLCC (0.80) Follow-up Questions: Q1: Are you trying to protect a secret recipe, or is it something you have officially registered, like a trademark or copyright? • It's a secret recipe. • I have registered it. • I'm not sure. <!-- RAW_JSON:{"labels": [{"label": "Intellectual Property > Other", "confidence": 1.7000000000000002, "id": null}, {"label": "Business and Corporate > Restaurants/OLCC", "confidence": 0.8, "id": null}], "follow_up_questions": [{"question": "Are you trying to protect a secret recipe, or is it something you have officially registered, like a trademark or copyright?", "format": "radio", "options": ["It's a secret recipe.", "I have registered it.", "I'm not sure."]}], "label": "Intellectual Property > Other", "confidence": 1.7000000000000002, "question": "Are you trying to protect a secret recipe, or is it something you have officially registered, like a trademark or copyright?", "format": "radio", "options": ["It's a secret recipe.", "I have registered it.", "I'm not sure."]} -->

---

### Sample 16 — other

Prompt: I was incarcerated for ten months again for the same charges as last time. This has happened to me before. I got arrested because of a warrant for my arrest. It was the same warrant that I already received timed served for. I tried telling them but I know they didn't look into it.�

Dale-Chall: pass=False, score=0.5
Reason: Readability violations in 4/9 texts: T5 (grade 7.98 > 7.9); T6 (grade 15.68 > 7.9); T7 (grade 15.68 > 7.9); T8 (grade 11.63 > 7.9). All grades: T1: DC=5.41, FKGL=7.55; T2: DC=3.83, FKGL=-2.23; T3: DC=7.04, FKGL=6.42; T4: DC=3.69, FKGL=-3.40; T5: DC=7.98, FKGL=-0.67; T6: DC=15.68, FKGL=12.52; T7: DC=15.68, FKGL=9.57; T8: DC=11.63, FKGL=-2.62; T9: DC=6.01, FKGL=2.28

Model relevance: pass=False, score=0
Reason: Q3 asks about information the user already provided (time served for the same crime); this violates the guideline to avoid repeating provided details. Q1 and Q2 are relevant, but since one question is repetitive, the set is not fully compliant.

Model jargon: pass=True, score=0.5
Reason: Not all terms are echoed or glossed. 'Conviction', 'Felony', and 'Misdemeanor' are legal terms; since the user did not use these terms in their original message, there is no echo or gloss. The questions could be reworded to use plain language or include brief gloss.

Overall failure reason: 1

Follow-ups (truncated): Classification: - Criminal Law > Other (1.92) - Criminal Law > Post Conviction/Appeals (1.60) Follow-up Questions: Q1: Were you trying to get out of jail, or were you trying to get a past conviction overturned or changed? • Get out of jail • Overturn or change a past conviction • Both Q2: What type of crime were you charged with? • Misdemeanor (less serious crime) • Felony (more serious crime) • I don't know Q3: Did you already serve time for this crime? (open-ended) <!-- RAW_JSON:{"labels": [{"label": "Criminal Law > Other", "confidence": 1.91964127343016, "id": null}, {"label": "Criminal Law > Post Conviction/Appeals", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Were you trying to get out of jail, or were you trying to get a past conviction overturned or changed?", "format": "radio", "options": ["Get out of jail", "Overturn or change a past conviction", "Both"]}, {"question": "What type of crime were you charged with?", "format": "radio", "options": ["Misdemeanor (less serious crime)", "Felony (more serious crime)", "I don't know"]}, {"question": "Did you already serve time for this crime?", "format": "yesno", "options": null}], "label": "Criminal La...

---

