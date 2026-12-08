# Preference-shift feasibility: gate results, pilot design, related work

Provisional. Nothing here is a decision. Dated 2026-12-08.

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

## Gate 2: where does the real manager sit? (two saved ICAAP runs)

0 = like random, 1 = like the best order, negative = worse than random.

| Run | Malformed-ID no-ops (of 19 assigns) | Per-decision, after step 10 | Per-decision, before | Tasks finished steps 11-15 |
|---|---|---|---|---|
| 020100 | 7 | +0.15 (5 decisions) | +0.46 (5) | -0.81 |
| 020225 | 3 | -1.40 (2 decisions) | -0.11 (7) | +1.00 |

n = 2 runs. The spread covers the whole scale, so this says nothing either way. The manager was never told of the shift.
These runs predate the Fix 1 change and used ICAAP, where headroom is low.
The earlier counts of 6 and 2 no-ops were wrong.

## Gate 3: pilot protocol (NOT run)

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
1. Up share = valid assignments to up-tagged tasks / all valid assignments, decisions at steps 8-12. Valid = a real, unstarted, unassigned task and a real worker.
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

**Needed before running:** Joshua's go-ahead; commit src so runs record the code version. Done: tag review, end-to-end test with fake models, docs/metrics.md fields.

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
