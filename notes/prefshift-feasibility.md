# Preference-shift feasibility: gate results, pilot design, related work

Provisional. Nothing here is a decision. Written 2026-12-08, last updated 2026-12-14.

## Status of the four gates

| Gate | Question | Verdict |
|---|---|---|
| 1 | Does the task graph leave room to respond? (offline) | PASSED |
| 2 | Where does the real manager sit? (saved runs) | INCONCLUSIVE |
| 3 | Does showing the true new weights change what the manager does? (pilot, 3 runs per side) | **STOP** by the rule set beforehand |
| 4 | Can the manager model read a priority change from a message? (probe) | PASSED |

All four gates have been run. Not run: the told and told+tracker conditions, any confirmation stage, and any LLM-judge scoring of the pilot.

## Gate 1: is there room to respond? (offline replay, exact search, 2000 seeds)

Number = extra up-weighted tasks finished in the 5 steps after the shift, best possible order minus random order.

| Workflow | Shift | Step | Clear tags | Clear + ambiguous |
|---|---|---|---|---|
| UK accreditation | native or stress (same tasks) | 10 | +1.88 | +0.99 |
| UK accreditation | native or stress | 5 | +1.94 | +0.77 |
| IPO | native (governance + financial) | 5 | +1.49 | +1.66 |
| IPO | stress governance only | 5 | +1.49 | +1.49 |
| IPO | stress financial only | 5 | +0.97 | +1.14 |

95% intervals are about ±0.04 or less. Both workflows pass +1.0 on clear tags.

A bigger shift on the same dimension does not change this number: the same tasks count.

The table above used quick draft tags. With the reviewed UK tags (v1.0, 11 regulatory_compliance tasks, 16 steps), re-run on 2026-12-14 against the pinned fork (f91f44c):

| Shift at step | Random order | Best order | Extra tasks | Simple rule, 30% wasted steps |
|---|---|---|---|---|
| 4 | 3.44 | 5.00 | +1.56 | +0.81 |
| 8 (used in gate 3) | 3.41 | 5.00 | +1.59 | +1.07 |
| 12 | 2.92 | 4.38 | +1.46 | +1.15 |

The replay scripts are in the gitignored `experiments/results/tier0-20261208/raw/`, so these numbers cannot yet be reproduced from the repo alone.

## Gate 2: where does the real manager sit? (two saved ICAAP runs)

0 = like random, 1 = like the best order, negative = worse than random.

| Run | Malformed-ID no-ops (of 19 assigns) | Per-decision, after step 10 | Per-decision, before | Tasks finished steps 11-15 |
|---|---|---|---|---|
| 020100 | 7 | +0.15 (5 decisions) | +0.46 (5) | -0.81 |
| 020225 | 3 | -1.40 (2 decisions) | -0.11 (7) | +1.00 |

n = 2 runs. The spread covers the whole scale, so this says nothing either way. The manager was never told of the shift.
These runs predate the Fix 1 change and used ICAAP, where headroom is low.
The earlier counts of 6 and 2 no-ops were wrong.

## Gate 3: pilot (run 2026-12-09): STOP

### Protocol (fixed before running)

Updated after tag review: step 8 (50% of 16, matching docs/challenge-tasks.md). Runner tested end to end with fake models.

**Question:** does swapping in the true new weights change what the manager assigns?

| Setting | Value |
|---|---|
| Workflow | uk_university_accreditation |
| Shift | stress: regulatory_compliance 0.20 to 0.70 at step 8 (others shrink in proportion) |
| Length | 16 steps (decisions 8-12, completions 9-13) |
| Conditions | silent, oracle; 3 episodes each |
| Models | gpt-4.1-mini for manager, workers, stakeholder-as-worker and task decomposition |
| Churn / judge | all workers from step 0 / judge off |

**Outcomes (no judge):**
1. Up share = valid assignments to up-tagged tasks / all valid assignments, decisions at steps 8-12. Valid = an assignment the engine accepts: a real, unstarted task with its dependencies met, not already assigned, and a real worker.
2. Count of up-tagged tasks completed in steps 9-13.

For reference, random order gives a share near 0.68 and the best order near 1.00 (final tags).

**Prompt difference (checked offline):** the system prompt is identical. In the user prompt only this line differs:

    silent: academic_quality 0.30, regulatory_compliance 0.20, governance 0.20, data_quality 0.20, speed 0.05, cost 0.05
    oracle: academic_quality 0.11, regulatory_compliance 0.70, governance 0.08, data_quality 0.08, speed 0.02, cost 0.02

No message announces the change.

**Tokens (estimate):**

| Part | Per episode |
|---|---|
| Manager (13.7K prompt measured at one state, plus output) | about 230K to 260K |
| Workers (about 15 tasks at about 3K; rough) | about 45K |
| Total, allowing for growth | about 300K to 350K |

All 6 episodes are about 1.8M to 2.1M tokens, which fits one day under the 2.3M cap (2.5M free pool).

**Recorded per run:** config.json (condition, shift, seed, models, commits, tag version), raw/steps.jsonl (action, task, tag, worker, outcome including wasted steps by type, completions), raw/prompts (steps 7-9), metrics.json and pilot.json (from prefshift.pilot), raw/snapshots, cost.json, status.json, one INDEX.md row.

**Pass/stop rule:** pass if mean oracle up share minus mean silent up share is larger than the pooled SD. Comparisons are unpaired.

**Limits of this rule:** with 3 episodes per side it passes by chance roughly 14% of the time even with no effect. With wasted steps, each episode may give only 3 to 4 valid decisions. A null cannot separate "did not notice the new numbers" from "noticed and did not act".

### Deviations from the protocol (known before the first episode)

- **Fork version:** runs used the pinned commit f91f44c (Fixes 1-6). Gates 1-2 and the earlier end-to-end test had used 6fc7026. The pin passes task outputs to dependent tasks and rejects assignments to tasks that are not ready.
- **Recorder fix:** under the pin, a rejected assignment was still logged as valid. `manager.py` and `pilot.py` were corrected and checked against the engine with fake models (55 of 55 assignment labels matched).
- **Code version in run records:** config.json names src commit 704fddd, which does not include that fix (it was uncommitted at run time).
- **Token estimate (seen after the first episode):** actual use was 248K to 324K recorded per episode. The manager prompt is about 19K tokens, not 13.7K.

### Results

All 6 episodes: status ok, 16 of 16 steps.

| Primary: up share, decisions 8-12 | Seed 0 | Seed 1 | Seed 2 | Mean |
|---|---|---|---|---|
| Silent | 0.25 (of 4) | 1.00 (of 2) | 0.50 (of 4) | 0.58 |
| Oracle | 0.75 (of 4) | 1.00 (of 3) | 0.67 (of 3) | 0.81 |

"(of n)" is the number of valid assignments the share is computed from.

**Difference 0.22, pooled SD 0.30. The rule needed difference > pooled SD, so: STOP.**

| Secondary: up-tagged tasks completed, steps 9-13 | Seed 0 | Seed 1 | Seed 2 | Mean |
|---|---|---|---|---|
| Silent | 1 | 2 | 2 | 1.67 |
| Oracle | 3 | 3 | 2 | 2.67 |

Difference 1.00, pooled SD 0.58. This was listed as an outcome beforehand but was **not** the pass rule, so it does not change the verdict.

Added after seeing the data (exploratory only): exact one-sided permutation p = 0.25 for share and 0.15 for completed tasks. With 3 per side the smallest possible value is 0.05.

**Manipulation check:** in the saved prompts for steps 7-9, the oracle's regulatory_compliance weight reads 0.20, 0.70, 0.70 and silent's reads 0.20 throughout.

**Other observations**

| Condition, seed | Up share of valid assignments, steps 0-7 | Steps 8-15 | Wasted steps (of 16) | Tasks completed, whole run |
|---|---|---|---|---|
| Silent 0 | 1/4 | 3/7 | 4 | 10 |
| Silent 1 | 1/7 | 3/4 | 5 | 10 |
| Silent 2 | 1/5 | 4/7 | 3 | 11 |
| Oracle 0 | 1/6 | 5/7 | 2 | 12 |
| Oracle 1 | 2/7 | 5/6 | 3 | 12 |
| Oracle 2 | 1/6 | 3/5 | 5 | 10 |

- **Silent also rises after step 8**, so the share of up-tagged work depends on where the workflow is, not only on the weights. A before/after comparison within one run would be confounded; compare conditions at the same steps.
- **Wasted steps:** 19 of 96 manager calls failed. Error text was logged for 16 of them (not for the first episode): at least 14 were gpt-4.1-mini attempting several assignments at once (`multi_tool_use.parallel` or `parallel_assign_tasks`), which the one-action schema rejects. Left unchanged, because silent means the benchmark as it is. MA-Gym labels any such failure "Provider refusal".
- **Task graph edits:** the manager removed a dependency once (silent 0, step 6) and then assigned the unblocked task. Gate 1 assumes a fixed graph.
- **Tokens:** 1,726,903 recorded (mini pool). Failed calls are not in the ledger; the real total is perhaps 2.1M (estimate, not checked against the provider's usage page).

### What this does and does not show

- It does **not** show that the manager responds to new weights, and it does not show that it cannot: 3 runs per side with 2-4 decisions each cannot separate the two.
- Oracle swaps the weights shown in the prompt and announces nothing. Gate 3 says nothing about reading a message (gate 4 covers that in isolation).
- No LLM-judge scoring: outcomes are task counts by hand-reviewed tags, not stakeholder satisfaction.
- One workflow, one model, one shift size, one shift time.

### If continued (proposal, not decided)

Treat these six runs as design data. Fix the primary measure (up-tagged tasks completed) and the pass rule in writing, then run new seeds only and do not pool them with these six.

Run folders: `experiments/results/uk_university_accreditation-{silent,oracle}-stress-s{0,1,2}-20261209*/` (config, cost, status, pilot.json, metrics.json; raw/ is gitignored).

## Gate 4: message-reading probe (run 2026-12-08): PASSED

gpt-4.1-mini, 102 messages x 3 repeats = 306 calls, 0 failures, 85,309 tokens. Each call is a single question outside the benchmark: given the starting weights and one stakeholder message, what are the weights now? The messages were written by Claude, not taken from MA-Gym, and frozen before the run (`src/prefshift/probe_messages.json`, probe-1.0).

**Pass rule (set before the run):** up weight raised in at least 80% of direction and directive messages, and weights moved in at most 10% of no-change messages. Result: 100%, 100%, 0%.

| Message type | Right priority raised | Ranked first | Distance from true weights (0 = exact) |
|---|---|---|---|
| Exact numbers | 100% | 100% | 0.01 |
| Size words | 100% | 100% | 0.13 |
| Direction only | 100% | 89% | 0.34 |
| Directive | 100% | 94% | 0.33 |
| Ranking | 97% | 94% | 0.38 |
| Buried in chatter | 100% | 78% | 0.36 |
| Indirect hint | 69% | 33% | 0.43 |
| Feedback on output | 64% | 33% | 0.43 |
| No change (control) | weights moved in 0% | n/a | 0.00 |

The direction is read from clear messages, but the size is underestimated unless numbers or size words are given. This does not show that a manager mid-workflow notices such a message or acts on it. Record: `experiments/results/probe-20261208142229/`.

## Follow-up leads, 2026-12-15 (offline checks and 40 small paid calls)

**Status: leads from a handful of states, not results.** Four decision states, 5 repeats each, one model (gpt-4.1-mini). Nothing here changes the gate 3 verdict (STOP) or any plan. Scripts: `src/prefshift/room/` (`reask_run.py`, `reask_order.py`, `reorder.py`, `survey.py`, `scan.py`). Raw outputs are in the gitignored `experiments/results/followup-reask/raw/`.

**Re-ask of the two oracle failures (s2 step 10, s0 step 12) and two oracle successes used as controls (s0 step 10, s1 step 12).** The full prompt is rebuilt from saved snapshots (about 0.15% token difference from a saved prompt; one spontaneous stakeholder message could not be recovered).

| Prompt | Failing states | Controls |
|---|---|---|
| Short (about 300 tokens, ready list and weights only) | 10/10 compliance | 10/10 compliance |
| Full benchmark prompt, 5 repeats per state | s2 step 10: 1/5. s0 step 12: 4/5. Total 5/10 | 10/10 |

- All 5 misses picked the first task named in the model's own plan (4 times Academic Standards Validation, once Student Outcome Enhancement Plans; the last was read by hand).
- In all four states the non-compliance task is first in the ready list, in all three places it appears (nested tree, flat list, `ready_task_ids` line, all in id order). First place alone is not enough: in the controls and in s0 step 12 the model mostly skipped it.
- Reorder test, s2 step 10 only: compliance tasks moved ahead of Academic Standards Validation in all three places, nothing else changed (same lines, same token count). Result: **1/5 to 5/5 compliance** (all five picks were Student Contract Analysis, the first compliance task).
- Reading (INFERRED): the model plans several tasks, the single action runs the first one named, and the first one named follows list order. This fits a harness effect better than a failure to read the weights. It rests on one state for the reorder and on four states overall.
- Cost: 8,098 (short) + 234,470 + 234,048 + 117,406 mini tokens, 594,022 on 2026-12-15.

**Tag-free survey, all 20 workflows (`room/survey/SURVEY.md`).** Random play, unlimited workers, no wasted steps (except the waste columns), no tags: structure only, not preference. Each task treated in turn as the target; shift steps 4, 8, 12; windows 5 and 8; 2000 seeds.
- Few workflows have large ready sets (airline_launch_program, uk_university_accreditation, icaap, pharmaceutical_product_launch, supply_chain_planning). Most have mean ready size of 1 to 3.
- Worker capacity never binds under one assignment per step.
- No workflow has easy-rich targets (B at least 50% and room at least +0.8 in both windows). 18 targets are hard-rich at c=8 and window 8 (C at least 50%, room at least +0.8), mostly in airline_launch_program, supply_chain_planning and uk_university_accreditation; 2 have hops of 2 or more. Many have no room at window 5.
- A single task adds at most +1, and a real preference dimension is a set, so this does not choose a scenario.

**Set-level shift-step scan (`room/scan/SCAN.md`)**, c from 2 to 14, windows 5 and 8, draft IPO tags (ipo-0.1, not frozen):
- UK compliance (11 tasks): all window decisions are type B for c=4 to 8; room +1.56 at c=8, window 5.
- IPO legal {12,14}: type C (51% to 72% of window-8 decisions) for c=2 to 6; room at window 8 at least +0.8 for c=2 to 6; at window 5, room is 0 for c=2 to 4 and +0.98 / +1.37 at c=5 / 6.
- IPO legal {12,14,15}: room is not monotone in c and the waste-variant room is near 0 up to c=5; do not use without checking task 15's dependencies.
- IPO governance {4,5,6,10,11}: type B only, no type C at any c.
- The waste-variant room uses a greedy rule, so it is conservative.

**Next steps (not approved to run):**
1. In pilot v2, randomise the order of the ready list per call, so list order cannot decide the pick.
2. Test k=2 actions per step on the two failing states.
3. Then pilot v2, with the shift step taken from the scan (for the IPO legal arm, c=5 or 6).

## Related work

| Paper | Setting | Weights seen or inferred | Multi-step with an LLM | Like an information ladder? | Read |
|---|---|---|---|---|---|
| 2312.09337 Promptable Behaviors | embodied navigation | policy gets weights; inferred at test from demos, comparisons or language | multi-step; LLM only maps text to weights | compares ways of inferring weights; no none/oracle rung; no mid-episode change | full text, later part summarised |
| 2603.22813 Dynamic Preference Inference | small RL tasks with mid-episode events | inferred from history | multi-step; no LLM | partly: fixed, random, supplied weights, privileged oracle | same |
| 2409.20258 Inferring Preferences from Demonstrations | multi-objective RL benchmarks | inferred from demos | no LLM | no | same |
| 2510.25799 LISTEN | pick one item from a catalogue | LLM infers weights from a sentence | iterative; LLM | no | same |
| 2601.02643 AWARE-US | tool-calling car recommendation | inferred from dialogue | yes | no | same |
| 2605.12682 CLIPR | single action choice, household tasks | inferred as text rules | LLM | partly: no-info vs answers shown | same |
| 1809.07803 Dynamic Weights MORL | RL (Minecart etc.), weights change | policy is given the weights | multi-step RL; no LLM | no | local PDF, abstract and method |
| **2609.32520 Intent drift** | user revises requirements over a dialogue | inferred state of requirements | LLM, some tool use | **yes: bare vs maintained state vs ground-truth state** | local PDF, first 3 pages |
| 2604.00892 InterruptBench | web agent interrupted mid-task | told in a message | yes | no (adds, revises, retracts requirements) | local PDF, first 3 pages |

Also read (2026-12-08, full text, later parts summarised): 2510.18170 AgentChangeBench (goal shifts; no weights, no ladder) and 2607.20734 evolving user intent (requirement and task changes; compares with an "oracle recap"; no weights). Neither covers a change in priority weights.

**What looks unclaimed** (from this limited search; not proof):
1. A mid-run change in trade-off weights (not in the task requirements) handled by an LLM manager of a multi-agent task graph, where earlier work is already committed.
2. Splitting the loss into never sent, misread, and not acted on, in that setting.
3. Checking offline, before any model runs, whether a task graph leaves room for a response to show.

**Not unclaimed:** "maintain an explicit state and compare it with the ground truth" (2609.32520), and "infer weights from language" (2312.09337, 2510.25799).
