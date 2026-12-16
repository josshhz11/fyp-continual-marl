| experiment_id | date | phase | challenge_task | condition | goal_completion | constraint_violations | runtime | notes |
|---|---|---|---|---|---|---|---|---|
| judge-repeat-icaap-20261208 | 2026-12-08 | 1 (diagnostic) | n/a | n/a (re-judging, no agent run) | n/a | n/a | n/a | o3 judge repeatability: 26 ICAAP preference LLM rubrics x5 on the final snapshot of saved run icaap/run_20260914_020225 (pre-Fix-1 run; artefacts only). 130 calls, 0 failed, $2.19 list price. Per-dimension SD: quality 0.028, compliance 0.025, governance 0.031, speed 0.030, cost 0.066. Original saved scores for that run are invalid (failed judge calls recorded as 0). Raw: judge-repeat-icaap-20261208/raw/ |
| probe-20261208142229 | 2026-12-08 | 1 | preference_shift | probe | n/a | n/a | n/a | message-reading probe, 306 calls, 0 failed; {'mini': 85309} |
| uk_university_accreditation-silent-stress-s0-20261209033429 | 2026-12-09 | 1 | preference_shift | silent | n/a | n/a | 16 | ok; stress shift at t=8; tokens {'mini': 272362} |
| uk_university_accreditation-oracle-stress-s0-20261209033713 | 2026-12-09 | 1 | preference_shift | oracle | n/a | n/a | 16 | ok; stress shift at t=8; tokens {'mini': 318206} |
| uk_university_accreditation-silent-stress-s1-20261209033958 | 2026-12-09 | 1 | preference_shift | silent | n/a | n/a | 16 | ok; stress shift at t=8; tokens {'mini': 248303} |
| uk_university_accreditation-oracle-stress-s1-20261209034224 | 2026-12-09 | 1 | preference_shift | oracle | n/a | n/a | 16 | ok; stress shift at t=8; tokens {'mini': 324402} |
| uk_university_accreditation-silent-stress-s2-20261209034500 | 2026-12-09 | 1 | preference_shift | silent | n/a | n/a | 16 | ok; stress shift at t=8; tokens {'mini': 293723} |
| uk_university_accreditation-oracle-stress-s2-20261209034728 | 2026-12-09 | 1 | preference_shift | oracle | n/a | n/a | 16 | ok; stress shift at t=8; tokens {'mini': 269907} |
