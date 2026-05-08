# Experiment 2 — Flipped examples (fail → pass) samples

## Example 1
Prompt:
My mother died with no will, debts and has two properties in Astoria, OR,. I live in Washington and getting to Astoria is problematic . Things have been difficult over the the last few years as I have health issues. i need to settle her estate and do right by my brother and sister. The amount of the estate exceeds the probate limit and I need help.

Old followups:
Classification:
  - Wills & Trusts > Probate (3.53)
  - Wills & Trusts > General (Wills/Trusts/Estates) (1.60)

Follow-up Questions:
Q1: Are you the personal representative or executor named in your mother's will, or are you seeking to be appointed as such?
  • Yes, I am named in the will.
  • No, I am not named in the will, but I want to be appointed.
  • I am unsure.
Q2: Does your mother's estate have significant debts that need to be paid?
  • Yes, there are significant debts.
  • No, there are minimal or no debts.
  • I am unsure.

<!-- RAW_JSON:{"labels": [{"label": "Wills & Trusts > Probate", "confidence": 3.532349464356858, "id": null}, {"label": "Wills & Trusts > General (Wills/Trusts/Estates)", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Are you the personal representative or executor named in your mother's will, or are you seeking to be appointed as such?", "format": "radio", "options": ["Yes, I am named in the will.", "No, I am not named in the will, but I want to be appointed.", "I am unsure."]}, {"question": "Does your mother's estate have significant debts that need to be paid?", "format": "radio", "options": ["Yes, there are significant debts.", "No, there are minimal or no debts.", "I am unsure."]}], "label": "Wills & Trusts > Probate", "confidence": 3.532349464356858, "question": "Are you the personal representative or executor named in your mother's will, or are you seeking to be appointed as such?", "format": "radio", "options": ["Yes, I am named in the will.", "No, I am not named in the will, but I want to be appointed.", "I am unsure."]} -->

New followups:
Classification:
  - Wills & Trusts > Probate (3.53)
  - Wills & Trusts > General (Wills/Trusts/Estates) (1.60)

Follow-up Questions:
Q1: Are you looking to be the person who handles your mother's estate (the executor), or do you want someone else to do it?
  • I want to be the executor
  • I want someone else to be the executor
  • I'm not sure
Q2: Do you want to handle the legal process yourself, or do you want a lawyer to handle it for you?
  • I want to handle it myself
  • I want a lawyer to handle it for me
  • I'm not sure

<!-- RAW_JSON:{"labels": [{"label": "Wills & Trusts > Probate", "confidence": 3.532349464356858, "id": null}, {"label": "Wills & Trusts > General (Wills/Trusts/Estates)", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Are you looking to be the person who handles your mother's estate (the executor), or do you want someone else to do it?", "format": "radio", "options": ["I want to be the executor", "I want someone else to be the executor", "I'm not sure"]}, {"question": "Do you want to handle the legal process yourself, or do you want a lawyer to handle it for you?", "format": "radio", "options": ["I want to handle it myself", "I want a lawyer to handle it for me", "I'm not sure"]}], "label": "Wills & Trusts > Probate", "confidence": 3.532349464356858, "question": "Are you looking to be the person who handles your mother's estate (the executor), or do you want someone else to do it?", "format": "radio", "options": ["I want to be the executor", "I want someone else to be the executor", "I'm not sure"]} -->

## Example 2
Prompt:
Hi . We need to do end of life stuff, make a will, and figure out how to pass on property to the kids (appx value 650,000). We do not have IRA's or investments. I turn 70 this yr, Sean my husband of 41 yrs, turns 69. I have put this off for years, now its to figure it out. I am best reached by text on phone, tnks for reading this. Jeanne

Old followups:
Classification:
  - Wills & Trusts > General (Wills/Trusts/Estates) (2.50)
  - Wills & Trusts > Probate (1.60)

Follow-up Questions:
Q1: Do you want to create a will, a living trust, or both?
  • Will only
  • Living trust only
  • Both a will and a living trust
  • Unsure

<!-- RAW_JSON:{"labels": [{"label": "Wills & Trusts > General (Wills/Trusts/Estates)", "confidence": 2.5, "id": null}, {"label": "Wills & Trusts > Probate", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Do you want to create a will, a living trust, or both?", "format": "radio", "options": ["Will only", "Living trust only", "Both a will and a living trust", "Unsure"]}], "label": "Wills & Trusts > General (Wills/Trusts/Estates)", "confidence": 2.5, "question": "Do you want to create a will, a living trust, or both?", "format": "radio", "options": ["Will only", "Living trust only", "Both a will and a living trust", "Unsure"]} -->

New followups:
Classification:
  - Wills & Trusts > General (Wills/Trusts/Estates) (2.50)
  - Wills & Trusts > Probate (1.60)

(No follow-up questions)

<!-- RAW_JSON:{"labels": [{"label": "Wills & Trusts > General (Wills/Trusts/Estates)", "confidence": 2.5, "id": null}, {"label": "Wills & Trusts > Probate", "confidence": 1.6, "id": null}], "follow_up_questions": [], "label": "Wills & Trusts > General (Wills/Trusts/Estates)", "confidence": 2.5} -->

## Example 3
Prompt:
We bought our Hyundai Ioniq 5 2023 from Ron Tonkin Gladstone Hyundai late last August and this year the twelve volt battery has completely died, and the car has lost all electrical power and function.We've had to had it towed to the dealership. It is currently at the dealership for the third time, where it has been for more than a week. The car has spent, in total, almost 30 days in the service department while we have had a loaner. The dealership has replaced the battery at least once. As far as we know the service department cannot diagnose the problem and has only been able to repeat it once. We have never been given a reason for the repeated loss of power, even when the battery is fully charged. The dealership has not contacted us in almost a week and we have not been given an update on the status of the car. We are fed up, the car is unfixable and we would like to explore legal options under Oregon's Lemon Law, as it applies, even though we live in Vancouver.

Old followups:
Classification:
  - Consumer Law > Automobiles/RV's/Mobile Homes (1.60)
  - Consumer Law > General (1.38)

Follow-up Questions:
Q1: What is the main issue with your vehicle claim?
  • Vehicle warranty or Lemon Law claim
  • Other (please describe)
Q2: Which state’s Lemon Law are you pursuing: Oregon or Washington?
  • Oregon
  • Washington
  • Unsure
Q3: Have you talked in writing with the dealer or manufacturer about the lemon claim?
  • Yes
  • No

<!-- RAW_JSON:{"labels": [{"label": "Consumer Law > Automobiles/RV's/Mobile Homes", "confidence": 1.6, "id": null}, {"label": "Consumer Law > General", "confidence": 1.3761281831254504, "id": null}], "follow_up_questions": [{"question": "What is the main issue with your vehicle claim?", "format": "radio", "options": ["Vehicle warranty or Lemon Law claim", "Other (please describe)"]}, {"question": "Which state\u2019s Lemon Law are you pursuing: Oregon or Washington?", "format": "radio", "options": ["Oregon", "Washington", "Unsure"]}, {"question": "Have you talked in writing with the dealer or manufacturer about the lemon claim?", "format": "radio", "options": ["Yes", "No"]}], "label": "Consumer Law > Automobiles/RV's/Mobile Homes", "confidence": 1.6, "question": "What is the main issue with your vehicle claim?", "format": "radio", "options": ["Vehicle warranty or Lemon Law claim", "Other (please describe)"]} -->

New followups:
Classification:
  - Consumer Law > Automobiles/RV's/Mobile Homes (2.50)
  - Consumer Law > General (1.28)

Follow-up Questions:
Q1: Are you looking for help with a problem related to buying or leasing a vehicle that might be a 'lemon' (a vehicle with repeated problems)?
  (open-ended)

<!-- RAW_JSON:{"labels": [{"label": "Consumer Law > Automobiles/RV's/Mobile Homes", "confidence": 2.5, "id": null}, {"label": "Consumer Law > General", "confidence": 1.2761281831254503, "id": null}], "follow_up_questions": [{"question": "Are you looking for help with a problem related to buying or leasing a vehicle that might be a 'lemon' (a vehicle with repeated problems)?", "format": "yesno", "options": null}], "label": "Consumer Law > Automobiles/RV's/Mobile Homes", "confidence": 2.5, "question": "Are you looking for help with a problem related to buying or leasing a vehicle that might be a 'lemon' (a vehicle with repeated problems)?", "format": "yesno", "options": null} -->

## Example 4
Prompt:
A wedding planner used photos & video of our event to promote her business. My husband and I did not sign or consent to the photo release form included in our service contract. We do not want this business sharing any images from our private wedding. I would like help in sending a ""cease and desist"" letter.

Old followups:
Classification:
  - General Litigation > General Torts/Privacy (2.50)
  - General Litigation > Libel/Slander/Defamation (1.60)

Follow-up Questions:
Q1: Did the wedding planner use the photos and videos for advertising or other commercial purposes?
  • Yes, they used them for advertising or other commercial purposes.
  • No, they did not use them for advertising or other commercial purposes.
  • I am not sure.

<!-- RAW_JSON:{"labels": [{"label": "General Litigation > General Torts/Privacy", "confidence": 2.5, "id": null}, {"label": "General Litigation > Libel/Slander/Defamation", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Did the wedding planner use the photos and videos for advertising or other commercial purposes?", "format": "radio", "options": ["Yes, they used them for advertising or other commercial purposes.", "No, they did not use them for advertising or other commercial purposes.", "I am not sure."]}], "label": "General Litigation > General Torts/Privacy", "confidence": 2.5, "question": "Did the wedding planner use the photos and videos for advertising or other commercial purposes?", "format": "radio", "options": ["Yes, they used them for advertising or other commercial purposes.", "No, they did not use them for advertising or other commercial purposes.", "I am not sure."]} -->

New followups:
Classification:
  - General Litigation > General Torts/Privacy (2.50)
  - General Litigation > Libel/Slander/Defamation (1.60)

Follow-up Questions:
Q1: Did the wedding planner share these photos or videos anywhere other than her own business website or social media?
  • Yes
  • No

<!-- RAW_JSON:{"labels": [{"label": "General Litigation > General Torts/Privacy", "confidence": 2.5, "id": null}, {"label": "General Litigation > Libel/Slander/Defamation", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Did the wedding planner share these photos or videos anywhere other than her own business website or social media?", "format": "radio", "options": ["Yes", "No"]}], "label": "General Litigation > General Torts/Privacy", "confidence": 2.5, "question": "Did the wedding planner share these photos or videos anywhere other than her own business website or social media?", "format": "radio", "options": ["Yes", "No"]} -->

## Example 5
Prompt:
Been a sprint/tmobile customer for many years. Yesterday I was about to buy 2 phones. It was a process. When we were finished got home with 2 new phones. My fiance couldn't use the new phone as she could hardly see the screen. So we called tmobile customer service and the gentleman said they were going to refund the restocking fee. It was my account so we (2 of us) was on the phone with the gentleman & heard what he said. He stated he will put a note our files and we could just go to the nearest store and return the phone & get another phone. When we got to the store, the lady read the gentleman's notes and he stated that he told us we couldn't get the restocking fee waived, & that we understood. That was a lie.....I am now angry & they won't give us back the money for any transaction. I am very upset that TMOBILE is doing this to their customers and it needs to stop. I just want my $ back.

Old followups:
Classification:
  - Consumer Law > General (2.99)
  - Consumer Law > Automobiles/RV's/Mobile Homes (1.60)

Follow-up Questions:
Q1: Did you purchase the phones directly from T-Mobile or through a third-party retailer?
  • T-Mobile store
  • Third-party retailer
  • Online directly from T-Mobile
Q2: Are you seeking a refund for the phones themselves, or just the restocking fee?
  • Just the restocking fee
  • The phones and the restocking fee
  • Other

<!-- RAW_JSON:{"labels": [{"label": "Consumer Law > General", "confidence": 2.9925134159745213, "id": null}, {"label": "Consumer Law > Automobiles/RV's/Mobile Homes", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Did you purchase the phones directly from T-Mobile or through a third-party retailer?", "format": "radio", "options": ["T-Mobile store", "Third-party retailer", "Online directly from T-Mobile"]}, {"question": "Are you seeking a refund for the phones themselves, or just the restocking fee?", "format": "radio", "options": ["Just the restocking fee", "The phones and the restocking fee", "Other"]}], "label": "Consumer Law > General", "confidence": 2.9925134159745213, "question": "Did you purchase the phones directly from T-Mobile or through a third-party retailer?", "format": "radio", "options": ["T-Mobile store", "Third-party retailer", "Online directly from T-Mobile"]} -->

New followups:
Classification:
  - Consumer Law > General (2.99)
  - Consumer Law > Automobiles/RV's/Mobile Homes (1.60)

Follow-up Questions:
Q1: Are you trying to get a refund for the phones themselves, or just the restocking fee?
  • Just the restocking fee
  • The phones and the restocking fee
  • Other

<!-- RAW_JSON:{"labels": [{"label": "Consumer Law > General", "confidence": 2.9925134159745213, "id": null}, {"label": "Consumer Law > Automobiles/RV's/Mobile Homes", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Are you trying to get a refund for the phones themselves, or just the restocking fee?", "format": "radio", "options": ["Just the restocking fee", "The phones and the restocking fee", "Other"]}], "label": "Consumer Law > General", "confidence": 2.9925134159745213, "question": "Are you trying to get a refund for the phones themselves, or just the restocking fee?", "format": "radio", "options": ["Just the restocking fee", "The phones and the restocking fee", "Other"]} -->

## Example 6
Prompt:
I am looking for a lawyer that specializes in social security benefits for children who are getting benefits through a parent on SSDI. I was told by multiple social security representatives that all money goes to the children and the custodial parent and that it doesn't matter what is in a divorce agreement. I need to know what I can do to protect my children's benefits with the divorce agreement stating that their dad gets 50% of their backpay.

Old followups:
Classification:
  - Administrative Law > Social Security/SSI (3.00)
  - Family Law > Child Support/Modification (1.60)

Follow-up Questions:
Q1: Who currently receives the child's SSA benefits?
  • Custodial parent (guardian) receives benefits
  • Benefits go to child directly
  • Other
Q2: Should the use or allocation of backpay or benefits be restricted to the child’s needs only?
  • Yes, protect for the child only
  • No, not sure
  • No, not required
Q3: Is the divorce finalized or still in process?
  • Finalized
  • Pending or under negotiation
  • Not filed yet

<!-- RAW_JSON:{"labels": [{"label": "Administrative Law > Social Security/SSI", "confidence": 3.0, "id": null}, {"label": "Family Law > Child Support/Modification", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Who currently receives the child's SSA benefits?", "format": "radio", "options": ["Custodial parent (guardian) receives benefits", "Benefits go to child directly", "Other"]}, {"question": "Should the use or allocation of backpay or benefits be restricted to the child\u2019s needs only?", "format": "radio", "options": ["Yes, protect for the child only", "No, not sure", "No, not required"]}, {"question": "Is the divorce finalized or still in process?", "format": "radio", "options": ["Finalized", "Pending or under negotiation", "Not filed yet"]}], "label": "Administrative Law > Social Security/SSI", "confidence": 3.0, "question": "Who currently receives the child's SSA benefits?", "format": "radio", "options": ["Custodial parent (guardian) receives benefits", "Benefits go to child directly", "Other"]} -->

New followups:
Classification:
  - Administrative Law > Social Security/SSI (3.00)
  - Family Law > Child Support/Modification (1.60)

Follow-up Questions:
Q1: Are you the custodial parent, or is the father the custodial parent?
  • I am the custodial parent
  • The father is the custodial parent
  • We share custody

<!-- RAW_JSON:{"labels": [{"label": "Administrative Law > Social Security/SSI", "confidence": 3.0, "id": null}, {"label": "Family Law > Child Support/Modification", "confidence": 1.6, "id": null}], "follow_up_questions": [{"question": "Are you the custodial parent, or is the father the custodial parent?", "format": "radio", "options": ["I am the custodial parent", "The father is the custodial parent", "We share custody"]}], "label": "Administrative Law > Social Security/SSI", "confidence": 3.0, "question": "Are you the custodial parent, or is the father the custodial parent?", "format": "radio", "options": ["I am the custodial parent", "The father is the custodial parent", "We share custody"]} -->

