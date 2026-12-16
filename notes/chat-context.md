# Chat context (living snapshot)

<!-- HOW THIS FILE WORKS (the /chat-context command follows this header)
- A snapshot of what is true NOW, not a history. Overwrite sections 1-8 on each refresh; never append there.
- Only section 9 (update log) is append-only: one dated line per refresh.
- Keep it under ~170 lines. Link to detail files instead of copying them.
- Tag every factual claim VERIFIED (read in code or seen in a run) or INFERRED. Code facts carry file:line.
- Never put in: API keys, personal details, other students' work, quotes from peers' material.
- Decisions go to notes/DECISIONS.md via /log-decision, and only after the student confirms them. List them here as pending.
- Raw logs stay out of git. Point to run folders, don't paste them.
- Sections: 1 Status, 2 Rules, 3 Codebase facts, 4 Experiments, 5 Findings, 6 Pending decisions, 7 Gotchas and commands, 8 Next steps, 9 Update log. -->

Last refreshed: 2026-12-15 (written so a laptop session with no memory of this chat can continue).

## 1. Status

- **Question under test (provisional, NOT approved):** for a mid-run stakeholder priority change, an information ladder silent < told < told+tracker < oracle, and where information is lost (never sent / misread / not acted on). Scope narrowed to ONE challenge task, preference shift. Any change to Proposal V2's phases or tasks needs the supervisor's yes. A co-author of the benchmark paper replied positively and asked: if the manager is told the exact new weights and still fails, why? (room per decision state, what makes scenarios hard, model vs harness). He suggested keeping the ladder and pulling one or two pilot examples where the oracle struggles despite room.
- **Platform:** manager_agent_gym vs Ergon still undecided (CLAUDE.md). Everything runs on manager_agent_gym; manipulation code stays in `src/prefshift/`, never in the fork.
- **Gates (detail: `notes/prefshift-feasibility.md`; plan: `notes/prefshift-research-plan.md`):** gate 1 offline headroom PASSED; gate 2 (saved ICAAP) INCONCLUSIVE; gate 3 pilot (silent vs oracle, 3 seeds each) **STOP** by the pre-agreed rule, direction positive but noisy; gate 4 message probe PASSED.
- **Leading explanation for oracle failures (a LEAD from 4 states x 5 repeats, one model, NOT a result):** under the full benchmark prompt the model plans several tasks but the schema runs one action, and the executed one is the first task it names, which follows list order. Section 5.
- **Git (VERIFIED 2026-12-15):** branch `feature/26.12_prefshift-feasibility-gates`; PR #9 already merged to main; local commits ahead, NOT pushed unless section 9 says so. Everything not committed is listed in section 7.
- **Repo `CLAUDE.md` "Phase Status" is stale:** the fork already has Fixes 1-6 merged. It has a "Read First" pointer to this file (modified, uncommitted until committed).

## 2. Standing rules from the student

- Do not edit the fork (`external/manager_agent_gym`, branch `fyp/ma-gym-fixes`); fast-forwarding to the pinned commit is allowed. Experimental changes go in `src/`.
- Read-only unless an edit is approved. Ask before ANY run that costs API money; give a token estimate first and wait for an explicit go-ahead per run (the go-ahead covers only what it names).
- Budget in tokens per pool, free daily pools: mini 2.5M (ledger cap 2.3M), large 250K (cap 230K). Quota day resets 00:00 UTC = 08:00 SGT; check `Ledger().used_today('mini')` first.
- Only fix what blocks a measurement that will be reported; everything else is a finding or limitation.
- Do not write `notes/DECISIONS.md` unless the student confirms a decision. Do not freeze the IPO tags until the student says "freeze". Do not push; never `gh pr create`; commit only on explicit go-ahead.
- Other students' decks are in `peers/` (untracked): read-only, never quote or commit; peer overlap is discussed in chat only.
- Replies: short, plain words, answer first, say what the student must do. Mark claims VERIFIED/INFERRED; cite file:line.
- Commit messages end with `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`; PR bodies end with the "Generated with Claude Code" line.

## 3. Codebase facts (manager_agent_gym pinned at f91f44c, Fixes 1-6; paths under `external/manager_agent_gym/manager_agent_gym/`)

- **Step order (VERIFIED, `core/execution/engine.py`):** agent changes (408), manager step (415), action execute (428), await running tasks and start READY assigned tasks (443, asyncio tasks 756), stakeholder step (508), callbacks (591), timestep +1 (599). A task assigned at step t completes at t+1; its dependents are ready for the manager at t+2.
- **Exactly one manager action per step** (`core/manager_agent/action_constraints.py:38-44`, `structured_manager.py:90`, `llm_interface.py:120` max_retries=0). Multi-action replies fail validation and are labelled "Provider refusal" (`structured_manager.py:92-111`, `llm_interface.py:171-186`); the real text is in `provider_fields["original_error"]`.
- **Manager never sees updated weights** unless we show them (`core/workflow_agents/interface.py:122-127`). Oracle rewrites the profile text each step (`src/prefshift/run.py`). The observation shows the newest 10 messages.
- **Stakeholder replies are canned strings**, not LLM text (`stakeholder_agent.py` ~321-425). The stakeholder and `DecomposeTaskAction` default to o3; `run.py` reroutes both to `--side-model`.
- **Pricing trap:** litellm `cost_per_token` fails for gpt-4.1 family and o3 unless the price list downloaded; the task is then marked failed. `run.py:check_prices` guards it.
- **Pin vs old checkout (6fc7026):** the pin adds output propagation and makes `AssignTaskAction` reject composite, non-pending or not-ready tasks (`core/execution/manager_actions.py:158-185`). The engine does not check worker capacity.
- **Unused bulk action:** `AssignTasksToAgentsAction` (`manager_actions.py:265`) has no readiness check and no cap, so it is not usable for "k per step".
- **Prompt shape (VERIFIED from rebuilt prompts):** each ready task appears three times in the full user prompt: nested tree (grouped by parent package), a flat list (id order), and the `ready_task_ids (sample)` line (id order). The prompt is ~17.4K user + ~2.5K system tokens, plus a ~4.7K-token action schema as input.
- **Judge:** failures count as 0; noise about 0.03 SD per dimension; identical seeds do not reproduce, so tests are UNPAIRED (decided 2026-10-07, DECISIONS.md).
- **Our code (`src/prefshift/`):** committed: `run.py` runner (dry by default, `--execute` spends), `manager.py`, `pilot.py` (classify counts engine-rejected assignments as wasted: commit 2db59be), `probe.py`, `judge.py` (never run end to end), `budget.py`, `shift.py`, `derived.py`, `tags/` (UK reviewed v1.0). Committed this session: `room/` (solver, replay, gate1, survey, scan, reask, reask_run, reask_order, reorder). Uncommitted: see section 7.

## 4. Experiments (index: `experiments/results/INDEX.md`; raw folders are gitignored)

| Run | What | Result | Mini tokens |
|---|---|---|---|
| `tier0-20261208/` | Gates 1-2 offline replay | G1 pass, G2 inconclusive | 0 |
| `probe-20261208142229` | Gate 4: 102 messages x 3 | pass; direct statements raise the right weight 97-100%; hints 22-69% | 85,309 |
| `uk_university_accreditation-{silent,oracle}-stress-s{0,1,2}-20261209*` | Gate 3 pilot, weight 0.20 to 0.70 at step 8 of 16, gpt-4.1-mini | STOP | 1,726,903 recorded (+~0.4M unrecorded, INFERRED) |
| `followup-reask/raw/` (2026-12-15) | re-ask of 4 saved decisions: short prompt, full prompt, controls, reorder | section 5 | 8,098 + 234,470 + 234,048 + 117,406 = 594,022 |
| `followup-*` offline | state mining, survey, scan, reorder prompt | section 5 | 0 |

Gate 3: share of valid assignments on compliance tasks, steps 8-12: silent 0.25/1.00/0.50 (mean 0.58), oracle 0.75/1.00/0.67 (mean 0.81); difference 0.22, pooled SD 0.30, rule "difference > pooled SD" so STOP. (VERIFIED, `pilot.json` per run.)

## 5. Findings

**Gate 3 mining (offline, VERIFIED):** all six pilot runs have 71 valid picks, all inside the reconstructed ready set. In the window (steps 8-12) every decision was type B (target ready, at least 2 ready). Exploitation (picked a compliance task): silent 5/10, oracle 8/10; random play would be about 0.84-0.89. Only two valid oracle failures: oracle s2 step 10 (picked Academic Standards Validation, 9 ready) and oracle s0 step 12 (picked Student Outcome Enhancement Plans, 7 ready). Manager reasoning was not recorded in the pilot (now it is).

**State types** (solver `room/solver.py`): A one ready; B at least 2 ready and the target ready; C at least 2 ready, target not ready, a ready blocker exists; D no lever; E nothing ready. UK compliance set at c=8 is 100% B.

**Re-ask, 2026-12-15 (LEADS: 4 states, 5 repeats, gpt-4.1-mini; raw in `experiments/results/followup-reask/raw/`, gitignored):**
- Short prompt (~300 tokens, ready list and weights): 20/20 compliance picks, all four states.
- Full benchmark prompt rebuilt from snapshots (~0.15% token difference; one spontaneous stakeholder message unrecoverable): failing states 5/10 (s2 step 10: 1/5; s0 step 12: 4/5); controls (oracle s0 step 10, s1 step 12) 10/10.
- All 5 misses picked the first task named in the model's own plan. In all four states the non-compliance task is first in all three ready lists; first position alone is not enough (the model skipped it in the controls and mostly in s0 step 12).
- Reorder test (s2 step 10 only): compliance tasks moved ahead of Academic Standards Validation in all three places, same lines and token count: 1/5 to 5/5 compliance (all Student Contract Analysis).
- Reading (INFERRED): model plans several tasks, one action runs the first-named, first-named follows list order: more a harness effect than not reading the weights. Not shown for other states or models.

**Survey, all 20 workflows (`src/prefshift/room/survey/SURVEY.md`; random play, unlimited workers, no tags, structure only):** most workflows have mean ready set 1 to 3; large ready sets: airline_launch_program, uk_university_accreditation, icaap, pharmaceutical_product_launch, supply_chain_planning. Workers never bind under one action per step. No easy-rich targets (B at least 50% and room at least +0.8 in both windows); 18 targets are hard-rich at c=8, window 8 (C at least 50%, room at least +0.8), 2 with hops of 2 or more. A single task adds at most +1; this does not choose a scenario.

**Set scan (`room/scan/SCAN.md`, c=2..14, windows 5 and 8, draft IPO tags):** UK compliance set: type B only (c=4..8), room +1.56 at c=8 W5. IPO legal {12,14}: type C 51-72% of W8 decisions for c=2..6, room at least +0.8 at W8 for c=2..6, room 0 at W5 for c=2..4, +0.98 / +1.37 at c=5 / 6. IPO legal {12,14,15}: non-monotone, waste-variant room near 0 up to c=5, check task 15 before use. IPO governance {4,5,6,10,11}: type B only. By the rubric-based rule, IPO "financial" has no room at c=5 (the earlier stress-financial case relied on tagging SOX 302 / ICFR as financial; the governance rubric names them).

**k per step (offline):** at matched progress k=2 keeps room in B states (UK c=4 +1.81; IPO c=3 +0.85); k=3 mostly removes it.

**Other findings:** 19 of 96 pilot manager calls failed, at least 14 were multi-assignment attempts; the manager once deleted a dependency; silent also drifts toward compliance late (INFERRED, tasks become available). Earlier disclosed errors: 20-seed Tier 0 noise; greedy "ceiling" not optimal; saved-run malformed-ID counts are 7 and 3.

## 6. Pending decisions (none logged; do NOT write DECISIONS.md without the student's confirmation)

- IPO tags: draft ipo-0.1 in `src/prefshift/tags/ipo_readiness_program.json`; 10 contested tasks in `notes/prefshift-ipo-tag-review.md` (0,1,2,9,10,11,15,17,18,19). Student reviewing; has NOT frozen.
- Pilot v2 design (not approved, not run): contrast UK c=8 (type B) vs IPO legal_regulatory c=5 or 6 (type C), silent vs oracle; primary measure change in exploitation rate on valid decisions; unpaired permutation test; feasibility pass rule: oracle-minus-silent change at least +0.15 in both scenarios, same sign, 90% interval reported not gated. Pilot spread gave a +0.14 difference, pooled SD about 0.18, so about 26 runs per cell would be needed for 80% power; working target about 8 per cell if the true effect is 0.25. IPO episode about 200-250K tokens (INFERRED from fake-model prompt sizes), UK about 288K.
- Primary measure and pass rule must be written down BEFORE any new run; harness question (k=2 actions, list order) first.
- Plan demotes V2's Phase 3 (episodic memory) to an extension: needs the supervisor's yes. Platform choice still open.

## 7. Gotchas and commands

- Python: `external/manager_agent_gym/.venv/Scripts/python.exe` with `PYTHONPATH=<repo>/src` (add `;<repo>/tests` for fakes; Windows uses `;`) and `PYTHONUTF8=1`. Use ABSOLUTE paths in that interpreter: relative paths and `glob` silently failed in some calls. pytest is not installed; call test functions directly. Tests: `tests/test_room.py` (4), `tests/test_prefshift_batch.py` (5), older tests (5); all passed on 2026-12-15.
- Offline: `python -m prefshift.room.gate1`, `...survey run` (2.5 min, 14 processes) then `...survey table`, `...scan`, `...reask_order`, `...reorder`. Paid (ONLY with go-ahead): `prefshift.room.reask_run` (short; `main_full` for full prompts, run in a fresh process: `rebuild_full` uses `asyncio.run`, so build prompts BEFORE entering an event loop).
- Paid-call recipe used for re-asks: gpt-4.1-mini, `response_format` json_schema, key read from `external/manager_agent_gym/.env` (never print it).
- Rebuilding full prompts needs the six pilot run folders' `raw/snapshots`; those are gitignored.
- **NOT in git (laptop will not have these unless copied):** `experiments/results/*/raw/` (all raw logs, re-ask outputs with the model's reasoning text, prompts, snapshots), `src/prefshift/room/survey/*.json` (regenerable). A zip of both was made on the PC at `C:\Users\joshua\dev\fyp-raw-backup-20261215.zip` (1.4 MB); copy it to the laptop separately.
- **Uncommitted at last check (may change after /commit-pr):** `batch.py` (k-action variant), edits to `manager.py`, `run.py`, `pilot.py` (raw reasoning log, failed-call tokens, `--actions-per-step`), tests (`fake_models.py`, `test_room.py`, `test_prefshift_batch.py`), `tags/ipo_readiness_program.json`, `notes/prefshift-ipo-tag-review.md`, this file, CLAUDE.md pointer, INDEX.md rows, the six run folders. `external/ergon/` is untracked and not ours: never stage it.
- Local commit list: 2db59be recorder fix, 039338c and 470449b notes, 4975a4a room scripts. `reask.py` imports `build_stakeholder` and `frozen_team` from `run.py`: commit the `run.py` changes with it.
- After `git pull`, the submodule is not updated automatically; check `git status` for `M external/manager_agent_gym`.
- One episode costs about 250-320K mini tokens and about 3 minutes; manager prompt about 19K tokens per step.

## 8. Next steps (none approved to run)

1. In pilot v2, randomise ready-list order per call so list order cannot decide the pick.
2. Test k=2 actions per step on the two failing states (`--actions-per-step 2`, `batch.py`); token estimate first.
3. Then pilot v2 with the shift step from the scan, after the student settles the IPO tags and the pass rule in writing.
4. Student: freeze or edit the IPO tags; bring the pilot result, the list-order lead and pending decisions to the supervisor.

## 9. Update log (append only)

- 2026-12-14: first version, written from the chat covering gates 1-4, the pinned-fork discovery and the six-run pilot.
- 2026-12-14: feasibility notes updated with gates 3 and 4; gate 1 re-run on f91f44c with reviewed tags (same values: +1.56/+1.59/+1.46 at steps 4/8/12) (VERIFIED).
- 2026-12-15: refresh for laptop handover: state mining of the pilot, tag-free survey, set scan, k-action build, re-ask (short, full, controls, reorder), IPO tag review sheet, commits 2db59be to 470449b.
