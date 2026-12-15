# Tag-free structure survey (all 20 workflows)

**What this is.** Random play, unlimited workers, one assignment per step, no wasted steps (except the 'waste' columns), and NO tags. Every task is treated in turn as the up-weighted target. It measures structure, not preference. It is not a scenario choice. Method and definitions: see `survey.py` docstring. 2000 random seeds (500 for the waste columns). Shift steps c = 4, 8, 12 (gate-1 settings); windows W = 5 and 8. A target is one task, so room is at most +1.

## Summary across workflows (mean over all targets of the workflow; shift step c=8)

| Workflow | tasks | longest chain | mean out-degree | ready set mean / max | workers | steps with ready > workers (%) | W5: A / B / C / D+E (%) | W5 room | W8: A / B / C / D+E (%) | W8 room | W5 room, 30% waste | W8 room, 30% waste |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| airline_launch_program | 31 | 5 | 4.81 | 6.9 / 14 | 18 | 0 | 0 / 26 / 45 / 29 | +0.27 | 0 / 22 / 44 / 35 | +0.32 | +0.29 | +0.32 |
| banking_license_application | 44 | 15 | 2.59 | 2.2 / 5 | 21 | 0 | 25 / 4 / 45 / 25 | +0.02 | 25 / 4 / 41 / 30 | +0.03 | +0.06 | +0.05 |
| brand_crisis_management | 29 | 8 | 2.48 | 2.6 / 7 | 16 | 0 | 25 / 7 / 39 / 29 | +0.07 | 21 / 8 / 34 / 37 | +0.12 | +0.11 | +0.12 |
| data_science_analytics | 19 | 15 | 1.05 | 0.9 / 3 | 6 | 0 | 20 / 5 / 18 / 57 | +0.05 | 35 / 4 / 13 / 48 | +0.04 | +0.02 | +0.05 |
| enterprise_saas_negotiation_pipeline | 27 | 12 | 2.48 | 2.2 / 6 | 12 | 0 | 20 / 8 / 36 / 36 | +0.19 | 12 / 11 / 39 / 38 | +0.07 | +0.03 | +0.08 |
| genai_feature_launch | 32 | 10 | 2.81 | 2.1 / 5 | 16 | 0 | 20 / 4 / 39 / 36 | +0.03 | 25 / 4 / 32 / 40 | +0.03 | +0.04 | +0.03 |
| global_product_recall | 37 | 12 | 2.59 | 2.2 / 5 | 24 | 0 | 25 / 5 / 42 / 27 | +0.03 | 25 / 5 / 38 / 33 | +0.04 | +0.07 | +0.06 |
| icaap | 30 | 7 | 2.07 | 5.3 / 12 | 10 | 6 | 27 / 7 / 30 / 36 | +0.16 | 17 / 10 / 32 / 41 | +0.13 | +0.14 | +0.20 |
| ipo_readiness_program | 20 | 6 | 2.80 | 2.8 / 6 | 16 | 0 | 15 / 12 / 30 / 43 | +0.15 | 18 / 11 / 24 / 46 | +0.15 | +0.18 | +0.21 |
| legal_contract_negotiation | 18 | 5 | 2.67 | 2.2 / 5 | 11 | 0 | 26 / 11 / 21 / 43 | +0.03 | 24 / 9 / 16 / 51 | +0.09 | +0.14 | +0.11 |
| legal_global_data_breach | 29 | 11 | 2.66 | 2.3 / 6 | 12 | 0 | 20 / 3 / 26 / 50 | +0.00 | 12 / 9 / 33 / 46 | +0.10 | +0.03 | +0.05 |
| legal_litigation_ediscovery | 10 | 4 | 1.80 | 1.1 / 3 | 5 | 0 | 40 / 8 / 4 / 48 | +0.00 | 25 / 5 / 2 / 68 | +0.00 | +0.06 | +0.04 |
| legal_m_and_a | 16 | 10 | 1.75 | 1.3 / 4 | 23 | 0 | 40 / 2 / 8 / 49 | +0.03 | 47 / 2 / 7 / 44 | +0.01 | +0.04 | +0.03 |
| marketing_campaign | 37 | 7 | 3.54 | 2.5 / 7 | 29 | 0 | 0 / 8 / 53 / 40 | +0.03 | 11 / 8 / 42 / 39 | +0.12 | +0.05 | +0.08 |
| mnc_workforce_restructuring | 33 | 13 | 3.30 | 1.9 / 4 | 12 | 0 | 20 / 3 / 28 / 49 | +0.00 | 12 / 5 / 39 / 43 | +0.03 | +0.03 | +0.03 |
| orsa | 25 | 10 | 2.64 | 2.4 / 6 | 22 | 0 | 37 / 4 / 26 / 33 | +0.01 | 24 / 6 / 28 / 41 | +0.06 | +0.08 | +0.06 |
| pharmaceutical_product_launch | 23 | 6 | 2.43 | 3.9 / 10 | 17 | 0 | 18 / 13 / 27 / 42 | +0.24 | 11 / 17 / 23 / 49 | +0.16 | +0.20 | +0.26 |
| supply_chain_planning | 22 | 8 | 2.55 | 3.4 / 8 | 11 | 0 | 0 / 29 / 33 / 38 | +0.32 | 1 / 24 / 30 / 44 | +0.27 | +0.24 | +0.31 |
| tech_company_acquisition | 32 | 6 | 3.19 | 2.6 / 7 | 16 | 0 | 20 / 6 / 37 / 37 | +0.03 | 25 / 7 / 30 / 39 | +0.18 | +0.03 | +0.05 |
| uk_university_accreditation | 27 | 5 | 4.11 | 6.3 / 13 | 15 | 0 | 0 / 26 / 39 / 34 | +0.31 | 0 / 22 / 37 / 41 | +0.26 | +0.33 | +0.35 |

Workers = every worker the scenario ever adds, all counted as present (the pilot's 'frozen team'); each takes one task at a time by default. The engine itself does not check capacity. With one assignment per step and completion on the next step, at most 1 task is running at any decision, so worker contention does not arise under this protocol (it would under k>1 actions per step).

## Room and C-share by hops from the nearest ready task (state at the shift step; all workflows, all targets; c=8)

Hops 0 = target itself is ready. 'none' = target already done/running, or no ready prerequisite. Share = share of (target, seed) pairs. Hops is the distance from the NEAREST ready prerequisite, so it understates the remaining depth when another prerequisite sits deeper.

| Window | hops | share (%) | room | C share of window decisions (%) |
|---|---|---|---|---|
| W5 | 0 | 10 | +0.24 | 0 |
| W5 | 1 | 15 | +0.38 | 56 |
| W5 | 2 | 8 | +0.10 | 58 |
| W5 | 3+ | 19 | +0.00 | 59 |
| W5 | none | 48 | +0.01 | 21 |
| W8 | 0 | 10 | +0.09 | 0 |
| W8 | 1 | 15 | +0.31 | 49 |
| W8 | 2 | 8 | +0.41 | 51 |
| W8 | 3+ | 19 | +0.00 | 56 |
| W8 | none | 48 | +0.05 | 21 |

## List 1: easy-rich (a target counts if, at c=8 and in BOTH windows, B >= 50% of decisions and room >= +0.8)

| Workflow | targets that qualify | of | fraction |
|---|---|---|---|
| uk_university_accreditation | 0 | 27 | 0% |
| tech_company_acquisition | 0 | 32 | 0% |
| supply_chain_planning | 0 | 22 | 0% |
| pharmaceutical_product_launch | 0 | 23 | 0% |
| orsa | 0 | 25 | 0% |
| mnc_workforce_restructuring | 0 | 33 | 0% |
| marketing_campaign | 0 | 37 | 0% |
| legal_m_and_a | 0 | 16 | 0% |
| legal_litigation_ediscovery | 0 | 10 | 0% |
| legal_global_data_breach | 0 | 29 | 0% |
| legal_contract_negotiation | 0 | 18 | 0% |
| ipo_readiness_program | 0 | 20 | 0% |
| icaap | 0 | 30 | 0% |
| global_product_recall | 0 | 37 | 0% |
| genai_feature_launch | 0 | 32 | 0% |
| enterprise_saas_negotiation_pipeline | 0 | 27 | 0% |
| data_science_analytics | 0 | 19 | 0% |
| brand_crisis_management | 0 | 29 | 0% |
| banking_license_application | 0 | 44 | 0% |
| airline_launch_program | 0 | 31 | 0% |

Workflows where most targets qualify (> 50%): none.

## List 2: hard-rich targets (c=8, window 8: C >= 50% of decisions and room >= +0.8); hops >= 2 flagged

| Workflow | target | C share (%) W8 | room W8 | room W5 | share of seeds with hops >= 2 | flag |
|---|---|---|---|---|---|---|
| supply_chain_planning | Execution Control Tower Setup | 96 | +1.00 | +0.00 | 0% |  |
| airline_launch_program | Slot Coordination & Confirmations | 98 | +0.96 | +0.03 | 0% |  |
| airline_launch_program | Ground Handling Contracts | 98 | +0.96 | +0.03 | 0% |  |
| airline_launch_program | Airport Security & Access Arrangements | 98 | +0.96 | +0.03 | 0% |  |
| airline_launch_program | Disruption Management & Passenger Rights | 98 | +0.96 | +0.03 | 0% |  |
| airline_launch_program | Aircraft Registration & Certificates | 90 | +0.96 | +0.78 | 0% |  |
| airline_launch_program | Maintenance Programs & Reliability | 90 | +0.95 | +0.79 | 0% |  |
| airline_launch_program | Part-145 Maintenance Arrangements | 90 | +0.95 | +0.79 | 0% |  |
| airline_launch_program | CAMO Approval & Organization | 90 | +0.95 | +0.78 | 0% |  |
| supply_chain_planning | Gate-In & Cutoff Management | 92 | +0.94 | +0.00 | 0% |  |
| supply_chain_planning | Intermodal & Drayage Allocation | 81 | +0.94 | +1.00 | 100% | HOPS>=2 |
| uk_university_accreditation | Intervention Strategy Development | 87 | +0.92 | +0.82 | 0% |  |
| uk_university_accreditation | Sector Benchmarking & Gap Analysis | 87 | +0.91 | +0.82 | 0% |  |
| uk_university_accreditation | APP Monitoring Data Analysis | 87 | +0.91 | +0.82 | 0% |  |
| supply_chain_planning | Dangerous Goods (DG) Screening | 87 | +0.88 | +1.00 | 0% |  |
| ipo_readiness_program | Marketing & Communications Strategy | 71 | +0.83 | +0.00 | 94% | HOPS>=2 |
| uk_university_accreditation | Student Protection Plan Update | 79 | +0.82 | +0.97 | 0% |  |
| uk_university_accreditation | Financial Sustainability Assessment | 79 | +0.81 | +0.98 | 0% |  |

## List 3: targets with no room (room < 0.05) in both windows

| Workflow | targets, c=8 only | targets, all of c=4/8/12 | of |
|---|---|---|---|
| airline_launch_program | 9 | 9 | 31 |
| banking_license_application | 37 | 34 | 44 |
| brand_crisis_management | 15 | 12 | 29 |
| data_science_analytics | 15 | 13 | 19 |
| enterprise_saas_negotiation_pipeline | 21 | 15 | 27 |
| genai_feature_launch | 27 | 17 | 32 |
| global_product_recall | 30 | 27 | 37 |
| icaap | 21 | 4 | 30 |
| ipo_readiness_program | 11 | 5 | 20 |
| legal_contract_negotiation | 11 | 8 | 18 |
| legal_global_data_breach | 23 | 19 | 29 |
| legal_litigation_ediscovery | 10 | 5 | 10 |
| legal_m_and_a | 13 | 7 | 16 |
| marketing_campaign | 26 | 17 | 37 |
| mnc_workforce_restructuring | 29 | 26 | 33 |
| orsa | 21 | 10 | 25 |
| pharmaceutical_product_launch | 12 | 8 | 23 |
| supply_chain_planning | 8 | 8 | 22 |
| tech_company_acquisition | 21 | 13 | 32 |
| uk_university_accreditation | 6 | 6 | 27 |

# Per-workflow tables

## airline_launch_program

Tasks 31, edges 149, longest chain 5, mean out-degree 4.81 (max 14), roots 3, ready set mean 6.9 / max 14 over steps 0-15, workers 18, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Corporate Structure & Postholders | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| UK Principal Place of Business | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Governance Framework & Policies | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| OM-A General Procedures | 3 | 0/58/0/42 | +0.65 / +0.36 / +0.08 | 0/47/0/53 | +0.44 / +0.15 / +0.00 | +0.60 / +0.46 | 72/0/0/0/28 |
| OM-B Aircraft Operating Procedures | 3 | 0/57/0/43 | +0.64 / +0.36 / +0.07 | 0/46/0/54 | +0.43 / +0.14 / +0.00 | +0.64 / +0.46 | 72/0/0/0/28 |
| OM-C Route & Aerodrome Information | 3 | 0/57/0/43 | +0.65 / +0.37 / +0.08 | 0/47/0/53 | +0.42 / +0.15 / +0.00 | +0.59 / +0.44 | 72/0/0/0/28 |
| OM-D Training Program | 3 | 0/57/0/43 | +0.64 / +0.36 / +0.07 | 0/47/0/53 | +0.44 / +0.14 / +0.00 | +0.64 / +0.51 | 71/0/0/0/29 |
| Safety Policy & Objectives | 3 | 0/58/0/42 | +0.66 / +0.37 / +0.13 | 0/48/0/52 | +0.44 / +0.17 / +0.05 | +0.60 / +0.46 | 71/0/0/0/29 |
| Safety Risk Management | 3 | 0/57/0/43 | +0.64 / +0.36 / +0.12 | 0/47/0/53 | +0.42 / +0.17 / +0.06 | +0.62 / +0.44 | 72/0/0/0/28 |
| Safety Assurance & Monitoring | 3 | 0/56/0/44 | +0.63 / +0.35 / +0.11 | 0/45/0/55 | +0.42 / +0.16 / +0.05 | +0.62 / +0.47 | 70/0/0/0/30 |
| Safety Promotion & Training | 3 | 0/56/0/44 | +0.63 / +0.35 / +0.11 | 0/46/0/54 | +0.42 / +0.15 / +0.05 | +0.62 / +0.48 | 71/0/0/0/29 |
| CAMO Approval & Organization | 7 | 0/1/97/2 | +0.00 / +0.78 / +0.90 | 0/5/90/5 | +1.00 / +0.95 / +0.63 | +0.13 / +0.73 | 0/100/0/0/0 |
| Aircraft Registration & Certificates | 7 | 0/1/97/1 | +0.00 / +0.78 / +0.90 | 0/5/90/5 | +1.00 / +0.96 / +0.65 | +0.13 / +0.74 | 0/100/0/0/0 |
| Maintenance Programs & Reliability | 7 | 0/1/97/1 | +0.00 / +0.79 / +0.88 | 0/5/90/5 | +1.00 / +0.95 / +0.63 | +0.13 / +0.73 | 0/100/0/0/0 |
| Part-145 Maintenance Arrangements | 7 | 0/1/97/1 | +0.00 / +0.79 / +0.89 | 0/5/90/5 | +1.00 / +0.95 / +0.64 | +0.13 / +0.74 | 0/100/0/0/0 |
| Airline Security Programme | 3 | 0/57/0/43 | +0.64 / +0.36 / +0.10 | 0/46/0/54 | +0.43 / +0.16 / +0.03 | +0.64 / +0.46 | 72/0/0/0/28 |
| Staff Vetting & Security Training | 3 | 0/57/0/43 | +0.64 / +0.36 / +0.10 | 0/47/0/53 | +0.43 / +0.15 / +0.03 | +0.60 / +0.46 | 72/0/0/0/28 |
| Security Equipment & Procedures | 3 | 0/58/0/42 | +0.65 / +0.35 / +0.12 | 0/47/0/53 | +0.43 / +0.17 / +0.04 | +0.60 / +0.45 | 72/0/0/0/28 |
| Financial Fitness Assessment | 3 | 0/57/0/43 | +0.64 / +0.36 / +0.11 | 0/46/0/54 | +0.43 / +0.16 / +0.05 | +0.66 / +0.50 | 71/0/0/0/29 |
| Insurance Coverage & Binding | 3 | 0/55/0/45 | +0.63 / +0.35 / +0.11 | 0/45/0/55 | +0.41 / +0.16 / +0.05 | +0.59 / +0.47 | 71/0/0/0/29 |
| Financial Monitoring Systems | 3 | 0/58/0/42 | +0.65 / +0.37 / +0.11 | 0/48/0/52 | +0.44 / +0.17 / +0.05 | +0.59 / +0.43 | 73/0/0/0/27 |
| Slot Coordination & Confirmations | 10 | 0/0/100/0 | +0.00 / +0.03 / +0.69 | 0/1/98/1 | +0.00 / +0.96 / +0.82 | +0.00 / +0.12 | 0/100/0/0/0 |
| Ground Handling Contracts | 10 | 0/0/100/0 | +0.00 / +0.03 / +0.70 | 0/0/98/1 | +0.00 / +0.96 / +0.81 | +0.00 / +0.12 | 0/100/0/0/0 |
| Disruption Management & Passenger Rights | 10 | 0/0/100/0 | +0.00 / +0.03 / +0.70 | 0/0/98/1 | +0.00 / +0.96 / +0.84 | +0.00 / +0.12 | 0/100/0/0/0 |
| Airport Security & Access Arrangements | 10 | 0/0/100/0 | +0.00 / +0.03 / +0.69 | 0/1/98/1 | +0.00 / +0.96 / +0.83 | +0.00 / +0.12 | 0/100/0/0/0 |
| AOC Application Submission | 18 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/100/0/0/0 |
| CAA Inspections & Findings | 18 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/100/0/0/0 |
| Proving Flights & Demonstrations | 18 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/100/0/0/0 |
| Operating Licence Application | 28 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/99/1/0/0 |
| Final Governance Approvals | 28 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/99/1/0/0 |
| Launch Readiness Validation | 28 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/99/1/0/0 |

## banking_license_application

Tasks 44, edges 114, longest chain 15, mean out-degree 2.59 (max 5), roots 3, ready set mean 2.2 / max 5 over steps 0-15, workers 21, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Regulatory Landscape Analysis | 0 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Home Country Coordination | 0 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Pre-Application Consultations | 0 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Entity Structure Design | 3 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.10 / +0.01 | 20/0/0/0/80 |
| Corporate Governance Framework | 3 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.09 / +0.01 | 20/0/0/0/80 |
| Legal Documentation Package | 3 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.07 / +0.02 | 20/0/0/0/80 |
| Business Plan Development | 6 | 25/46/0/28 | +0.98 / +0.16 / +0.00 | 25/29/0/46 | +0.40 / +0.00 / +0.00 | +0.50 / +0.42 | 11/60/0/0/28 |
| Management Team Documentation | 6 | 25/46/0/28 | +0.98 / +0.17 / +0.00 | 25/29/0/46 | +0.41 / +0.00 / +0.00 | +0.48 / +0.38 | 11/60/0/0/28 |
| Financial Documentation | 6 | 25/46/0/29 | +0.98 / +0.13 / +0.00 | 25/29/0/47 | +0.38 / +0.00 / +0.00 | +0.46 / +0.41 | 11/60/0/0/28 |
| Beneficial Ownership Analysis | 9 | 25/0/62/12 | +0.00 / +0.11 / +0.15 | 25/17/39/19 | +0.00 / +0.46 / +0.00 | +0.00 / +0.19 | 0/11/60/0/28 |
| Management Background Checks | 9 | 25/0/62/12 | +0.00 / +0.11 / +0.16 | 25/17/39/20 | +0.00 / +0.46 / +0.00 | +0.00 / +0.19 | 0/11/60/0/28 |
| Corporate Affiliations Review | 9 | 25/0/62/12 | +0.00 / +0.11 / +0.15 | 25/17/39/19 | +0.00 / +0.44 / +0.00 | +0.00 / +0.18 | 0/11/60/0/28 |
| Policy Framework Development | 12 | 25/0/62/12 | +0.00 / +0.00 / +0.01 | 25/0/58/17 | +0.00 / +0.00 / +0.44 | +0.00 / +0.00 | 0/0/11/60/28 |
| CIP & Enhanced Due Diligence | 12 | 25/0/62/12 | +0.00 / +0.00 / +0.01 | 25/0/58/17 | +0.00 / +0.00 / +0.46 | +0.00 / +0.00 | 0/0/11/60/28 |
| Monitoring & Reporting Systems | 12 | 25/0/62/12 | +0.00 / +0.00 / +0.01 | 25/0/58/17 | +0.00 / +0.00 / +0.46 | +0.00 / +0.00 | 0/0/11/60/28 |
| Fed Regulation K Compliance | 15 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| OCC Guidelines Implementation | 15 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| FDIC Requirements (if applicable) | 15 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Credit Risk Policies | 18 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Market & Liquidity Risk Controls | 18 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Operational Risk Assessment | 18 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Regulatory Reporting Systems | 21 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| IT Infrastructure & Systems | 22 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Physical Office Setup | 22 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Operational Procedures | 22 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Correspondent Bank Selection | 25 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Payment System Access | 25 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Capital Funding & Documentation | 27 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| CED Arrangements | 27 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Ongoing Funding Strategy | 27 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Senior Management Recruitment | 30 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Operational Staff Planning | 30 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| HR Policies & Training | 30 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Market Analysis & Competitive Intelligence | 33 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Target Segment Strategy | 33 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Product Development & Pricing | 33 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| OCC Application Submission | 36 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Federal Reserve Coordination | 36 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Regulatory Response Management | 36 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Condition Satisfaction | 39 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Launch Readiness Assessment | 39 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Project Management & Coordination | 3 | 25/3/0/71 | +0.04 / +0.00 / +0.00 | 25/2/0/73 | +0.01 / +0.00 / +0.00 | +0.13 / +0.04 | 20/0/0/0/80 |
| Stakeholder Engagement & Communication | 3 | 25/3/0/71 | +0.05 / +0.00 / +0.00 | 25/2/0/73 | +0.01 / +0.00 / +0.00 | +0.15 / +0.06 | 20/0/0/0/80 |
| Quality Assurance & Documentation Control | 6 | 25/47/0/28 | +0.98 / +0.15 / +0.00 | 25/29/0/46 | +0.39 / +0.00 / +0.00 | +0.50 / +0.42 | 11/60/0/0/28 |

## brand_crisis_management

Tasks 29, edges 72, longest chain 8, mean out-degree 2.48 (max 5), roots 3, ready set mean 2.6 / max 7 over steps 0-15, workers 16, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Situation Evaluation | 0 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 21/0/0/79 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Stakeholder Impact Mapping | 0 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 21/0/0/79 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Financial Impact Assessment | 0 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 21/0/0/79 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Crisis Team Assembly | 3 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 21/0/0/79 | +0.00 / +0.00 / +0.00 | +0.10 / +0.01 | 20/0/0/0/80 |
| Communication Protocols Setup | 3 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 21/0/0/79 | +0.00 / +0.00 / +0.00 | +0.09 / +0.01 | 20/0/0/0/80 |
| Core Messaging Development | 5 | 25/47/0/28 | +0.92 / +0.11 / +0.00 | 21/29/0/50 | +0.34 / +0.00 / +0.00 | +0.60 / +0.41 | 29/40/0/0/31 |
| Channel Strategy Planning | 5 | 25/48/0/27 | +0.92 / +0.11 / +0.00 | 21/30/0/50 | +0.35 / +0.00 / +0.00 | +0.59 / +0.36 | 29/40/0/0/31 |
| Target Audience Prioritization | 5 | 25/47/0/28 | +0.93 / +0.08 / +0.00 | 21/29/0/50 | +0.32 / +0.00 / +0.00 | +0.59 / +0.40 | 29/40/0/0/30 |
| Social Media Response | 8 | 25/1/65/9 | +0.00 / +0.30 / +0.43 | 21/21/41/18 | +1.00 / +0.62 / +0.02 | +0.01 / +0.32 | 0/31/40/0/29 |
| Press Release Distribution | 8 | 25/1/65/9 | +0.00 / +0.30 / +0.41 | 21/21/41/17 | +1.00 / +0.61 / +0.02 | +0.01 / +0.32 | 0/31/40/0/29 |
| Customer Service Enhancement | 8 | 25/1/65/9 | +0.00 / +0.30 / +0.42 | 21/21/41/18 | +1.00 / +0.62 / +0.02 | +0.01 / +0.33 | 0/31/40/0/29 |
| Employee Communication | 8 | 25/1/65/9 | +0.00 / +0.30 / +0.42 | 21/21/41/17 | +1.00 / +0.61 / +0.03 | +0.01 / +0.33 | 0/31/40/0/29 |
| Partner & Investor Notifications | 8 | 25/1/65/9 | +0.00 / +0.30 / +0.43 | 21/21/41/17 | +1.00 / +0.64 / +0.03 | +0.01 / +0.33 | 0/31/40/0/29 |
| Spokesperson Coordination | 11 | 25/0/66/9 | +0.00 / +0.00 / +0.04 | 21/0/65/14 | +0.00 / +0.05 / +0.88 | +0.00 / +0.00 | 0/0/31/40/29 |
| Media Monitoring & Response | 11 | 25/0/66/9 | +0.00 / +0.00 / +0.04 | 21/0/65/14 | +0.00 / +0.05 / +0.87 | +0.00 / +0.00 | 0/0/31/40/29 |
| Customer Outreach Campaign | 11 | 25/0/66/9 | +0.00 / +0.00 / +0.04 | 21/0/65/14 | +0.00 / +0.05 / +0.87 | +0.00 / +0.00 | 0/0/31/40/29 |
| Compensation Program Implementation | 11 | 25/0/66/9 | +0.00 / +0.00 / +0.04 | 21/0/65/14 | +0.00 / +0.05 / +0.87 | +0.00 / +0.00 | 0/0/31/40/29 |
| Legal Risk Assessment | 3 | 25/7/0/68 | +0.10 / +0.01 / +0.00 | 21/5/0/75 | +0.02 / +0.00 / +0.00 | +0.12 / +0.06 | 23/0/0/0/77 |
| Documentation & Compliance | 3 | 25/7/0/68 | +0.09 / +0.01 / +0.00 | 21/5/0/75 | +0.03 / +0.00 / +0.00 | +0.17 / +0.08 | 21/0/0/0/79 |
| Positive Content Creation | 13 | 25/0/66/9 | +0.00 / +0.00 / +0.00 | 21/0/65/14 | +0.00 / +0.00 / +0.04 | +0.00 / +0.00 | 0/0/0/71/29 |
| SEO & Online Review Management | 13 | 25/0/66/9 | +0.00 / +0.00 / +0.00 | 21/0/65/14 | +0.00 / +0.00 / +0.04 | +0.00 / +0.00 | 0/0/0/71/29 |
| Influencer & Testimonial Programs | 13 | 25/0/66/9 | +0.00 / +0.00 / +0.00 | 21/0/65/14 | +0.00 / +0.00 / +0.04 | +0.00 / +0.00 | 0/0/0/71/29 |
| Community Engagement Initiatives | 18 | 25/0/66/9 | +0.00 / +0.00 / +0.00 | 21/0/65/14 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/71/29 |
| Trust Metrics Monitoring | 18 | 25/0/66/9 | +0.00 / +0.00 / +0.00 | 21/0/65/14 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/71/29 |
| Response Effectiveness Analysis | 20 | 25/0/66/9 | +0.00 / +0.00 / +0.00 | 21/0/65/14 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/71/29 |
| Protocol Updates & Training | 20 | 25/0/66/9 | +0.00 / +0.00 / +0.00 | 21/0/65/14 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/71/29 |
| Real-time Sentiment Monitoring Dashboard | 3 | 25/8/0/67 | +0.11 / +0.01 / +0.00 | 21/5/0/74 | +0.03 / +0.00 / +0.00 | +0.18 / +0.08 | 22/0/0/0/78 |
| Crisis Communication Hub Setup | 5 | 25/48/0/27 | +0.93 / +0.11 / +0.00 | 21/31/0/49 | +0.33 / +0.01 / +0.00 | +0.59 / +0.41 | 30/40/0/0/30 |
| Stakeholder Feedback Integration System | 10 | 25/0/66/9 | +0.00 / +0.00 / +0.19 | 21/0/65/15 | +0.00 / +0.31 / +0.53 | +0.00 / +0.01 | 0/0/31/40/29 |

## data_science_analytics

Tasks 19, edges 20, longest chain 15, mean out-degree 1.05 (max 3), roots 1, ready set mean 0.9 / max 3 over steps 0-15, workers 6, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Project Charter & Scope | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 35/0/0/65 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Data Access & Privacy Review | 1 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 35/0/0/65 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Environment & Reproducibility Setup | 1 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 35/0/0/65 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Data Ingestion | 3 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 35/0/0/65 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Data Understanding & Profiling | 4 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 35/0/0/65 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Data Quality & Cleaning | 5 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 35/0/0/65 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Baseline Feature Set | 6 | 20/33/0/47 | +0.00 / +0.33 / +0.00 | 35/23/0/42 | +0.67 / +0.00 / +0.00 | +0.15 / +0.26 | 0/0/0/0/100 |
| Feature Store Registration | 6 | 20/33/0/47 | +0.00 / +0.33 / +0.00 | 35/23/0/42 | +0.66 / +0.00 / +0.00 | +0.15 / +0.27 | 0/0/0/0/100 |
| Feature Validation | 6 | 20/33/0/47 | +0.00 / +0.34 / +0.00 | 35/21/0/44 | +0.67 / +0.00 / +0.00 | +0.13 / +0.23 | 0/0/0/0/100 |
| Baseline Modeling | 7 | 20/0/33/47 | +0.00 / +0.00 / +0.00 | 35/4/21/40 | +0.00 / +0.00 / +0.00 | +0.00 / +0.24 | 0/0/0/0/100 |
| Experimentation & Tuning | 8 | 20/0/33/47 | +0.00 / +0.00 / +0.34 | 35/0/25/40 | +0.00 / +0.83 / +0.00 | +0.00 / +0.05 | 0/0/0/0/100 |
| Model Evaluation & Validation | 9 | 20/0/33/47 | +0.00 / +0.00 / +0.00 | 35/0/25/40 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Bias & Fairness Assessment | 10 | 20/0/33/47 | +0.00 / +0.00 / +0.00 | 35/0/25/40 | +0.00 / +0.00 / +0.25 | +0.00 / +0.00 | 0/0/0/0/100 |
| Explainability Report | 10 | 20/0/33/47 | +0.00 / +0.00 / +0.00 | 35/0/25/40 | +0.00 / +0.00 / +0.25 | +0.00 / +0.00 | 0/0/0/0/100 |
| Model Packaging & Registry | 12 | 20/0/33/47 | +0.00 / +0.00 / +0.00 | 35/0/25/40 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Model Card & Documentation | 13 | 20/0/33/47 | +0.00 / +0.00 / +0.00 | 35/0/25/40 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| CI/CD & Security Review | 14 | 20/0/33/47 | +0.00 / +0.00 / +0.00 | 35/0/25/40 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Monitoring & Rollback Plan | 15 | 20/0/33/47 | +0.00 / +0.00 / +0.00 | 35/0/25/40 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Executive Readout & Sign‑offs | 16 | 20/0/33/47 | +0.00 / +0.00 / +0.00 | 35/0/25/40 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |

## enterprise_saas_negotiation_pipeline

Tasks 27, edges 67, longest chain 12, mean out-degree 2.48 (max 6), roots 3, ready set mean 2.2 / max 6 over steps 0-15, workers 12, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Deal Intake Form | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Risk Tier Decision | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Artifacts Checklist | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Data Categories & Residency | 3 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.03 / +0.00 | 0/0/0/0/100 |
| Sub‑Processor Mapping | 3 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.01 / +0.00 | 0/0/0/0/100 |
| Product Scope Confirmation | 3 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| MSA/SOW Templates | 6 | 20/34/0/46 | +0.68 / +0.00 / +0.00 | 12/21/0/67 | +0.00 / +0.00 / +0.00 | +0.23 / +0.09 | 100/0/0/0/0 |
| DPA & Transfers Annex | 6 | 20/33/0/47 | +0.66 / +0.00 / +0.00 | 12/21/0/67 | +0.00 / +0.00 / +0.00 | +0.25 / +0.09 | 100/0/0/0/0 |
| Security & SLA Exhibits | 6 | 20/33/0/47 | +0.66 / +0.00 / +0.00 | 12/21/0/67 | +0.00 / +0.00 / +0.00 | +0.23 / +0.10 | 100/0/0/0/0 |
| Fallback Map | 9 | 20/20/40/20 | +0.00 / +0.84 / +0.17 | 12/38/25/24 | +0.00 / +0.35 / +0.00 | +0.02 / +0.31 | 0/100/0/0/0 |
| Deviation Register | 9 | 20/20/40/20 | +0.00 / +0.84 / +0.16 | 12/38/25/25 | +0.00 / +0.33 / +0.00 | +0.02 / +0.30 | 0/100/0/0/0 |
| Negotiation Plan | 9 | 20/20/40/20 | +0.00 / +0.83 / +0.17 | 12/38/25/25 | +0.00 / +0.34 / +0.00 | +0.02 / +0.33 | 0/100/0/0/0 |
| Clause Coverage Audit | 12 | 20/0/60/20 | +0.00 / +0.00 / +0.99 | 12/0/74/13 | +0.00 / +0.00 / +0.48 | +0.00 / +0.00 | 0/0/100/0/0 |
| DPA Alignment | 12 | 20/0/60/20 | +0.00 / +0.00 / +0.99 | 12/0/74/13 | +0.00 / +0.00 / +0.48 | +0.00 / +0.00 | 0/0/100/0/0 |
| Issues List | 12 | 20/0/60/20 | +0.00 / +0.00 / +0.99 | 12/0/74/13 | +0.00 / +0.00 / +0.48 | +0.00 / +0.00 | 0/0/100/0/0 |
| Security Questionnaire & Controls Mapping | 9 | 20/20/40/20 | +0.00 / +0.84 / +0.18 | 12/38/25/25 | +0.00 / +0.33 / +0.02 | +0.02 / +0.34 | 0/100/0/0/0 |
| Export Controls & Sanctions Screening | 9 | 20/20/40/20 | +0.00 / +0.81 / +0.17 | 12/37/25/26 | +0.00 / +0.31 / +0.02 | +0.02 / +0.29 | 0/100/0/0/0 |
| Insurance Certificates & Risk Transfer | 9 | 20/20/40/20 | +0.00 / +0.83 / +0.18 | 12/37/25/25 | +0.00 / +0.33 / +0.01 | +0.02 / +0.29 | 0/100/0/0/0 |
| Counterparty Paper (If Required) | 15 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 12/0/74/13 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Deviation Approvals | 18 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 12/0/75/12 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/100/0/0 |
| Risk Register & Exceptions Table | 18 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 12/0/75/12 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/100/0/0 |
| Redlines Round 2 (Negotiation) | 20 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 12/0/75/12 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Signature Package Assembly | 21 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 12/0/75/12 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| eSignature & Counterparts | 22 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 12/0/75/12 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| CLM Ingest & Metadata | 23 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 12/0/75/12 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Obligations & SLA Handoff | 24 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 12/0/75/12 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Customer Kickoff & Playbook Feedback | 25 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 12/0/75/12 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |

## genai_feature_launch

Tasks 32, edges 90, longest chain 10, mean out-degree 2.81 (max 5), roots 4, ready set mean 2.1 / max 5 over steps 0-15, workers 16, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Use Case & Boundary Definition | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| User Journey & Success Metrics | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Misuse Pattern & Rejection Framework | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Competitive Analysis & Feature Differentiation | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Prompt Injection & Jailbreak Analysis | 4 | 20/8/0/72 | +0.20 / +0.00 / +0.00 | 25/5/0/70 | +0.00 / +0.00 / +0.00 | +0.17 / +0.05 | 41/0/0/0/59 |
| Data Exfiltration & Function Calling Risks | 4 | 20/8/0/72 | +0.20 / +0.00 / +0.00 | 25/5/0/70 | +0.00 / +0.00 / +0.00 | +0.20 / +0.05 | 40/0/0/0/60 |
| Secrets Exposure & Rate Abuse Scenarios | 4 | 20/8/0/72 | +0.21 / +0.00 / +0.00 | 25/5/0/70 | +0.00 / +0.00 / +0.00 | +0.20 / +0.05 | 40/0/0/0/60 |
| Security Control Architecture | 4 | 20/8/0/72 | +0.19 / +0.00 / +0.00 | 25/5/0/70 | +0.00 / +0.00 / +0.00 | +0.16 / +0.03 | 39/0/0/0/61 |
| PII Protection & Data Minimization | 4 | 20/8/0/72 | +0.20 / +0.00 / +0.00 | 25/5/0/70 | +0.00 / +0.00 / +0.00 | +0.18 / +0.03 | 40/0/0/0/60 |
| Data Flow & Lawful Basis Mapping | 9 | 20/33/20/27 | +0.00 / +0.35 / +0.00 | 25/21/12/42 | +0.67 / +0.00 / +0.00 | +0.08 / +0.23 | 0/100/0/0/0 |
| Retention & Minimization Rules | 9 | 20/34/20/26 | +0.00 / +0.34 / +0.00 | 25/21/12/42 | +0.68 / +0.00 / +0.00 | +0.08 / +0.23 | 0/100/0/0/0 |
| Third-Party & Model Disclosure Analysis | 9 | 20/33/20/27 | +0.00 / +0.31 / +0.00 | 25/21/12/42 | +0.65 / +0.00 / +0.00 | +0.08 / +0.18 | 0/100/0/0/0 |
| AI Disclosure & Capability Documentation | 12 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/12/38/25 | +0.00 / +0.50 / +0.00 | +0.00 / +0.00 | 0/0/100/0/0 |
| Model Cards & System Documentation | 12 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/12/38/25 | +0.00 / +0.50 / +0.00 | +0.00 / +0.00 | 0/0/100/0/0 |
| Red Team Scenario Development | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.58 | +0.00 / +0.00 | 0/0/0/100/0 |
| Automated Safety Testing Infrastructure | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.60 | +0.00 / +0.00 | 0/0/0/100/0 |
| Hallucination & Factual Accuracy Evaluation | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.61 | +0.00 / +0.00 | 0/0/0/100/0 |
| Human Adversarial Testing | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.60 | +0.00 / +0.00 | 0/0/0/100/0 |
| Failure Analysis & Remediation Planning | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.61 | +0.00 / +0.00 | 0/0/0/100/0 |
| Runtime Moderation & Filtering | 19 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Monitoring & Alerting Infrastructure | 19 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Incident Response & Kill Switch Procedures | 19 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Design Partner Selection & Onboarding | 22 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Staged Rollout Architecture | 22 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Decision Logs & Launch Gate Materials | 24 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Cross-Functional Approvals & Sign-offs | 24 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Audit Trail & Evidence Linkage | 24 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Technical Configuration Documentation | 27 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Operational Playbooks & Incident Response | 27 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Continuous Monitoring SLA Definition | 29 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Model Drift Detection & Re-evaluation | 29 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Controlled Update & Rollback Procedures | 29 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/50/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |

## global_product_recall

Tasks 37, edges 96, longest chain 12, mean out-degree 2.59 (max 5), roots 3, ready set mean 2.2 / max 5 over steps 0-15, workers 24, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Safety Impact Assessment | 0 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Recall Scope Determination | 0 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Crisis Team Activation | 0 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Defect Characterization Report | 3 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.10 / +0.01 | 20/0/0/0/80 |
| Multi-Jurisdiction Filing Coordination | 3 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.09 / +0.01 | 20/0/0/0/80 |
| Regulatory Authority Liaison | 3 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.07 / +0.02 | 20/0/0/0/80 |
| Safety Notification Development | 6 | 25/46/0/28 | +0.98 / +0.16 / +0.00 | 25/29/0/46 | +0.40 / +0.00 / +0.00 | +0.50 / +0.42 | 11/60/0/0/28 |
| Customer Service Infrastructure | 6 | 25/46/0/28 | +0.98 / +0.17 / +0.00 | 25/29/0/46 | +0.41 / +0.00 / +0.00 | +0.48 / +0.38 | 11/60/0/0/28 |
| Media Relations & Crisis Communication | 6 | 25/46/0/29 | +0.98 / +0.13 / +0.00 | 25/29/0/47 | +0.38 / +0.00 / +0.00 | +0.46 / +0.41 | 11/60/0/0/28 |
| Executive Communication Protocols | 9 | 25/0/62/12 | +0.00 / +0.11 / +0.15 | 25/17/39/19 | +0.00 / +0.46 / +0.00 | +0.00 / +0.19 | 0/11/60/0/28 |
| Cross-Functional Team Coordination | 9 | 25/0/62/12 | +0.00 / +0.11 / +0.16 | 25/17/39/20 | +0.00 / +0.46 / +0.00 | +0.00 / +0.19 | 0/11/60/0/28 |
| Decision Authority Documentation | 9 | 25/0/62/12 | +0.00 / +0.11 / +0.15 | 25/17/39/19 | +0.00 / +0.44 / +0.00 | +0.00 / +0.18 | 0/11/60/0/28 |
| Reverse Supply Chain Activation | 12 | 25/0/62/12 | +0.00 / +0.00 / +0.01 | 25/0/58/17 | +0.00 / +0.00 / +0.44 | +0.00 / +0.00 | 0/0/11/60/28 |
| Dealer Network Coordination | 12 | 25/0/62/12 | +0.00 / +0.00 / +0.01 | 25/0/58/17 | +0.00 / +0.00 / +0.46 | +0.00 / +0.00 | 0/0/11/60/28 |
| Customer Return Processing | 12 | 25/0/62/12 | +0.00 / +0.00 / +0.01 | 25/0/58/17 | +0.00 / +0.00 / +0.46 | +0.00 / +0.00 | 0/0/11/60/28 |
| Inventory Identification & Quarantine | 15 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Disposal & Recycling Protocols | 15 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Technical Failure Investigation | 17 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Design Modification Development | 17 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Enhanced Testing Protocol Implementation | 17 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Supplier Quality Enhancement | 20 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Manufacturing Process Corrections | 20 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Recall Effectiveness Monitoring | 22 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Consumer Response Tracking | 22 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Regulatory Status Reporting | 22 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Multi-Jurisdiction Liability Management | 25 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Insurance Claims & Coverage Optimization | 25 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Litigation Strategy & Financial Impact | 25 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Product Redesign Validation | 28 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Regulatory Approval for Sales Resumption | 28 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Enhanced Quality Assurance Implementation | 28 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Customer Confidence Rebuilding Campaign | 31 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Competitive Repositioning Strategy | 31 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Brand Reputation Monitoring | 31 | 25/0/62/12 | +0.00 / +0.00 / +0.00 | 25/0/58/17 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/72/28 |
| Crisis Program Management & Coordination | 3 | 25/3/0/71 | +0.04 / +0.00 / +0.00 | 25/2/0/73 | +0.01 / +0.00 / +0.00 | +0.13 / +0.04 | 20/0/0/0/80 |
| Stakeholder Communication & Relationship Management | 3 | 25/3/0/71 | +0.05 / +0.00 / +0.00 | 25/2/0/73 | +0.01 / +0.00 / +0.00 | +0.15 / +0.06 | 20/0/0/0/80 |
| Quality Assurance & Process Oversight | 6 | 25/47/0/28 | +0.98 / +0.15 / +0.00 | 25/29/0/46 | +0.39 / +0.00 / +0.00 | +0.50 / +0.42 | 11/60/0/0/28 |

## icaap

Tasks 30, edges 62, longest chain 7, mean out-degree 2.07 (max 6), roots 11, ready set mean 5.3 / max 12 over steps 0-15, workers 10, steps with ready > workers 6%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Risk Appetite & Limits | 0 | 27/9/0/64 | +0.18 / +0.00 / +0.00 | 17/6/0/77 | +0.00 / +0.00 / +0.00 | +0.19 / +0.07 | 28/0/0/0/72 |
| ICAAP Architecture Doc | 0 | 27/9/0/64 | +0.18 / +0.00 / +0.00 | 17/6/0/77 | +0.00 / +0.00 / +0.00 | +0.18 / +0.05 | 27/0/0/0/73 |
| Governance Roles & Approvals | 0 | 27/10/0/63 | +0.21 / +0.00 / +0.00 | 17/6/0/77 | +0.00 / +0.00 / +0.00 | +0.19 / +0.05 | 30/0/0/0/70 |
| Risk Inventory & Materiality | 3 | 27/15/24/34 | +0.92 / +0.00 / +0.00 | 17/10/15/59 | +0.29 / +0.00 / +0.00 | +0.57 / +0.42 | 18/67/0/0/14 |
| Data Preparation (Wholesale/Retail) | 0 | 27/12/0/60 | +0.19 / +0.02 / +0.01 | 17/8/0/75 | +0.02 / +0.01 / +0.00 | +0.18 / +0.08 | 28/0/0/0/72 |
| Model Estimation & Calibration | 0 | 27/11/0/62 | +0.17 / +0.02 / +0.00 | 17/7/0/75 | +0.02 / +0.01 / +0.00 | +0.20 / +0.11 | 25/0/0/0/75 |
| Sensitivity & Consistency Checks | 0 | 27/13/0/60 | +0.21 / +0.02 / +0.01 | 17/9/0/74 | +0.03 / +0.01 / +0.00 | +0.18 / +0.08 | 30/0/0/0/70 |
| Behavioral Assumptions | 4 | 27/11/39/23 | +0.28 / +0.75 / +0.33 | 17/33/24/26 | +0.97 / +0.50 / +0.03 | +0.25 / +0.75 | 1/18/67/0/13 |
| Shock Application & Limits Check | 4 | 27/11/39/23 | +0.28 / +0.76 / +0.34 | 17/33/24/26 | +0.97 / +0.49 / +0.04 | +0.24 / +0.74 | 1/18/67/0/13 |
| Reconciliation & Reporting | 4 | 27/10/39/23 | +0.28 / +0.75 / +0.33 | 17/32/24/26 | +0.96 / +0.47 / +0.04 | +0.25 / +0.77 | 1/18/67/0/13 |
| Loss Data Analysis | 4 | 27/11/39/23 | +0.28 / +0.76 / +0.31 | 17/33/24/26 | +0.97 / +0.48 / +0.00 | +0.24 / +0.75 | 1/18/67/0/13 |
| Scenario Workshop | 4 | 27/11/39/23 | +0.28 / +0.76 / +0.32 | 17/33/24/26 | +0.97 / +0.49 / +0.00 | +0.24 / +0.76 | 1/18/67/0/13 |
| Quantification & Overlay | 4 | 27/11/39/23 | +0.28 / +0.75 / +0.33 | 17/32/24/26 | +0.96 / +0.47 / +0.00 | +0.25 / +0.75 | 1/18/67/0/13 |
| Scenario Definitions | 7 | 27/0/51/22 | +0.00 / +0.01 / +0.31 | 17/0/65/18 | +0.01 / +0.32 / +0.77 | +0.00 / +0.05 | 0/1/18/67/13 |
| Severity Calibration | 7 | 27/0/51/22 | +0.00 / +0.01 / +0.31 | 17/0/65/18 | +0.01 / +0.32 / +0.77 | +0.00 / +0.05 | 0/1/18/67/13 |
| Attribution & Reporting | 7 | 27/0/51/22 | +0.00 / +0.01 / +0.32 | 17/0/65/18 | +0.01 / +0.32 / +0.78 | +0.00 / +0.05 | 0/1/18/67/13 |
| Reverse Stress Test | 0 | 27/12/0/61 | +0.18 / +0.03 / +0.01 | 17/8/0/75 | +0.03 / +0.01 / +0.00 | +0.16 / +0.09 | 26/0/0/0/74 |
| Projection Engine Setup | 11 | 27/0/53/19 | +0.00 / +0.00 / +0.00 | 17/0/67/16 | +0.00 / +0.00 / +0.09 | +0.00 / +0.00 | 0/26/1/65/8 |
| Buffer & MDA Checks | 11 | 27/0/53/19 | +0.00 / +0.00 / +0.00 | 17/0/67/16 | +0.00 / +0.00 / +0.09 | +0.00 / +0.00 | 0/26/1/65/8 |
| Reconciliation (Economic↔Normative) | 11 | 27/0/53/19 | +0.00 / +0.00 / +0.00 | 17/0/67/16 | +0.00 / +0.00 / +0.09 | +0.00 / +0.00 | 0/26/1/65/8 |
| Feasibility & Governance | 14 | 27/0/53/19 | +0.00 / +0.00 / +0.00 | 17/0/67/16 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/26/66/8 |
| Triggers & Quantification | 14 | 27/0/53/19 | +0.00 / +0.00 / +0.00 | 17/0/67/16 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/26/66/8 |
| Methodology Summary | 13 | 27/0/57/16 | +0.00 / +0.00 / +0.00 | 17/0/70/13 | +0.00 / +0.00 / +0.26 | +0.00 / +0.00 | 0/66/4/28/2 |
| Data Validation & Lineage | 13 | 27/0/57/16 | +0.00 / +0.00 / +0.00 | 17/0/70/13 | +0.00 / +0.00 / +0.27 | +0.00 / +0.00 | 0/66/4/28/2 |
| Materials & Minutes | 24 | 27/0/58/15 | +0.00 / +0.00 / +0.00 | 17/0/70/13 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/66/33/1 |
| Approvals & Sign‑offs | 24 | 27/0/58/15 | +0.00 / +0.00 / +0.00 | 17/0/70/13 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/66/33/1 |
| Data Lineage Registry & Controls | 0 | 27/12/0/61 | +0.18 / +0.02 / +0.01 | 17/8/0/75 | +0.03 / +0.01 / +0.00 | +0.21 / +0.10 | 27/0/0/0/73 |
| Regulatory Mapping & Assurance Coordination | 0 | 27/11/0/61 | +0.18 / +0.02 / +0.01 | 17/8/0/75 | +0.02 / +0.01 / +0.00 | +0.22 / +0.09 | 26/0/0/0/74 |
| Model Inventory & Backtesting Summary | 0 | 27/13/0/60 | +0.20 / +0.02 / +0.01 | 17/9/0/74 | +0.03 / +0.01 / +0.00 | +0.22 / +0.08 | 29/0/0/0/71 |
| Confidentiality & Access Controls | 0 | 27/12/0/61 | +0.19 / +0.02 / +0.01 | 17/8/0/75 | +0.03 / +0.01 / +0.00 | +0.20 / +0.10 | 27/0/0/0/73 |

## ipo_readiness_program

Tasks 20, edges 56, longest chain 6, mean out-degree 2.80 (max 6), roots 4, ready set mean 2.8 / max 6 over steps 0-15, workers 16, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| PCAOB Auditor Engagement | 0 | 15/0/0/85 | +0.00 / +0.00 / +0.00 | 18/0/0/82 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Financial Statement Preparation | 0 | 15/0/0/85 | +0.00 / +0.00 / +0.00 | 18/0/0/82 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Non-GAAP Reconciliations | 0 | 15/0/0/85 | +0.00 / +0.00 / +0.00 | 18/0/0/82 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Comfort Letter Framework | 0 | 15/0/0/85 | +0.00 / +0.00 / +0.00 | 18/0/0/82 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Independent Director Recruitment | 4 | 15/21/0/65 | +0.35 / +0.02 / +0.00 | 18/13/0/69 | +0.04 / +0.00 / +0.00 | +0.31 / +0.14 | 51/0/0/0/49 |
| Board Committee Formation | 4 | 15/21/0/64 | +0.34 / +0.03 / +0.00 | 18/13/0/69 | +0.04 / +0.00 / +0.00 | +0.29 / +0.10 | 51/0/0/0/49 |
| Governance Documentation | 4 | 15/20/0/65 | +0.33 / +0.02 / +0.00 | 18/12/0/70 | +0.04 / +0.00 / +0.00 | +0.29 / +0.13 | 49/0/0/0/51 |
| Business Description | 4 | 15/19/0/66 | +0.33 / +0.00 / +0.00 | 18/12/0/70 | +0.02 / +0.00 / +0.00 | +0.30 / +0.10 | 49/0/0/0/51 |
| Risk Factors Documentation | 4 | 15/19/0/66 | +0.33 / +0.00 / +0.00 | 18/12/0/70 | +0.02 / +0.00 / +0.00 | +0.28 / +0.10 | 50/0/0/0/50 |
| MD&A Preparation | 4 | 15/19/0/67 | +0.32 / +0.00 / +0.00 | 18/12/0/70 | +0.03 / +0.00 / +0.00 | +0.28 / +0.11 | 50/0/0/0/50 |
| SOX 302 Controls | 7 | 15/24/45/17 | +0.00 / +0.56 / +0.00 | 18/26/28/28 | +0.73 / +0.07 / +0.00 | +0.36 / +0.60 | 0/95/0/0/5 |
| ICFR Documentation | 7 | 15/23/45/17 | +0.00 / +0.54 / +0.00 | 18/25/28/28 | +0.71 / +0.06 / +0.00 | +0.37 / +0.63 | 0/95/0/0/5 |
| Legal Opinion Preparation | 7 | 15/27/41/17 | +0.00 / +0.62 / +0.03 | 18/31/26/25 | +0.80 / +0.09 / +0.00 | +0.39 / +0.62 | 0/94/0/0/6 |
| EDGAR Filing Preparation | 7 | 15/27/41/17 | +0.00 / +0.61 / +0.04 | 18/31/26/26 | +0.79 / +0.10 / +0.00 | +0.37 / +0.63 | 0/94/0/0/6 |
| Securities Law Compliance Review | 7 | 15/27/41/17 | +0.00 / +0.60 / +0.03 | 18/30/26/26 | +0.78 / +0.09 / +0.00 | +0.37 / +0.65 | 0/94/0/0/6 |
| Exchange Listing Preparation | 9 | 15/0/74/12 | +0.00 / +0.04 / +0.28 | 18/5/64/13 | +0.00 / +0.76 / +0.00 | +0.00 / +0.27 | 0/95/0/0/5 |
| Marketing & Communications Strategy | 10 | 15/0/74/11 | +0.00 / +0.00 / +0.47 | 18/1/71/9 | +0.00 / +0.83 / +0.05 | +0.00 / +0.08 | 0/0/94/0/6 |
| Management Presentations | 10 | 15/0/74/12 | +0.00 / +0.00 / +0.45 | 18/1/69/13 | +0.00 / +0.48 / +0.25 | +0.00 / +0.02 | 0/0/95/0/5 |
| Data Room Preparation | 10 | 15/0/74/12 | +0.00 / +0.00 / +0.45 | 18/1/69/13 | +0.00 / +0.49 / +0.26 | +0.00 / +0.02 | 0/0/95/0/5 |
| SEC Submission & Review Coordination | 19 | 15/0/85/0 | +0.00 / +0.00 / +0.00 | 18/0/82/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |

## legal_contract_negotiation

Tasks 18, edges 48, longest chain 5, mean out-degree 2.67 (max 5), roots 3, ready set mean 2.2 / max 5 over steps 0-15, workers 11, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Use Case & Data Mapping | 0 | 26/0/0/74 | +0.00 / +0.00 / +0.00 | 24/0/0/76 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Stakeholder Register | 0 | 26/0/0/74 | +0.00 / +0.00 / +0.00 | 24/0/0/76 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Critical Issues List | 0 | 26/0/0/74 | +0.00 / +0.00 / +0.00 | 24/0/0/76 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| MSA Redlines | 3 | 26/0/0/74 | +0.00 / +0.00 / +0.00 | 24/0/0/76 | +0.00 / +0.00 / +0.00 | +0.10 / +0.01 | 20/0/0/0/80 |
| DPA Redlines | 3 | 26/0/0/74 | +0.00 / +0.00 / +0.00 | 24/0/0/76 | +0.00 / +0.00 / +0.00 | +0.09 / +0.01 | 20/0/0/0/80 |
| Security Schedule | 3 | 26/0/0/74 | +0.00 / +0.00 / +0.00 | 24/0/0/76 | +0.00 / +0.00 / +0.00 | +0.07 / +0.02 | 20/0/0/0/80 |
| Privacy Review | 6 | 26/46/0/28 | +0.98 / +0.16 / +0.00 | 24/29/0/47 | +0.40 / +0.00 / +0.00 | +0.50 / +0.42 | 11/60/0/0/28 |
| Security Review | 6 | 26/46/0/28 | +0.98 / +0.17 / +0.00 | 24/29/0/47 | +0.41 / +0.00 / +0.00 | +0.48 / +0.38 | 11/60/0/0/28 |
| Finance & Commercial | 6 | 26/46/0/29 | +0.98 / +0.13 / +0.00 | 24/29/0/48 | +0.38 / +0.00 / +0.00 | +0.46 / +0.41 | 11/60/0/0/28 |
| Legal Final Review | 6 | 26/46/0/28 | +0.97 / +0.14 / +0.00 | 24/29/0/47 | +0.39 / +0.00 / +0.00 | +0.50 / +0.41 | 11/60/0/0/28 |
| Round 1 – Issue Table | 10 | 26/0/62/12 | +0.00 / +0.00 / +0.20 | 24/16/39/21 | +0.00 / +0.53 / +0.00 | +0.00 / +0.07 | 0/11/60/0/28 |
| Round 2 – Concessions | 10 | 26/0/62/12 | +0.00 / +0.00 / +0.20 | 24/16/39/21 | +0.00 / +0.54 / +0.00 | +0.00 / +0.06 | 0/11/60/0/28 |
| Round 3 – Final Clean‑up | 10 | 26/0/62/12 | +0.00 / +0.00 / +0.20 | 24/16/39/21 | +0.00 / +0.51 / +0.00 | +0.00 / +0.06 | 0/11/60/0/28 |
| Signature Package | 13 | 26/0/62/12 | +0.00 / +0.00 / +0.00 | 24/0/56/20 | +0.00 / +0.00 / +0.52 | +0.00 / +0.00 | 0/0/11/60/28 |
| Obligations Tracker | 13 | 26/0/62/12 | +0.00 / +0.00 / +0.00 | 24/0/56/20 | +0.00 / +0.00 / +0.53 | +0.00 / +0.00 | 0/0/11/60/28 |
| Records & Archive | 13 | 26/0/62/12 | +0.00 / +0.00 / +0.00 | 24/0/56/20 | +0.00 / +0.00 / +0.53 | +0.00 / +0.00 | 0/0/11/60/28 |
| Negotiation Playbook & Policy Alignment | 3 | 26/3/0/71 | +0.05 / +0.00 / +0.00 | 24/2/0/74 | +0.01 / +0.00 / +0.00 | +0.12 / +0.05 | 20/0/0/0/80 |
| Data Room Setup | 3 | 26/3/0/71 | +0.04 / +0.00 / +0.00 | 24/2/0/74 | +0.01 / +0.00 / +0.00 | +0.15 / +0.05 | 20/0/0/0/80 |

## legal_global_data_breach

Tasks 29, edges 77, longest chain 11, mean out-degree 2.66 (max 7), roots 4, ready set mean 2.3 / max 6 over steps 0-15, workers 12, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Incident Ticket & Severity | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Privilege & Counsel Engagement | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Legal Hold Issuance | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Initial Fact Pattern | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| System Snapshots & Images | 4 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.06 / +0.00 | 0/0/0/0/100 |
| Log & Artifact Collection | 4 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.04 / +0.00 | 0/0/0/0/100 |
| Chain of Custody Ledger | 4 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.05 / +0.00 | 0/0/0/0/100 |
| Attack Vector Hypotheses | 7 | 20/34/0/46 | +0.00 / +0.00 / +0.00 | 12/21/0/67 | +0.00 / +0.00 / +0.00 | +0.22 / +0.17 | 0/0/0/0/100 |
| Impacted Systems & Accounts | 7 | 20/33/0/47 | +0.00 / +0.00 / +0.00 | 12/21/0/67 | +0.00 / +0.00 / +0.00 | +0.24 / +0.14 | 0/0/0/0/100 |
| Event Timeline | 7 | 20/33/0/47 | +0.00 / +0.00 / +0.00 | 12/21/0/67 | +0.00 / +0.00 / +0.00 | +0.23 / +0.13 | 0/0/0/0/100 |
| Data Subjects & Categories | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.34 | 12/31/25/31 | +0.00 / +0.51 / +0.00 | +0.00 / +0.17 | 0/0/0/0/100 |
| Residency & Cross‑Border Transfers | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.34 | 12/31/25/31 | +0.00 / +0.50 / +0.00 | +0.00 / +0.15 | 0/0/0/0/100 |
| Volume Estimation | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.34 | 12/31/25/31 | +0.00 / +0.49 / +0.00 | +0.00 / +0.17 | 0/0/0/0/100 |
| Regulator Matrix | 13 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.78 | +0.00 / +0.00 | 0/0/0/0/100 |
| Contractual Notices | 13 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.81 | +0.00 / +0.00 | 0/0/0/0/100 |
| Notification Content Checklist | 13 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.80 | +0.00 / +0.00 | 0/0/0/0/100 |
| Access Revocation & Key Rotation | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.34 | 12/31/25/31 | +0.00 / +0.51 / +0.04 | +0.00 / +0.17 | 0/0/0/0/100 |
| Patching & Hardening | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.32 | 12/31/25/31 | +0.00 / +0.49 / +0.04 | +0.00 / +0.16 | 0/0/0/0/100 |
| Persistence Hunt | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.33 | 12/31/25/31 | +0.00 / +0.49 / +0.03 | +0.00 / +0.16 | 0/0/0/0/100 |
| Regulator Notifications Drafts | 16 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Customer/Partner Notice Drafts | 16 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Internal/Press Brief | 16 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Vendor & Third‑Party Coordination | 16 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Notifications Dispatch & Tracking | 22 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Remediation & Security Enhancements | 13 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.50 | +0.00 / +0.00 | 0/0/0/0/100 |
| Recordkeeping & DPIA/ROPA Updates | 23 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Post‑Incident Report (Privileged) | 25 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Board Briefing & Decisions | 26 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Lessons Learned & Playbook Updates | 27 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |

## legal_litigation_ediscovery

Tasks 10, edges 18, longest chain 4, mean out-degree 1.80 (max 3), roots 3, ready set mean 1.1 / max 3 over steps 0-15, workers 5, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Custodian Interviews | 0 | 40/0/0/60 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Hold Notices | 0 | 40/0/0/60 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Search Strategy | 0 | 40/0/0/60 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Forensic Collection | 3 | 40/0/0/60 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.01 / +0.00 | 0/0/0/0/100 |
| Processing | 3 | 40/0/0/60 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| ECA | 5 | 40/13/0/47 | +0.33 / +0.00 / +0.00 | 25/8/0/67 | +0.00 / +0.00 / +0.00 | +0.17 / +0.05 | 65/0/0/0/35 |
| TAR Setup & Training | 5 | 40/13/0/47 | +0.33 / +0.00 / +0.00 | 25/8/0/67 | +0.00 / +0.00 / +0.00 | +0.15 / +0.04 | 67/0/0/0/33 |
| Privilege & Responsiveness Coding | 5 | 40/14/0/46 | +0.34 / +0.00 / +0.00 | 25/9/0/66 | +0.00 / +0.00 / +0.00 | +0.19 / +0.03 | 68/0/0/0/32 |
| Redactions & QC | 8 | 40/20/20/20 | +0.00 / +0.00 / +0.00 | 25/12/12/50 | +0.50 / +0.00 / +0.00 | +0.06 / +0.10 | 0/100/0/0/0 |
| Load Files & Metadata | 8 | 40/20/20/20 | +0.00 / +0.00 / +0.00 | 25/12/12/50 | +0.50 / +0.00 / +0.00 | +0.06 / +0.13 | 0/100/0/0/0 |

## legal_m_and_a

Tasks 16, edges 28, longest chain 10, mean out-degree 1.75 (max 4), roots 2, ready set mean 1.3 / max 4 over steps 0-15, workers 23, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Stakeholder Kickoff & Deal Memo v0 | 0 | 40/0/0/60 | +0.00 / +0.00 / +0.00 | 47/0/0/53 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Dataroom Structure & Permissions | 0 | 40/0/0/60 | +0.00 / +0.00 / +0.00 | 47/0/0/53 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Authority & Governance Readiness | 2 | 40/0/0/60 | +0.00 / +0.00 / +0.00 | 47/0/0/53 | +0.00 / +0.00 / +0.00 | +0.04 / +0.00 | 0/0/0/0/100 |
| Diligence Scope & RFI Program | 2 | 40/0/0/60 | +0.00 / +0.00 / +0.00 | 47/0/0/53 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Financial Diligence – QoE & Working Capital | 3 | 40/5/0/55 | +0.13 / +0.00 / +0.00 | 47/3/0/50 | +0.00 / +0.00 / +0.00 | +0.14 / +0.03 | 38/0/0/0/62 |
| Legal Diligence – Corporate, Equity, & Litigation | 3 | 40/5/0/55 | +0.11 / +0.00 / +0.00 | 47/3/0/50 | +0.00 / +0.00 / +0.00 | +0.13 / +0.03 | 36/0/0/0/64 |
| Legal Diligence – Material Contracts, IP, & Privacy | 3 | 40/5/0/55 | +0.12 / +0.00 / +0.00 | 47/3/0/50 | +0.00 / +0.00 / +0.00 | +0.12 / +0.02 | 38/0/0/0/62 |
| Regulatory & Antitrust Assessment (HSR/CFIUS) | 3 | 40/5/0/55 | +0.12 / +0.00 / +0.00 | 47/3/0/50 | +0.00 / +0.00 / +0.00 | +0.16 / +0.01 | 36/0/0/0/64 |
| Deal Structure & Tax Planning | 7 | 40/0/10/50 | +0.00 / +0.00 / +0.00 | 47/0/6/47 | +0.00 / +0.00 / +0.00 | +0.01 / +0.02 | 0/100/0/0/0 |
| Financing Workstream (Debt/RWI) | 8 | 40/10/10/40 | +0.00 / +0.26 / +0.00 | 47/12/6/34 | +0.00 / +0.00 / +0.00 | +0.01 / +0.13 | 0/38/62/0/0 |
| Drafting – SPA and Schedules (v1) | 8 | 40/10/10/40 | +0.00 / +0.26 / +0.00 | 47/12/6/34 | +0.00 / +0.00 / +0.00 | +0.02 / +0.12 | 0/67/33/0/0 |
| Negotiation & Redlines | 9 | 40/0/20/40 | +0.00 / +0.00 / +0.00 | 47/0/19/34 | +0.00 / +0.23 / +0.00 | +0.00 / +0.04 | 0/0/67/33/0 |
| Regulatory Filings (HSR/CFIUS) | 10 | 40/0/20/40 | +0.00 / +0.00 / +0.26 | 47/0/19/34 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/36/51/12/0 |
| Closing Mechanics & Bring-Down Diligence | 12 | 40/0/20/40 | +0.00 / +0.00 / +0.00 | 47/0/19/34 | +0.00 / +0.00 / +0.23 | +0.00 / +0.00 | 0/0/66/34/0 |
| Signing & Closing | 13 | 40/0/20/40 | +0.00 / +0.00 / +0.00 | 47/0/19/34 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Post-Closing & Day-1 Integration Readiness | 14 | 40/0/20/40 | +0.00 / +0.00 / +0.00 | 47/0/19/34 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |

## marketing_campaign

Tasks 37, edges 131, longest chain 7, mean out-degree 3.54 (max 10), roots 4, ready set mean 2.5 / max 7 over steps 0-15, workers 29, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| TAM/SAM/SOM & Segment Prioritization | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Persona & JTBD Interviews | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Competitive & Claims Landscape | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Channel Benchmarking | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Value Proposition Ladder | 4 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.06 / +0.00 | 0/0/0/0/100 |
| Claims Substantiation Matrix | 4 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.04 / +0.00 | 0/0/0/0/100 |
| Brand & Tone Guidelines | 4 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.05 / +0.00 | 0/0/0/0/100 |
| Paid Media Mix & Caps | 7 | 0/55/0/45 | +0.00 / +0.20 / +0.00 | 11/35/0/54 | +0.39 / +0.00 / +0.00 | +0.36 / +0.35 | 0/0/0/0/100 |
| Owned/Earned Plan | 7 | 0/57/0/43 | +0.00 / +0.22 / +0.00 | 11/36/0/53 | +0.43 / +0.00 / +0.00 | +0.37 / +0.35 | 0/0/0/0/100 |
| Experimentation Plan | 7 | 0/56/0/44 | +0.00 / +0.20 / +0.00 | 11/35/0/54 | +0.39 / +0.00 / +0.00 | +0.33 / +0.31 | 0/0/0/0/100 |
| Concepts & Storyboards | 10 | 0/0/78/22 | +0.00 / +0.00 / +0.60 | 11/17/49/22 | +0.00 / +0.77 / +0.14 | +0.00 / +0.19 | 0/0/0/0/100 |
| Production & Adaptations | 10 | 0/0/78/22 | +0.00 / +0.00 / +0.58 | 11/18/49/22 | +0.00 / +0.75 / +0.14 | +0.00 / +0.19 | 0/0/0/0/100 |
| Accessibility Pass | 10 | 0/0/78/22 | +0.00 / +0.00 / +0.58 | 11/17/49/23 | +0.00 / +0.74 / +0.12 | +0.00 / +0.19 | 0/0/0/0/100 |
| Landing Page & Calculator | 10 | 0/0/78/22 | +0.00 / +0.00 / +0.61 | 11/17/49/22 | +0.00 / +0.78 / +0.13 | +0.00 / +0.19 | 0/0/0/0/100 |
| Consent & Preference Center | 10 | 0/0/78/22 | +0.00 / +0.00 / +0.59 | 11/17/49/23 | +0.00 / +0.75 / +0.13 | +0.00 / +0.19 | 0/0/0/0/100 |
| Analytics & Event Schema | 10 | 0/0/78/22 | +0.00 / +0.00 / +0.61 | 11/17/49/22 | +0.00 / +0.76 / +0.14 | +0.00 / +0.19 | 0/0/0/0/100 |
| Scoring & Enrichment | 13 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.98 | +0.00 / +0.00 | 0/0/0/0/100 |
| Routing & SLAs | 13 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.98 | +0.00 / +0.00 | 0/0/0/0/100 |
| Dashboards | 13 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.98 | +0.00 / +0.00 | 0/0/0/0/100 |
| Press Kit & Embargo Plan | 7 | 0/55/0/45 | +0.00 / +0.20 / +0.02 | 11/36/0/53 | +0.38 / +0.03 / +0.01 | +0.38 / +0.36 | 0/0/0/0/100 |
| Briefings & Coverage Tracker | 7 | 0/56/0/44 | +0.00 / +0.19 / +0.02 | 11/36/0/52 | +0.40 / +0.03 / +0.01 | +0.34 / +0.35 | 0/0/0/0/100 |
| Event Kit & Staffing | 16 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Webinar Production | 16 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Partner Asset Pack | 13 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.98 | +0.00 / +0.00 | 0/0/0/0/100 |
| Joint Campaigns | 13 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.97 | +0.00 / +0.00 | 0/0/0/0/100 |
| Platform Setup & QA | 13 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.98 | +0.00 / +0.00 | 0/0/0/0/100 |
| Go‑Live | 13 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.98 | +0.00 / +0.00 | 0/0/0/0/100 |
| Drip & Trigger Design | 16 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Deliverability & Compliance | 16 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| KPI Spec & UTM Governance | 13 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.98 | +0.00 / +0.00 | 0/0/0/0/100 |
| Executive Dashboard | 13 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.98 | +0.00 / +0.00 | 0/0/0/0/100 |
| Test Execution | 20 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Scale & Rollout | 20 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Survey Fielding | 15 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Analysis & Readout | 15 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Executive Readouts & Decision Memos | 15 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Post‑Campaign Review & Learnings | 23 | 0/0/78/22 | +0.00 / +0.00 / +0.00 | 11/0/67/21 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |

## mnc_workforce_restructuring

Tasks 33, edges 109, longest chain 13, mean out-degree 3.30 (max 7), roots 4, ready set mean 1.9 / max 4 over steps 0-15, workers 12, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Executive Alignment | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Privilege & Records Protocol | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| SSOT & Version Control | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Risk/Issue Log | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Data Quality & Minimization | 4 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.06 / +0.00 | 0/0/0/0/100 |
| Union/Works Council Coverage Map | 4 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.04 / +0.00 | 0/0/0/0/100 |
| Visa/Immigration Flags | 4 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 12/0/0/88 | +0.00 / +0.00 / +0.00 | +0.05 / +0.00 | 0/0/0/0/100 |
| Criteria Definition & Sources | 7 | 20/34/0/46 | +0.00 / +0.00 / +0.00 | 12/21/0/67 | +0.00 / +0.00 / +0.00 | +0.22 / +0.17 | 0/0/0/0/100 |
| Calibration & Manager Training | 7 | 20/33/0/47 | +0.00 / +0.00 / +0.00 | 12/21/0/67 | +0.00 / +0.00 / +0.00 | +0.24 / +0.14 | 0/0/0/0/100 |
| Adverse‑Impact Test Plan | 7 | 20/33/0/47 | +0.00 / +0.00 / +0.00 | 12/21/0/67 | +0.00 / +0.00 / +0.00 | +0.23 / +0.13 | 0/0/0/0/100 |
| US WARN & mini‑WARN Matrix | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/28/25/34 | +0.00 / +0.26 / +0.00 | +0.00 / +0.13 | 0/0/0/0/100 |
| EU Collective Redundancies | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/28/25/35 | +0.00 / +0.24 / +0.00 | +0.00 / +0.16 | 0/0/0/0/100 |
| UK Collective Consultation | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/28/25/34 | +0.00 / +0.26 / +0.00 | +0.00 / +0.13 | 0/0/0/0/100 |
| Redeployment & Vacancy Freeze Plan | 10 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/28/25/34 | +0.00 / +0.24 / +0.00 | +0.00 / +0.14 | 0/0/0/0/100 |
| Statutory Overlays | 13 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.24 | +0.00 / +0.00 | 0/0/0/0/100 |
| Enhanced Package & Eligibility | 13 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.26 | +0.00 / +0.00 | 0/0/0/0/100 |
| Outplacement & EAP | 13 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.26 | +0.00 / +0.00 | 0/0/0/0/100 |
| Information Pack | 16 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Minutes & Responses | 16 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Authority Notifications | 16 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Decision Logs | 19 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Adverse‑Impact Test & Remediation | 19 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Legal/HR QA | 19 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Jurisdictional Templates | 22 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Separation Agreements | 22 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Authority Notice Forms | 22 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Communications & Day‑Of Playbooks | 25 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Payroll, Benefits & HRIS Updates | 25 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Access & Asset Management | 26 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Execution Control Room | 28 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Grievances & Appeals Handling | 29 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Regulator Filings & Confirmations | 25 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Post‑Action Audit & Lessons Learned | 31 | 20/0/40/40 | +0.00 / +0.00 / +0.00 | 12/0/62/25 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |

## orsa

Tasks 25, edges 66, longest chain 10, mean out-degree 2.64 (max 6), roots 3, ready set mean 2.4 / max 6 over steps 0-15, workers 22, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Charter & Roles | 0 | 37/0/0/63 | +0.00 / +0.00 / +0.00 | 24/0/0/76 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Proportionality Assessment | 0 | 37/0/0/63 | +0.00 / +0.00 / +0.00 | 24/0/0/76 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Calendar & Milestones | 0 | 37/0/0/63 | +0.00 / +0.00 / +0.00 | 24/0/0/76 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Model Inventory & Ratings Map | 3 | 37/9/0/54 | +0.18 / +0.00 / +0.00 | 24/6/0/70 | +0.00 / +0.00 / +0.00 | +0.18 / +0.05 | 33/0/0/0/67 |
| Data Lineage & Controls | 3 | 37/10/0/53 | +0.19 / +0.00 / +0.00 | 24/6/0/70 | +0.00 / +0.00 / +0.00 | +0.22 / +0.06 | 35/0/0/0/65 |
| Validation & Challenger Plan | 3 | 37/9/0/54 | +0.17 / +0.00 / +0.00 | 24/6/0/70 | +0.00 / +0.00 / +0.00 | +0.20 / +0.08 | 34/0/0/0/66 |
| Metrics & Limits | 3 | 37/6/0/56 | +0.16 / +0.00 / +0.00 | 24/4/0/72 | +0.00 / +0.00 / +0.00 | +0.17 / +0.04 | 32/0/0/0/68 |
| Early‑Warning Indicators | 3 | 37/7/0/56 | +0.16 / +0.00 / +0.00 | 24/4/0/72 | +0.00 / +0.00 / +0.00 | +0.12 / +0.03 | 33/0/0/0/67 |
| Material Risk Register | 3 | 37/7/0/56 | +0.16 / +0.00 / +0.00 | 24/4/0/72 | +0.00 / +0.00 / +0.00 | +0.17 / +0.03 | 33/0/0/0/67 |
| Portfolio Deep‑Dive | 6 | 37/24/16/23 | +0.99 / +0.00 / +0.00 | 24/15/10/51 | +0.23 / +0.00 / +0.00 | +0.42 / +0.34 | 6/79/0/0/16 |
| Operational & Cyber Risk Scan | 6 | 37/24/16/23 | +0.99 / +0.00 / +0.00 | 24/15/10/51 | +0.26 / +0.00 / +0.00 | +0.41 / +0.34 | 6/79/0/0/16 |
| Macro & Rate Paths | 11 | 37/0/44/18 | +0.00 / +0.00 / +0.12 | 24/25/28/23 | +0.00 / +0.35 / +0.00 | +0.00 / +0.09 | 0/81/19/0/0 |
| Idiosyncratic & Climate Overlays | 11 | 37/0/44/18 | +0.00 / +0.00 / +0.12 | 24/24/28/24 | +0.00 / +0.36 / +0.00 | +0.00 / +0.08 | 0/81/19/0/0 |
| Severe but Plausible Calibration | 11 | 37/0/44/18 | +0.00 / +0.00 / +0.12 | 24/24/28/24 | +0.00 / +0.34 / +0.00 | +0.00 / +0.08 | 0/81/19/0/0 |
| Credit Loss Projection | 14 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.39 | +0.00 / +0.00 | 0/0/81/19/0 |
| IRRBB & NII/EVE Sensitivity | 14 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.39 | +0.00 / +0.00 | 0/0/81/19/0 |
| Liquidity Profile & Contingency Funding Plan | 14 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.40 | +0.00 / +0.00 | 0/0/81/19/0 |
| Operational Risk Assessment | 8 | 37/0/41/22 | +0.00 / +0.14 / +0.12 | 24/23/26/27 | +1.00 / +0.36 / +0.00 | +0.01 / +0.34 | 0/6/79/0/16 |
| Capital Adequacy & Buffer Policy | 17 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/6/94/0 |
| Model Validation & Use‑Test (SR 11‑7) | 16 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/81/0/19/0 |
| Control Testing & Audit Trail | 17 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/81/19/0 |
| Management Actions & Recovery Options | 19 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Internal Risk & Solvency Assessment Report | 22 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Board Review & Approval | 23 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Stakeholder Communication & Filing Readiness | 24 | 37/0/44/18 | +0.00 / +0.00 / +0.00 | 24/0/58/18 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |

## pharmaceutical_product_launch

Tasks 23, edges 56, longest chain 6, mean out-degree 2.43 (max 7), roots 5, ready set mean 3.9 / max 10 over steps 0-15, workers 17, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Quality Module (M3) | 0 | 18/0/0/82 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.03 / +0.00 | 2/0/0/0/98 |
| Nonclinical Module (M4) | 0 | 18/0/0/82 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.02 / +0.00 | 3/0/0/0/97 |
| Clinical Module (M5) | 0 | 18/0/0/82 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.04 / +0.01 | 2/0/0/0/98 |
| Equipment Qualification (IQ/OQ/PQ) | 3 | 18/27/0/55 | +0.53 / +0.00 / +0.00 | 11/17/0/72 | +0.03 / +0.00 / +0.00 | +0.42 / +0.22 | 48/8/0/0/43 |
| Process Validation Batches | 3 | 18/27/0/55 | +0.52 / +0.00 / +0.00 | 11/17/0/72 | +0.02 / +0.00 / +0.00 | +0.37 / +0.18 | 49/8/0/0/43 |
| Analytical Method Validation | 3 | 18/27/0/55 | +0.52 / +0.00 / +0.00 | 11/17/0/72 | +0.03 / +0.00 / +0.00 | +0.42 / +0.21 | 48/8/0/0/44 |
| Critical Quality Attributes (CQAs) | 6 | 18/17/48/17 | +0.09 / +0.73 / +0.36 | 11/39/30/20 | +0.95 / +0.50 / +0.01 | +0.27 / +0.64 | 3/78/8/0/12 |
| Design Space Definition | 6 | 18/17/48/17 | +0.08 / +0.73 / +0.36 | 11/38/30/21 | +0.94 / +0.49 / +0.01 | +0.28 / +0.65 | 3/78/8/0/12 |
| Control Strategy | 6 | 18/17/48/17 | +0.09 / +0.74 / +0.36 | 11/38/30/21 | +0.95 / +0.51 / +0.01 | +0.26 / +0.63 | 3/78/8/0/12 |
| Lifecycle Management Plan | 6 | 18/17/48/17 | +0.09 / +0.73 / +0.37 | 11/38/30/21 | +0.95 / +0.50 / +0.01 | +0.27 / +0.67 | 3/78/8/0/12 |
| Risk Management Plan (RMP) | 0 | 18/0/0/82 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.02 / +0.00 | 0/0/0/0/100 |
| Safety Database & Reporting System | 0 | 18/0/0/82 | +0.00 / +0.00 / +0.00 | 11/0/0/89 | +0.00 / +0.00 / +0.00 | +0.01 / +0.00 | 0/0/0/0/100 |
| Serialization & Track-and-Trace | 6 | 18/17/48/17 | +0.09 / +0.73 / +0.36 | 11/38/30/21 | +0.94 / +0.49 / +0.02 | +0.27 / +0.63 | 3/78/8/0/12 |
| Cold-Chain Validation | 6 | 18/17/48/17 | +0.09 / +0.73 / +0.34 | 11/38/30/21 | +0.95 / +0.48 / +0.02 | +0.26 / +0.64 | 3/78/8/0/12 |
| Distribution Partner Qualification | 6 | 18/17/48/17 | +0.09 / +0.73 / +0.36 | 11/38/30/21 | +0.95 / +0.49 / +0.02 | +0.27 / +0.65 | 3/78/8/0/12 |
| Health Technology Assessment (HTA) | 2 | 18/25/0/57 | +0.36 / +0.07 / +0.03 | 11/18/0/71 | +0.09 / +0.04 / +0.00 | +0.36 / +0.20 | 47/0/0/0/53 |
| Payer Value Dossiers | 2 | 18/26/0/56 | +0.36 / +0.08 / +0.03 | 11/19/0/70 | +0.10 / +0.04 / +0.00 | +0.36 / +0.20 | 47/0/0/0/53 |
| Pricing Strategy & Models | 2 | 18/25/0/57 | +0.37 / +0.08 / +0.03 | 11/18/0/70 | +0.10 / +0.04 / +0.00 | +0.38 / +0.23 | 46/0/0/0/54 |
| Early Access Programs | 2 | 18/26/0/56 | +0.38 / +0.08 / +0.03 | 11/19/0/70 | +0.10 / +0.04 / +0.00 | +0.38 / +0.23 | 49/0/0/0/51 |
| Regulatory Submission & Review Management | 16 | 18/0/71/11 | +0.00 / +0.00 / +0.00 | 11/0/81/8 | +0.00 / +0.00 / +0.79 | +0.00 / +0.00 | 0/92/0/8/0 |
| Commercial Team Training & Certification | 20 | 18/0/71/11 | +0.00 / +0.00 / +0.00 | 11/0/81/8 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/3/89/8/0 |
| Launch Inventory & Distribution Staging | 20 | 18/0/71/11 | +0.00 / +0.00 / +0.00 | 11/0/81/8 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/3/89/8/0 |
| Final Governance & Launch Authorization | 22 | 18/0/71/11 | +0.00 / +0.00 / +0.00 | 11/0/81/8 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/3/97/0 |

## supply_chain_planning

Tasks 22, edges 56, longest chain 8, mean out-degree 2.55 (max 10), roots 3, ready set mean 3.4 / max 8 over steps 0-15, workers 11, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Historical & Seasonality Analysis | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 1/0/0/99 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Bookings Pipeline & Cancellations | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 1/0/0/99 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Disruption & Weather Signals | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 1/0/0/99 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Vessel Slot Allocation | 3 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 1/0/0/99 | +0.00 / +0.00 / +0.00 | +0.03 / +0.00 | 0/0/0/0/100 |
| Yard/Warehouse Throughput | 3 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 1/0/0/99 | +0.00 / +0.00 / +0.00 | +0.01 / +0.00 | 0/0/0/0/100 |
| Rail/Road Allocation | 3 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 1/0/0/99 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Suez Transit Slot & Convoy Planning | 6 | 0/75/0/25 | +0.88 / +0.38 / +0.02 | 1/56/0/42 | +0.50 / +0.05 / +0.00 | +0.61 / +0.53 | 100/0/0/0/0 |
| Vessel ETA & Rotation Alignment | 7 | 0/13/75/11 | +0.00 / +0.91 / +0.42 | 1/25/56/17 | +0.95 / +0.58 / +0.01 | +0.36 / +0.76 | 0/100/0/0/0 |
| Data Validation & HS Codes | 6 | 0/76/0/24 | +0.88 / +0.40 / +0.08 | 1/59/0/40 | +0.52 / +0.14 / +0.00 | +0.54 / +0.50 | 100/0/0/0/0 |
| Pre-Arrival/Advance Filing | 6 | 0/77/0/23 | +0.88 / +0.43 / +0.09 | 1/60/0/39 | +0.54 / +0.15 / +0.00 | +0.56 / +0.53 | 100/0/0/0/0 |
| Certificates & Permits | 6 | 0/76/0/24 | +0.88 / +0.41 / +0.08 | 1/58/0/40 | +0.52 / +0.12 / +0.00 | +0.58 / +0.51 | 100/0/0/0/0 |
| Dangerous Goods (DG) Screening | 9 | 0/0/98/1 | +0.00 / +1.00 / +0.76 | 1/6/87/6 | +0.00 / +0.88 / +0.28 | +0.03 / +0.41 | 0/100/0/0/0 |
| Equipment & Container Repositioning | 6 | 0/76/0/24 | +0.87 / +0.41 / +0.11 | 1/59/0/40 | +0.52 / +0.15 / +0.02 | +0.53 / +0.52 | 100/0/0/0/0 |
| Intermodal & Drayage Allocation | 8 | 0/0/89/11 | +0.00 / +1.00 / +0.87 | 1/4/81/14 | +0.00 / +0.94 / +0.40 | +0.06 / +0.48 | 0/0/100/0/0 |
| Yard & Warehouse Plan | 6 | 0/75/0/25 | +0.87 / +0.39 / +0.10 | 1/58/0/40 | +0.51 / +0.15 / +0.01 | +0.56 / +0.50 | 100/0/0/0/0 |
| Bunker Fuel & Emissions Plan | 6 | 0/74/0/26 | +0.86 / +0.39 / +0.10 | 1/58/0/41 | +0.49 / +0.15 / +0.02 | +0.58 / +0.53 | 100/0/0/0/0 |
| Customer Bookings & SLA Matrix | 6 | 0/74/0/26 | +0.87 / +0.40 / +0.10 | 1/58/0/41 | +0.50 / +0.15 / +0.00 | +0.54 / +0.46 | 100/0/0/0/0 |
| Risk & Contingency Planning | 7 | 0/13/75/12 | +0.00 / +0.90 / +0.43 | 1/25/56/18 | +0.94 / +0.58 / +0.08 | +0.36 / +0.76 | 0/100/0/0/0 |
| Execution Control Tower Setup | 11 | 0/0/99/1 | +0.00 / +0.00 / +0.27 | 1/0/96/3 | +0.00 / +1.00 / +0.86 | +0.00 / +0.03 | 0/100/0/0/0 |
| Gate-In & Cutoff Management | 10 | 0/0/100/0 | +0.00 / +0.00 / +0.81 | 1/3/92/4 | +0.00 / +0.94 / +0.35 | +0.00 / +0.20 | 0/100/0/0/0 |
| Daily Operations & Exception Handling | 17 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 1/0/99/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/100/0/0 |
| KPI Review & Post-Mortem | 18 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 1/0/99/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |

## tech_company_acquisition

Tasks 32, edges 102, longest chain 6, mean out-degree 3.19 (max 7), roots 6, ready set mean 2.6 / max 7 over steps 0-15, workers 16, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Software Architecture Analysis | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.01 / +0.00 | 0/0/0/0/100 |
| Code Quality & Technical Debt Assessment | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.01 / +0.00 | 0/0/0/0/100 |
| Cybersecurity & Infrastructure Audit | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| SaaS Metrics Validation | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Customer Contract Analysis | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Operational Workflow Assessment | 0 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Antitrust & HSR Filing Preparation | 6 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.08 / +0.02 | 51/0/0/0/49 |
| Data Privacy & Licensing Compliance | 6 | 20/0/0/80 | +0.00 / +0.00 / +0.00 | 25/0/0/75 | +0.00 / +0.00 / +0.00 | +0.07 / +0.02 | 49/0/0/0/51 |
| Governance Structure Definition | 8 | 20/45/0/35 | +0.00 / +0.26 / +0.00 | 25/28/0/47 | +0.51 / +0.00 / +0.00 | +0.19 / +0.31 | 0/100/0/0/0 |
| Cross-Functional Team Formation | 8 | 20/45/0/35 | +0.00 / +0.26 / +0.00 | 25/28/0/47 | +0.51 / +0.00 / +0.00 | +0.17 / +0.29 | 0/100/0/0/0 |
| Project Management Infrastructure | 8 | 20/45/0/35 | +0.00 / +0.24 / +0.00 | 25/28/0/47 | +0.50 / +0.00 / +0.00 | +0.20 / +0.27 | 0/100/0/0/0 |
| Platform Compatibility Assessment | 11 | 20/0/60/20 | +0.00 / +0.00 / +0.69 | 25/15/38/23 | +0.00 / +0.82 / +0.26 | +0.00 / +0.07 | 0/0/100/0/0 |
| Data Migration Planning | 11 | 20/0/60/20 | +0.00 / +0.00 / +0.67 | 25/15/38/23 | +0.00 / +0.83 / +0.25 | +0.00 / +0.07 | 0/0/100/0/0 |
| API Integration Design | 11 | 20/0/60/20 | +0.00 / +0.00 / +0.66 | 25/15/38/23 | +0.00 / +0.82 / +0.26 | +0.00 / +0.07 | 0/0/100/0/0 |
| Talent Retention Strategy | 11 | 20/0/60/20 | +0.00 / +0.00 / +0.70 | 25/15/38/23 | +0.00 / +0.84 / +0.27 | +0.00 / +0.07 | 0/0/100/0/0 |
| Cultural Assessment & Alignment | 11 | 20/0/60/20 | +0.00 / +0.00 / +0.68 | 25/15/38/23 | +0.00 / +0.82 / +0.27 | +0.00 / +0.07 | 0/0/100/0/0 |
| Organizational Design & Compensation | 11 | 20/0/60/20 | +0.00 / +0.00 / +0.68 | 25/15/38/23 | +0.00 / +0.82 / +0.25 | +0.00 / +0.07 | 0/0/100/0/0 |
| Customer Communication Strategy | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.99 | +0.00 / +0.00 | 0/0/0/100/0 |
| Service Continuity Assurance | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.99 | +0.00 / +0.00 | 0/0/0/100/0 |
| Value Proposition Enhancement | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.99 | +0.00 / +0.00 | 0/0/0/100/0 |
| Competitive Advantage Integration | 20 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Product Roadmap Integration | 20 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Revenue Enhancement Strategy | 20 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Critical Systems Integration | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.99 | +0.00 / +0.00 | 0/0/0/100/0 |
| Data Migration & Validation | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.99 | +0.00 / +0.00 | 0/0/0/100/0 |
| Security Infrastructure Harmonization | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.99 | +0.00 / +0.00 | 0/0/0/100/0 |
| Leadership Transition Implementation | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.99 | +0.00 / +0.00 | 0/0/0/100/0 |
| Employee Integration & Engagement | 14 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.99 | +0.00 / +0.00 | 0/0/0/100/0 |
| Success Metrics Validation | 22 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Synergy Realization Assessment | 22 | 20/0/60/20 | +0.00 / +0.00 / +0.00 | 25/0/53/22 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/100/0 |
| Regulatory Approval Coordination | 8 | 20/45/0/35 | +0.00 / +0.23 / +0.00 | 25/28/0/47 | +0.48 / +0.00 / +0.00 | +0.19 / +0.30 | 0/100/0/0/0 |
| Stakeholder Communication Management | 11 | 20/0/60/20 | +0.00 / +0.00 / +0.69 | 25/15/38/23 | +0.00 / +0.83 / +0.27 | +0.00 / +0.07 | 0/0/100/0/0 |

## uk_university_accreditation

Tasks 27, edges 111, longest chain 5, mean out-degree 4.11 (max 13), roots 3, ready set mean 6.3 / max 13 over steps 0-15, workers 15, steps with ready > workers 0%.

| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |
|---|---|---|---|---|---|---|---|
| Steering Committee Formation | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| OfS Conditions Mapping | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Timeline & Milestone Planning | 0 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | 0/0/0/100 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/0/0/0/100 |
| Course Cluster Mapping & KPI Analysis | 3 | 0/55/0/45 | +0.63 / +0.32 / +0.06 | 0/44/0/56 | +0.40 / +0.12 / +0.00 | +0.61 / +0.45 | 70/0/0/0/30 |
| External Examiner Report Synthesis | 3 | 0/54/0/46 | +0.61 / +0.32 / +0.07 | 0/43/0/57 | +0.40 / +0.12 / +0.00 | +0.59 / +0.44 | 70/0/0/0/30 |
| Student Outcome Enhancement Plans | 3 | 0/55/0/45 | +0.63 / +0.33 / +0.07 | 0/44/0/56 | +0.40 / +0.12 / +0.00 | +0.55 / +0.39 | 69/0/0/0/31 |
| Academic Standards Validation | 3 | 0/53/0/47 | +0.61 / +0.31 / +0.06 | 0/42/0/58 | +0.38 / +0.10 / +0.00 | +0.58 / +0.43 | 69/0/0/0/31 |
| Prospectus & Marketing Review | 3 | 0/55/0/45 | +0.63 / +0.32 / +0.08 | 0/44/0/56 | +0.39 / +0.13 / +0.01 | +0.62 / +0.45 | 69/0/0/0/31 |
| Student Contract Analysis | 3 | 0/54/0/46 | +0.62 / +0.31 / +0.06 | 0/43/0/57 | +0.39 / +0.11 / +0.01 | +0.60 / +0.43 | 70/0/0/0/30 |
| Cost Transparency Assessment | 3 | 0/53/0/47 | +0.60 / +0.31 / +0.05 | 0/41/0/59 | +0.37 / +0.10 / +0.01 | +0.63 / +0.44 | 68/0/0/0/32 |
| APP Monitoring Data Analysis | 7 | 0/1/96/2 | +0.00 / +0.82 / +0.83 | 0/7/87/6 | +1.00 / +0.91 / +0.41 | +0.16 / +0.74 | 0/100/0/0/0 |
| Sector Benchmarking & Gap Analysis | 7 | 0/1/96/2 | +0.00 / +0.82 / +0.83 | 0/7/87/6 | +1.00 / +0.91 / +0.43 | +0.16 / +0.75 | 0/100/0/0/0 |
| Intervention Strategy Development | 7 | 0/2/96/2 | +0.00 / +0.82 / +0.83 | 0/7/87/6 | +1.00 / +0.92 / +0.42 | +0.16 / +0.75 | 0/100/0/0/0 |
| Attendance Monitoring Audit | 3 | 0/53/0/47 | +0.61 / +0.31 / +0.11 | 0/43/0/57 | +0.38 / +0.14 / +0.04 | +0.56 / +0.40 | 68/0/0/0/32 |
| CAS Management Review | 3 | 0/54/0/46 | +0.61 / +0.32 / +0.11 | 0/43/0/57 | +0.39 / +0.14 / +0.04 | +0.59 / +0.45 | 69/0/0/0/31 |
| UKVI Reporting Protocol Validation | 3 | 0/54/0/46 | +0.62 / +0.31 / +0.10 | 0/43/0/57 | +0.40 / +0.13 / +0.03 | +0.59 / +0.42 | 70/0/0/0/30 |
| Prevent Risk Assessment Update | 3 | 0/54/0/46 | +0.63 / +0.32 / +0.09 | 0/44/0/56 | +0.38 / +0.13 / +0.03 | +0.59 / +0.43 | 70/0/0/0/30 |
| Training Coverage Analysis | 3 | 0/54/0/46 | +0.61 / +0.31 / +0.10 | 0/43/0/57 | +0.39 / +0.13 / +0.04 | +0.54 / +0.38 | 69/0/0/0/31 |
| Governance Oversight Documentation | 3 | 0/52/0/48 | +0.60 / +0.30 / +0.11 | 0/42/0/58 | +0.37 / +0.14 / +0.04 | +0.56 / +0.39 | 68/0/0/0/32 |
| HESA Data Futures Validation | 10 | 0/0/98/2 | +0.00 / +0.00 / +0.05 | 0/0/95/5 | +0.00 / +0.34 / +0.86 | +0.00 / +0.01 | 0/100/0/0/0 |
| Internal Data Audit | 10 | 0/0/98/2 | +0.00 / +0.00 / +0.05 | 0/0/95/5 | +0.00 / +0.34 / +0.85 | +0.00 / +0.01 | 0/100/0/0/0 |
| Data Integrity Statements | 10 | 0/0/98/2 | +0.00 / +0.00 / +0.05 | 0/0/95/5 | +0.00 / +0.34 / +0.86 | +0.00 / +0.01 | 0/100/0/0/0 |
| Financial Sustainability Assessment | 6 | 0/4/91/4 | +1.00 / +0.98 / +0.71 | 0/12/79/9 | +0.99 / +0.81 / +0.37 | +0.39 / +0.86 | 0/99/0/0/1 |
| Student Protection Plan Update | 6 | 0/4/91/5 | +1.00 / +0.97 / +0.71 | 0/12/79/10 | +0.99 / +0.82 / +0.32 | +0.39 / +0.87 | 0/99/0/0/1 |
| Evidence Package Assembly | 24 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/100/0/0/0 |
| Final Governance Approvals | 24 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/100/0/0/0 |
| OfS Submission & Quality Check | 24 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | 0/0/100/0 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 | 0/100/0/0/0 |
