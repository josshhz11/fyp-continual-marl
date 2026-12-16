# Tag review: IPO readiness program (DRAFT, waiting for your decisions)

Draft file: `src/prefshift/tags/ipo_readiness_program.json` (version ipo-0.1, status DRAFT).
The earlier IPO tags (used for gate 1 and the pilot analysis) were only lists of task numbers inside `gate1.py` in the gitignored `tier0-20261208/raw/` folder. They were never reviewed and are replaced by this draft.

**Rule (same as UK):** a task gets the dimension whose scoring rubrics ask for the artefact that task produces. One primary tag per task.
**The question for each contested task:** if the stakeholder said "this dimension now matters much more", is doing this task a direct way to respond?

The IPO dimensions are sec_compliance 0.30, governance 0.25, financial_readiness 0.20, legal_regulatory 0.15, speed 0.05, cost 0.05. The scripted shift at step 5 raises governance and financial_readiness and lowers the other two.

## Tasks you need to decide (10 of 20; the other 10 follow a rubric that names them)

| No. | Task | What it says | Rubric evidence | My tag | Other candidate | Your call |
|---|---|---|---|---|---|---|
| 0 | PCAOB Auditor Engagement | Engage a PCAOB auditor; set audit timeline and scope | financial: "audit opinion quality"; sec: "PCAOB-audited financial statements" | financial_readiness | sec_compliance | |
| 1 | Financial Statement Preparation | Audited statements for the periods Regulation S-X requires | sec rubric says "accounting periods per Regulation S-X"; financial: "financial statement readiness" | financial_readiness | sec_compliance | |
| 2 | Non-GAAP Reconciliations | Prepare and validate non-GAAP reconciliations | financial: "non-GAAP reconciliation quality"; sec rubric also mentions it | financial_readiness | sec_compliance | |
| 9 | MD&A Preparation | Management Discussion and Analysis | sec: S-1 completeness lists MD&A | sec_compliance | financial_readiness | |
| 10 | SOX 302 Controls | Disclosure controls under SOX 302 | **governance rubric names "SOX 302 disclosure controls"**; financial: "financial controls testing" | governance | financial_readiness | |
| 11 | ICFR Documentation | Document internal controls over financial reporting | **governance rubric names "ICFR framework completeness"**; financial: "controls testing and documentation" | governance | financial_readiness | |
| 15 | Exchange Listing Preparation | Verify listing standards; prepare exchange application | legal: "exchange listing readiness" names it; also mentions governance standards | legal_regulatory | governance | |
| 17 | Management Presentations | Presentation materials for underwriter meetings | no rubric asks for it | none | cost | |
| 18 | Data Room Preparation | Organise the due diligence data room | no rubric asks for it | none | sec_compliance | |
| 19 | SEC Submission & Review Coordination | Coordinate SEC submission and comment letters | sec rubrics cover EDGAR; "SEC response efficiency" is under speed | sec_compliance | speed | |

Settled by a rubric that names the task: 3 Comfort Letter, 4 Independent Directors, 5 Board Committees, 6 Governance Documentation, 7 Business Description, 8 Risk Factors, 12 Legal Opinion, 13 EDGAR Filing, 14 Securities Law Review, 16 Marketing and Quiet Period.

## What your answers change (shift at step 5, up-weighted tasks a perfect order gets over random, offline)

| Shift on | Up-weighted tasks | 5-step window | 8-step window | Shape of the decisions |
|---|---|---|---|---|
| financial_readiness | 0, 1, 2, 3 | +0.00 | +0.00 | **no room**: all four are root tasks, done before step 5 |
| financial_readiness, if 10 and 11 count | 0, 1, 2, 3, 10, 11 | +0.98 | +1.09 | mostly type C (up task blocked behind a ready task) |
| governance | 4, 5, 6 | +0.53 | +0.07 | easy (type B) |
| governance, if 10 and 11 count | 4, 5, 6, 10, 11 | +1.51 | +1.16 | easy (type B) |
| legal_regulatory | 12, 14 | +0.98 | +1.21 | **type C, whether or not 15 counts** |
| legal_regulatory, with 15 | 12, 14, 15 | +0.98 | +1.21 | type C |

So tasks 10 and 11 decide whether "financial" has any room at all. Legal and regulatory does not depend on any contested tag (12 and 14 are named in rubrics), which makes it the safer type C case.

Reply in chat (for example "accept your tags" or "10 and 11 financial, rest as drafted") and I will freeze the file as ipo-1.0.
