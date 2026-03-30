# ClinicalTranslate

**Bridging the gap between EHR system updates and the clinical staff who need to act on them.**

---

## The Problem

Every time an EHR system updates, a notification goes out.
Written by IT. For IT.

Dense. Compliance-heavy. Full of regulatory language.

But a nurse reading that notification at 6am before her shift has one question:
**What do I do differently today?**

A physician has a completely different question.
An informatics coordinator has a completely different question.

Same update. Three completely different people. One email. To everyone.

Nobody translates it. That is the gap.

---

## What the Research Says

- **KLAS Research** — surveys over 500,000 clinicians worldwide — found that only **22% of nurses** and **18% of physicians** report a strong EHR experience
- Among clinicians experiencing burnout, **43% of nurses** and **62% of physicians** cite the EHR as a direct contributor *(KLAS Research, 2025)*
- A peer-reviewed scoping review published on PubMed in 2025 found that **61% of clinical workarounds** exist not because staff weren't trained — but because the system never communicated the change in a way they could actually use *(PMC12206486)*

This is not a training problem.
This is a communication design problem.
This is a health informatics problem.

---

## What ClinicalTranslate Does

ClinicalTranslate takes an EHR update notice — exactly the kind IT sends out — and translates it into plain language for each specific clinical role.

**Same update. Completely different output for:**
- Nurses
- Physicians
- Informatics / IT Staff

Each translation delivers three things:
1. What changed — in plain English
2. How it affects your specific role
3. The one thing you need to do differently starting tomorrow

---

## Demo Scenarios Included

| Scenario | Description |
|---|---|
| Medication Reconciliation Workflow Update | CMS compliance change requiring three-point reconciliation |
| New SDOH Screening Requirement | Joint Commission mandate for social determinants screening |
| MFA Security Protocol Change | Duo Security enforcement for all Epic logins |

---

## Built With

- Python
- Streamlit

---

## How to Run Locally
```bash
pip install streamlit
streamlit run app.py
```

---

## Background

This project was built by **Saikumar Gudiguntla** — MS Health Informatics, University of North Texas.

I have a pharmacy background. Which means before I studied health informatics I was in clinical environments watching nurses and physicians work under pressure. I saw firsthand what happens when a system changes and nobody explains it clearly to the people doing the work.

This prototype is the result of that observation — verified by research, built to demonstrate a real gap in how health systems communicate change to clinical staff.

---

## Sources

- KLAS Research — EHR Experience Levels 2025
https://engage.klasresearch.com/blog/the-new-ehr-experience-levels-a-clearer-path-to-excellence/8326/

- KLAS Research — EHR Implementations 2025
https://klasresearch.com/archcollaborative/report/ehr-implementations-2025/628

- PubMed — Usability Challenges in Electronic Health Records, Scoping Review 2025
https://pmc.ncbi.nlm.nih.gov/articles/PMC12206486/

---

*This is a prototype built to demonstrate a health informatics concept.
Not a production tool. Not affiliated with Epic, Cerner, or any EHR vendor.*
