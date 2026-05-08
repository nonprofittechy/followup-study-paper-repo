# Experiment 1 — Non-Dale Failure Analysis (2026-01-24)

Total non-Dale failures: 114 (of 232 total failures)

## Top failure metrics and counts

- **followup_jargon_appropriate**: 102
- **followup_relevant**: 20
- **followup_sentence_length_ok**: 2

## Top reasons per metric

### followup_jargon_appropriate
- (1) Most terms are plain language; however Q2 uses 'Wrongful termination,' a legal term not echoed or glossed, which is a minor issue per the gloss rule.
- (1) The term 'lawful permanent resident' is not echoed from the user’s original query ('permanent resident') and has no gloss. This may be jargon for a typical user. Consider restating using 'permanent resident' (green card holder) or echo the original term.
- (1) Question D uses the term 'guardianship' which is a legal term not echoed or glossed in parentheses; it may be unclear to a typical user. All other terms are echoed or explained. Consider replacing or adding a plain-language gloss for guardianship.
- (1) Q2 uses the term 'co-pays' which was not echoed in the user’s original query; the other terms (child support, medical insurance, court order, deductibles) are echoed and use plain language. Overall, language is accessible with one minor jargon issue.
- (1) The question uses plain language and clear options. However, two terms (child custody and spousal support) are not echoed from the user's original wording; only 'divorce' is echoed. This is a minor issue.
- (1) Q1 uses 'SSA' and 'SSI' acronyms without gloss; the user did not use these terms, and there's no explanation. This is jargon that a typical user may not understand. The other questions are fine.

Sample cases:

Prompt: Worker's compensation, worker's rights, help protecting myself in my current workplace.
Followups: Classification:   - Workers' Comp > State (1.70)   - Labor & Employment > General - Employee (1.60)  Follow-up Questions: Q1: Are you looking for help with a work-related injury or illness, or general workplace issues like discrimination or unfair treatment?   • Work-related injury or illness   • General workplace issues   • Both Q2: What is the main issue you are facing at work?   • Discriminatio
Overall reason: Readability violations in 6/9 texts: T1 (grade 8.58 > 7.9); T2 (grade 10.20 > 7.9); T3 (grade 9.05 > 7.9); T6 (grade 16.00 > 7.9); T7 (grade 11.63 > 7.9); T8 (grade 11.63 > 7.9). All grades: T1: DC=8.58, FKGL=13.45; T2: DC=10.20, FKGL=12.52; T3: DC=9.05, FKGL=13.11; T4: DC=3.69, FKGL=-3.40; T5: DC=7.29, FKGL=2.47; T6: DC=16.00, FKGL=43.80; T7: DC=11.63, FKGL=20.59; T8: DC=11.63, FKGL=8.79; T9: DC=6.86, FKGL=8.76


Prompt: Please I need a lawyer to help me adjust my immigration status, I currently have student visa and want to adjust my status for permanent resident from marriage. Thanks
Followups: Classification:   - International Law > General Immigration/Visas (2.50)   - International Law > Gen. Immigration/Visas (0.89)  Follow-up Questions: Q1: Are you married to a U.S. citizen or a lawful permanent resident?   • Yes, married to a U.S. citizen   • Yes, married to a lawful permanent resident   • No, not married to a U.S. citizen or lawful permanent resident  <!-- RAW_JSON:{"labels": [{"la
Overall reason: The term 'lawful permanent resident' is not echoed from the user’s original query ('permanent resident') and has no gloss. This may be jargon for a typical user. Consider restating using 'permanent resident' (green card holder) or echo the original term.


Prompt: I am looking for a lawyer to help me get on my sons birth certificate ,also full custody and establishing paternity with my son. I would also like to mention my wife is in need of help due to her untreated mental condition so i will need help from a judge and a court order to get her help in the Hospital where she is currently at.
Followups: Classification:   - Family Law > Child Custody/Visitation (3.00)   - Family Law > Paternity (3.00)  Follow-up Questions: Q1: What is your main legal problem right now?   • Custody or paternity for a child   • A court order for medical treatment or hospitalization   • Protection or safety (domestic violence, protective order)   • Mental health care or guardianship for a spouse   • Other Q2: Do you 
Overall reason: Question D uses the term 'guardianship' which is a legal term not echoed or glossed in parentheses; it may be unclear to a typical user. All other terms are echoed or explained. Consider replacing or adding a plain-language gloss for guardianship.


Prompt: I just have questions. Need some advice about child support payments and medical insurance. My daughter's dad pays child support and he is court ordered to pay her medical insurance. The medical insurance is giving me problems. I can't afford the deductibles. I can't afford for payments for monthly visits for anything that she needs to have done. He does pay child support. It was remodified I beli
Followups: Classification:   - Family Law > Child Support/Modification (3.00)   - Family Law > Other (1.33)  Follow-up Questions: Q1: What is the main problem you need help with related to child support and benefits?   • Change the child support amount   • Enforce the current child support order   • Medical insurance coverage issues   • Both child support and medical insurance   • Other Q2: Is the medical in
Overall reason: Readability violations in 1/14 texts: T4 (grade 11.73 > 7.9). All grades: T1: DC=7.54, FKGL=6.78; T2: DC=3.88, FKGL=2.88; T3: DC=6.57, FKGL=6.42; T4: DC=11.73, FKGL=18.42; T5: DC=3.93, FKGL=8.38; T6: DC=3.69, FKGL=8.40; T7: DC=5.42, FKGL=9.21; T8: DC=3.69, FKGL=-3.40; T9: DC=3.69, FKGL=-3.40; T10: DC=3.74, FKGL=-3.01; T11: DC=4.43, FKGL=8.35; T12: DC=3.69, FKGL=-3.40; T13: DC=3.69, FKGL=-3.40; T14: DC=3.74, FKGL=-3.01


Prompt: I am trying to divorce my husband, after he committed infidelity online, I took screenshots, and they are saved to my phone. He doesn't support me as a husband, always stressing me out. There is no more love, trust and we have a daughter she is 3 years old. We also have property together as a home. But when I was pregnant with my daughter he was never there, until the day she was born. And now tha
Followups: Classification:   - Family Law > General (Divorce/Separation etc.) (2.50)   - Family Law > Child Custody/Visitation (1.60)  Follow-up Questions: Q1: Are you looking for help with a divorce, child custody, or spousal support?   • Divorce   • Child Custody   • Spousal Support   • All of the above  <!-- RAW_JSON:{"labels": [{"label": "Family Law > General (Divorce/Separation etc.)", "confidence": 2.5
Overall reason: Readability violations in 1/5 texts: T4 (grade 11.63 > 7.9). All grades: T1: DC=5.55, FKGL=6.73; T2: DC=3.69, FKGL=8.40; T3: DC=3.74, FKGL=8.79; T4: DC=11.63, FKGL=8.79; T5: DC=3.83, FKGL=0.72


Prompt: I am looking for a lawyer that specializes in social security benefits for children who are getting benefits through a parent on SSDI. I was told by multiple social security representatives that all money goes to the children and the custodial parent and that it doesn't matter what is in a divorce agreement. I need to know what I can do to protect my children's benefits with the divorce agreement 
Followups: Classification:   - Administrative Law > Social Security/SSI (3.00)   - Family Law > General (Divorce/Separation etc.) (0.90)  Follow-up Questions: Q1: What best describes your issue?   • SSA child benefits and divorce timing   • Divorce agreement affecting child backpay   • Looking for a lawyer to handle SSA/SSI child benefits Q2: What state or country are you in?   (open-ended) Q3: Are you tryin
Overall reason: Q1 uses 'SSA' and 'SSI' acronyms without gloss; the user did not use these terms, and there's no explanation. This is jargon that a typical user may not understand. The other questions are fine.


### followup_relevant
- (1) Q1 is relevant to custody/paternity and guardianship; Q2 asks about protective orders, which the user did not mention and is not needed to classify their primary legal issues.
- (1) Q1 is not a relevant follow-up question to the user's problem. It discusses classifier providers rather than clarifying or gathering information about the legal issue (alien stole my cat and wife). Therefore it fails the rubric.
- (1) The question about conviction status does not address being treated poorly during arrest and does not help classify the user’s problem.
- (1) Q3 repeats information the user already provided and does not add new information for classification; only Q1 and Q2 are relevant.
- (1) Q3 is largely redundant with Q1 and adds little new information; however all questions are still relevant to evaluating whether discrimination or unequal discipline occurred. Consider removing redundancy to tighten the intake.
- (1) Q3 repeats information the user already provided (unpaid rent from a tenant), making it redundant. All questions should avoid asking the user to repeat known details; thus not all questions are relevant.

Sample cases:

Prompt: I am looking for a lawyer to help me get on my sons birth certificate ,also full custody and establishing paternity with my son. I would also like to mention my wife is in need of help due to her untreated mental condition so i will need help from a judge and a court order to get her help in the Hospital where she is currently at.
Followups: Classification:   - Family Law > Child Custody/Visitation (3.00)   - Family Law > Paternity (3.00)  Follow-up Questions: Q1: What is your main legal problem right now?   • Custody or paternity for a child   • A court order for medical treatment or hospitalization   • Protection or safety (domestic violence, protective order)   • Mental health care or guardianship for a spouse   • Other Q2: Do you 
Overall reason: Question D uses the term 'guardianship' which is a legal term not echoed or glossed in parentheses; it may be unclear to a typical user. All other terms are echoed or explained. Consider replacing or adding a plain-language gloss for guardianship.


Prompt: An alien stole my cat and wife
Followups: Follow-up Questions: Q1: All classifier providers failed to return a response or no labels/questions were found.   (open-ended)  <!-- RAW_JSON:{"labels": [], "follow_up_questions": [{"question": "All classifier providers failed to return a response or no labels/questions were found.", "format": null, "options": null}], "question": "All classifier providers failed to return a response or no labels/
Overall reason: Q1 uses terms like 'classifier providers' and 'labels/questions' which are technical jargon not explained for a typical user. No echo or gloss; overall not in plain language.


Prompt: I was treated poorly when I was arrested.
Followups: Classification:   - General Litigation > Actions Against Police (2.50)   - General Litigation > Civil Rights (0.90)  Follow-up Questions: Q1: Were you convicted of a crime?   (open-ended)  <!-- RAW_JSON:{"labels": [{"label": "General Litigation > Actions Against Police", "confidence": 2.5, "id": null}, {"label": "General Litigation > Civil Rights", "confidence": 0.9, "id": null}], "follow_up_quest
Overall reason: The term 'convicted' is legal jargon not echoed or glossed in the user's original query ('I was treated poorly when I was arrested'). There is no plain-English gloss for 'convicted' in the question.


Prompt: I was driving and someone riding a bike hit me. I did not hit them. They are claiming that I hit them. I received a ticket for reckless driving, and I don't know if it is a criminal charge or a traffic ticket. The person who was riding the bike, is also suing me.
Followups: Classification:   - Criminal Law > Traffic Offenses (2.65)   - General Litigation > Personal Injury (2.50)  Follow-up Questions: Q1: What legal issue do you need help with most: a civil lawsuit, a criminal case, or both?   • Civil lawsuit   • Criminal case   • Both Q2: Are you currently represented by an attorney for this matter?   • Yes   • No/Not yet Q3: Did you cause the accident?   • Yes   • N
Overall reason: Some terms use legal jargon (civil lawsuit, criminal case, attorney) without echo or gloss. The user did not use these exact terms, nor are they explained in parentheses. Q3 is plain, but the overall set isn't fully plain.


Prompt: Another coworker wasn't fired when he did the same thing
Followups: Classification:   - Labor & Employment > Wrongful Discharge - Employee (2.50)   - Labor & Employment > Discrimination - Employee (1.70)  Follow-up Questions: Q1: Was your coworker treated differently because of a protected characteristic (like race, gender, age, disability, etc.)?   • Yes, protected characteristic, likely discrimination   • No, not about a protected characteristic   • Not sure Q2:
Overall reason: Readability violations in 2/9 texts: T1 (grade 8.22 > 7.9); T2 (grade 10.20 > 7.9). All grades: T1: DC=8.22, FKGL=17.20; T2: DC=10.20, FKGL=24.12; T3: DC=7.04, FKGL=12.32; T4: DC=3.74, FKGL=-3.01; T5: DC=6.40, FKGL=6.88; T6: DC=7.04, FKGL=5.24; T7: DC=3.79, FKGL=5.25; T8: DC=3.74, FKGL=-3.01; T9: DC=7.54, FKGL=12.29


Prompt: I have a judgement from a previous renter and have been garnishing her wages. It has been 90 days and I’m told I need to renew the garnishment. I need to know how to do this.
Followups: Classification:   - Debtor/Creditor > Judgment Collection (1.60)   - Debtor/Creditor > Collection/Harassment (0.90)  Follow-up Questions: Q1: Is this wage garnishment based on a court judgment you won?   • Yes   • No Q2: Do you want steps for renewing the wage garnishment in your state?   • Yes   • No Q3: Is the original issue about unpaid rent from a tenant?   • Yes   • No  <!-- RAW_JSON:{"labels
Overall reason: Q3 repeats information the user already provided (unpaid rent from a tenant), making it redundant. All questions should avoid asking the user to repeat known details; thus not all questions are relevant.


### followup_sentence_length_ok
- (1) Python score 0 is less than threshold 1: Sentence length violations in 1/2 questions: Q1: avg=34.0, max=34 (max avg: 32.0, max max: 45.0)
- (1) Python score 0 is less than threshold 1: Sentence length violations in 1/1 questions: Q1: avg=40.0, max=40 (max avg: 32.0, max max: 45.0)

Sample cases:

Prompt: Looking for a lawyer who primarily specializes in professional licensure for social workers (contracts, rules, and representation of civil and criminal issues) and if possible is educated in the psychedelic growth in the mental health space.
Followups: Classification:   - Administrative Law > Professional Licensing (3.00)   - Administrative Law > General (State) (0.80)  Follow-up Questions: Q1: Are you looking for a lawyer to help with issues related to your professional license as a social worker, or are you looking for help with a contract or representation for civil/criminal issues?   • Professional license issues   • Contracts   • Civil/crim
Overall reason: Q2 (employment vs. employer) is not necessary for classifying the user's problem; the relevant questions are about licensure vs contracts vs civil/criminal issues. Since not all questions are relevant, this fails the rubric.


Prompt: I need a consultation with an immigration lawyer. I’m on an F-1 visa on post-completion OPT which expires on 6/14. I got married recently and my spouse (US citizen) and I are filing a green card application. I have a pending grad school offer, and I’m about to initiate the adjustment of status process. My program is in another state and my partner and I would have to separate since that is the opt
Followups: Classification:   - International Law > General Immigration/Visas (2.50)   - International Law > Gen. Immigration/Visas (0.87)  Follow-up Questions: Q1: Are you looking for advice on how to proceed with your green card application while living in different states from your spouse, or are you more concerned about the impact of your expiring OPT on your ability to adjust status?   • Advice on green 
Overall reason: Python score 0 is less than threshold 1: Sentence length violations in 1/1 questions: Q1: avg=40.0, max=40 (max avg: 32.0, max max: 45.0)


CSV exported to `promptfoo/EXPERIMENT_LOGS/Experiment1_non_dale_failure_modes.csv`.
