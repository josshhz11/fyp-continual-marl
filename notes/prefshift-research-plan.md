# Research plan (draft): priority shifts and the workflow manager

Draft of 2026-12-08, for refinement. **Nothing here is approved.** It narrows the approved Proposal V2, so it needs the supervisor's agreement. It is deliberately long; cut freely.

## Contents

1. Summary
2. Why this question
3. Research questions and hypotheses
4. The information ladder
5. Experimental design
6. Feasibility gates (where we are now)
7. Core plan
8. Extensions, if we are ahead
9. Fallbacks, if results are weak or uninformative
10. What this contributes
11. Fit with Proposal V2
12. Timeline
13. Risks and threats to validity
14. Related work and reading list
15. Questions for the supervisor
16. How to run things

---

## 1. Summary

A stakeholder's priorities change partway through a workflow. The MA-Gym manager is never told. We ask how much that costs, and **where the information gets lost**: it is never sent, it is sent but misread, or it is understood but not acted on.

We answer by giving the same manager progressively better information about the change and watching what it does next.

## 2. Why this question

### 2.1 What we found in MA-Gym (checked in code unless marked)

| Finding | Where |
|---|---|
| The manager's stakeholder profile is built once from the starting weights; later changes never reach it | `workflow_agents/interface.py:123-127` |
| Shifts are applied only to scoring and logging, not to the manager, workers or judge | `stakeholder_agent.py:177-181` |
| No message announces a shift; stakeholder replies are canned | `stakeholder_agent.py:321-359`, `examples/common_stakeholders.py:87` |
| Only the final weights multiply the end-of-run score | validation engine and engine final evaluation |
| The weights shown to the manager can differ from those scored (audit NEW-001) | confirmed for ICAAP |
| A failed judge call is silently recorded as a score of 0 | `validation_rules.py:280-308` |
| Judge noise per dimension is about 0.03 (standard deviation); reweighting alone moves the total by 0.014 (ICAAP, one snapshot, 130 calls) | `experiments/results/judge-repeat-icaap-20261208/` |
| The stakeholder is an assignable agent and runs on o3 | `engine.py:130`, `examples/common_stakeholders.py:79` |
| Task decomposition hard-codes o3 | `core/decomposition/service.py:34` |
| A worker task fails if the price library cannot price its model (it relies on a price list downloaded at start-up) | `ai_agent.py` `_calculate_accurate_cost` |
| A failed task is never retried and blocks everything after it | engine; the proposed requeue fix is not in the fork |
| ICAAP tasks pass no outputs to later tasks | ICAAP workflow definition |

### 2.2 Why it matters

Deployed managers face priority changes. A benchmark that never tells the manager cannot separate "the manager cannot adapt" from "the manager was not informed". The MA-Gym paper names shifting preferences as an open challenge.

## 3. Research questions and hypotheses

| | Question | Hypothesis (to be tested, not assumed) |
|---|---|---|
| **RQ0** (gate) | Can this benchmark show a response to a shift at all? | Yes for some task graphs, no for others. |
| **RQ1** | How much does the manager lose by not being told? | Oracle beats silent on what gets worked on after the shift. |
| **RQ2** | Where is the information lost? | Small models read direct messages well but often fail to act on them. |
| **RQ3** | How well can an LLM recover the new weights from natural messages? | Good for direct statements, much weaker for indirect hints and output feedback. |
| RQ4 (optional) | Does an explicit written weight estimate help it act? | It helps most when messages are indirect or buried. |

## 4. The information ladder

| Rung | What the manager gets at the shift | Isolates | Built? |
|---|---|---|---|
| **Silent** | Nothing. Starting weights stay on screen. (The benchmark as it is.) | Baseline | yes |
| **Told** | One natural-language message | Reading and acting | yes |
| **Told + tracker** | The message, plus it must write its weight estimate each step | Whether explicit state helps | yes |
| **Oracle** | The exact new weights replace the old on screen | Acting, given perfect knowledge | yes |
| Oracle + notice (suggested) | New weights and a line saying they changed | Separates "did not notice" from "did not act" | no (small change) |
| Ask (stretch) | Silent, but it may question a stakeholder who answers truthfully | Information seeking | no |
| Planner (fallback) | LLM estimates weights; code picks the order | Replaces "acting" with search | no |

Reading the gaps:

- silent to oracle = what the missing information costs
- told to oracle = loss from reading
- oracle to the best possible order = loss from acting

## 5. Experimental design

### 5.1 Fixed choices (confirmed with Joshua)

- All workers present from step 0 (no churn).
- One shift per run.
- No reinforcement learning or fine-tuning in the core plan.
- No edits to the MA-Gym fork; everything lives in `src/`.

### 5.2 Workflows

| Role | Workflow | Why | Concern |
|---|---|---|---|
| Development | UK university accreditation | Most room to respond (+1.6 tasks); different domain from finance | 27 tasks; tags involve judgement |
| Replication 1 | IPO readiness | +1.5; tags clear | Finance, like ICAAP; a few early tasks gate everything |
| Replication 2 | ICAAP | Existing runs and judge study | Almost no room at its native shift step |
| Replication 3 | Supply chain | Different domain | Native shift is tiny (+0.05) |
| Not at native timing | Pharma launch | Room falls to +0.4 once tags are corrected | |

Freeze the design on the development workflow before touching the others.

### 5.3 The shift

- **Stress:** one dimension goes to 0.70, the rest shrink in proportion. Used to find out whether anything responds.
- **Native:** the scenario's first scripted change. Used to say what happens at realistic sizes.
- **Depth:** early / mid / late = 25% / 50% / 75% of the run (steps 4 / 8 / 12 of 16). UK has room at all three.

### 5.4 Outcomes

| Level | Measure | Needs a judge? |
|---|---|---|
| **Primary** | Share of valid assignments, in the 5 steps after the shift, that go to up-weighted tasks | no |
| Primary | Number of up-weighted tasks completed in those steps | no |
| Supporting | Gap to the best possible order (from the exact search) | no |
| Supporting | Steps until the first up-weighted assignment | no |
| Supporting | Wasted steps by type; failed tasks | no |
| Secondary | Per-dimension quality gain after the shift | yes |
| Secondary | Weighted score, same weights for all conditions | yes |
| Schema | The fields in `docs/metrics.md` | no (violations need a judge) |

### 5.5 Statistics

- Treat runs as independent (identical seeds have given different runs), so use **unpaired** tests. V2 said paired; record this change.
- Report means with intervals and every run's value, not only p-values.
- Set the number of runs from the pilot's spread. For judge scores alone: about 13 runs per condition to see a difference of 0.05, at least 5 for 0.10.

### 5.6 Budget

OpenAI free daily tokens (with data sharing on): 2.5M for mini models, 250K for large ones, reset 08:00 SGT. Paid budget: $100.

| Item | Tokens (estimate) | Pool |
|---|---|---|
| Message-reading test | about 0.2M | mini |
| One 16-step episode | 0.30M to 0.35M | mini |
| Pilot, 6 episodes | about 2M | mini, one day |
| Core ladder: 4 rungs x 8 runs x 1 workflow | about 11M | mini, 5 days |
| Judging one snapshot on o3 | 0.23M to 0.36M | large, about 1 per day |

Judge-based results are therefore the scarce part. That is a reason to keep the primary outcome judge-free.

## 6. Feasibility gates

A quick diagnosis is possible: **two free days of quota** after go-ahead.

| Gate | Question | Pass / stop rule | Status |
|---|---|---|---|
| **1** Headroom | Is there room to respond? | Stop if under +0.5 on both candidates | **Passed** (UK +1.6, IPO +1.5) |
| **2** Existing runs | Does today's manager already order by priority? | Informative only | **Inconclusive** (2 runs, opposite ends) |
| **3** Pilot | Does knowing the true weights change behaviour? | Pass if oracle minus silent is above the pooled SD | Ready; needs go-ahead |
| **4** Message reading | Can the model recover the change from a message? | Up weight raised in at least 80% of direct and directive messages; no-change messages move weights in at most 10% | **Passed** (100%, 100%, 0%). See 6.1 |

Gate 4 was cheaper, so it ran first.

### 6.1 Gate 4 result (2026-12-08, gpt-4.1-mini, 306 calls, 0 failures, 85K tokens)

| Message type | Right priority raised | Ranked first | Distance from true weights (0.49 if never updated) |
|---|---|---|---|
| Exact numbers | 100% | 100% | 0.01 |
| Size words | 100% | 100% | 0.13 |
| Direction | 100% | 89% | 0.34 |
| Directive | 100% | 94% | 0.33 |
| Ranking | 97% | 94% | 0.38 |
| Buried in chatter | 100% | 78% | 0.36 |
| Indirect hint | 69% | 33% | 0.43 |
| Output feedback | 64% | 33% | 0.43 |
| No change (control) | weights moved in 0% | | 0.00 |

- The model gets the **direction** from clear messages but **underestimates the size** unless a number or size word is given.
- Hints are much weaker. The weakest case is UK data quality (22%).
- **Limits:** short standalone prompt that asks directly for weights; messages written by Claude and reviewed by Joshua; the no-change control is only three bland messages. This shows the model *can* read a change, not that the manager *will notice* one inside its long prompt.
- Record: `experiments/results/probe-20261208142229/`.

### What each combination means

| Gate 4 (reads it) | Gate 3 (acts on it) | Direction |
|---|---|---|
| yes | yes | Core ladder: measure the cost of not being told, then "told" and the tracker |
| yes | no | Acting is the bottleneck: fallbacks F1 and F2 |
| no | yes | Reading is the bottleneck: tracker, asking, better inference (E2, E3) |
| no | no | Try a larger manager once (F3); if still nothing, pivot (F5) |

**Caution on gate 3.** With 3 runs per side the rule passes by luck about 14% of the time. A pass means "worth running properly", not a result. A stop can mean "did not notice", so check "oracle + notice" before concluding the manager cannot act.

## 7. Core plan (the minimum that makes a complete FYP)

| Step | Work | Output |
|---|---|---|
| C1 | Gates 4 and 3 | Go / redirect decision |
| C2 | Headroom analysis over all 20 workflows (offline, free) | Which workflows can show adaptation at all |
| C3 | Full ladder on UK: silent, told, tracker, oracle; stress shift; mid depth | Main result |
| C4 | Native-size shift on UK | Does the effect survive realistic sizes? |
| C5 | Replicate on IPO and one more | Generality |
| C6 | Depth sweep (early, mid, late) for silent and oracle | Degradation trend asked for in V2 |
| C7 | Judge a sample of snapshots | Does the behaviour change show up in quality? |
| C8 | Write-up | Report |

## 8. Extensions, if we are ahead

Ordered by value for effort.

| | Extension | What it adds | Cost | Builds on |
|---|---|---|---|---|
| E1 | **Message difficulty curve:** direct, ranked, size words, indirect, buried, directive, output feedback | Which kinds of signal work | low | gate 4 |
| E2 | **Ask action:** stakeholder simulator that answers truthfully | Information seeking; can the manager decide when to ask? | medium | ladder |
| E3 | **Tracker variants:** every step or on new messages; with or without history; confidence | Design guidance for state tracking | low to medium | tracker |
| E4 | **Prompt placement:** weights at the top or the bottom of the prompt (`--variant weights_top` exists) | Cheap, practical finding | low | oracle |
| E5 | **Larger or reasoning manager** | Is this a small-model problem? | medium (large pool) | pilot |
| E6 | **Other responses:** rewriting task descriptions, creating tasks, choosing a stronger worker | Content-level adaptation, not only ordering | medium (needs judge) | judge sample |
| E7 | **Several shifts, including reversals** | Does stale information linger? Closest to "continual" | medium | ladder |
| E8 | **Memory across episodes:** store past messages and what the true shift turned out to be; retrieve when a new message arrives | Brings back V2 Phase 3 in a testable form | high | E1 |
| E9 | **Learned selector** among a few candidate orders | Brings back V2 Phase 2 | high | exact search as labels |
| E10 | **Compound with churn** | V2 challenge task 3 | high | all |

## 9. Fallbacks, if results are weak or uninformative

A negative result is still reportable if the experiment could have detected a positive one. That is what gate 1 protects.

| | If this happens | Do this | Why it is still a contribution |
|---|---|---|---|
| F1 | The manager knows the weights but does not act | **LLM as sensor, code as planner:** the LLM estimates weights, a scheduler orders ready tasks by tag and dependencies. Compare with LLM-only. | Shows which part of the manager should not be an LLM. Reuses the exact search. |
| F2 | Same | **Action-side interventions:** require a plan step, list ready tasks with their dimension, add a reminder after a shift | Finds the smallest change that closes the gap |
| F3 | Nothing responds with a mini model | One comparison with a larger model on few runs | Separates capability from design |
| F4 | Differences are lost in noise | Use more decisions per run (longer window, several shifts), a simpler controlled workflow, or more runs on the cheapest setup | Improves sensitivity |
| F5 | The benchmark cannot support the question | **Measurement study:** which workflows can show adaptation, judge reliability, silent failures, preference mismatch | Useful to the group refactoring MA-Gym |
| F6 | Too few workflows have room | **Generate or edit task graphs** that have it, keeping tasks fixed | Controlled test bed |
| F7 | The platform changes (for example to Ergon) | Keep the platform-free parts: message set, probe, scoring, exact search | Limits lost work |

### Experiments outside MA-Gym (to complement it)

| Method | Use | Borrowed from |
|---|---|---|
| Message-to-weights test (built: `prefshift.probe`) | Reading, without a workflow | Promptable Behaviors; LISTEN |
| Task-graph scheduler simulator with exact best order (built: replay script) | Headroom and a regret measure, free | classic scheduling |
| State tracker compared with ground truth | The tracker rung | intent drift paper (2609.32520) |
| Question asking to learn preferences | The ask rung | CLIPR (2605.12682) |
| Weight-conditioned policy trained in the small simulator | An RL reference point for acting under known weights | Dynamic Weights MORL (1809.07803) |

## 10. What this contributes (stated modestly)

**To MA-Gym:**

- Evidence that the preference-shift setting is currently unobservable to the manager.
- A method for checking, before spending money, whether a workflow can show adaptation.
- A judge-free adaptation measure with a computable best case.
- A list of concrete defects.

**To the wider field (only if results support it):**

- A split of adaptation failure into never told, misread, and not acted on, for an LLM managing a multi-agent task graph.
- Evidence on changes in trade-off priorities, as opposed to changes in task requirements.

**Not claimed:** a new learning algorithm; the idea of comparing a tracked state with the true state (already done for dialogue intent); inferring weights from language (already done).

## 11. Fit with Proposal V2

| V2 item | In this plan |
|---|---|
| Challenge task 1, preference shift | The centre of the work |
| Tasks 2 to 4 (churn, compound, cross-episode) | Extensions E7, E8, E10 |
| Phase 1, reproduce CoT / Random / Assign-All on 20 workflows | Reduced: CoT on selected workflows; random order via the free replay |
| Phase 2, learned selector | Extension E9 |
| Phase 3, episodic memory (intended core contribution) | Extension E8. **This is the biggest change and needs the supervisor's explicit agreement.** |
| Phase 4, zero-shot | Replication on unseen workflows (C5) is a light version |
| Frozen LLM, adaptive parts around it | Kept |
| Paired significance tests | Unpaired (seeds do not reproduce) |

## 12. Timeline (tentative; adjust for exams and other commitments)

| When | Work |
|---|---|
| Dec 2026, week 2 | Gates 4 and 3; talk to the supervisor |
| Dec 2026, weeks 3-4 | Free 20-workflow headroom analysis; fix the design |
| Jan 2027 | Full ladder on UK (stress and native) |
| Feb 2027 | Replication, depth sweep, judged sample; one or two extensions |
| Early Mar 2027 | Analysis and writing |
| Mar-Apr 2027 | Buffer, revisions, presentation |

V2's timeline had an interim report in early December 2026. Check what is actually due and when.

## 13. Risks and threats to validity

| Risk | Effect | Handling |
|---|---|---|
| Task tags are judgement calls | Changes the outcome | Fixed before running; report with and without borderline tasks |
| Wasted steps (malformed task IDs) | Fewer usable decisions | Record by type; count only valid assignments; compare rates between conditions |
| Failed tasks block the graph | Runs lose headroom | Record failures; set an exclusion rule before running |
| Seeds do not reproduce | No pairing | Unpaired tests, enough runs |
| Judge noise and silent zeros | False winners | Judge-free primary outcome; retries; failures stored as missing |
| Stress shifts are artificial | Limited external validity | Report native size too |
| Stakeholder is a script | Messages may be unrealistic | Write several paraphrases; freeze them; vary difficulty |
| One model family | Limited generality | One cross-model check |
| Overlap with other work, including other students' topics | Weaker novelty | Agree boundaries with the supervisor early |
| Newer related papers | Gap may narrow | Re-search before fixing the question |

## 14. Related work and reading list

See the table in `notes/prefshift-feasibility.md`.

| Priority | Paper | Why read it |
|---|---|---|
| 1 | 2609.32520 Intent drift | Closest to the ladder |
| 2 | 2510.02557 MA-Gym, preference sections | The benchmark's own claims |
| 3 | 2605.12682 CLIPR | Learning preferences through dialogue |
| 4 | 2312.09337 Promptable Behaviors | Inferring weights, including from language |
| 5 | 1809.07803 Dynamic Weights MORL | The RL framing of changing weights |
| 6 | 2604.00892 InterruptBench | Mid-task changes in long runs |
| 7 | 2603.22813 Dynamic Preference Inference | Preference shifts within an episode |
| 8 | 2510.18170 AgentChangeBench | Goal shifts in tool-using customer service; no priority weights, no information ladder |
| 9 | 2607.20734 LLMs Get Lost in Evolving User Intent | Requirement and task changes; has an "oracle recap" comparison; no priority weights |

Also search for: LLM orchestration under changing objectives; proactive clarification by agents; belief or state tracking in LLM agents.

## 15. Questions for the supervisor

1. Is narrowing V2 to preference shift acceptable, with memory and the selector as extensions?
2. Is an empirical study with diagnostic interventions enough, or is a new method expected?
3. Stay on MA-Gym, or move to Ergon? Which findings does the group want reported?
4. Where are the boundaries with other students' topics?
5. Is there budget beyond the free tokens and $100 for judge calls?
6. What is due for the interim assessment?

## 16. How to run things

All commands use `external/manager_agent_gym/.venv/Scripts/python.exe` with `PYTHONPATH` set to the repo's `src/` folder. Without `--execute` nothing is sent to any model.

Message-reading test (gate 4):

    python -m prefshift.probe
    python -m prefshift.probe --execute

One pilot episode (gate 3); repeat for `silent` and `oracle`, seeds 0, 1, 2:

    python -m prefshift.run --workflow uk_university_accreditation --condition silent --shift stress --stress-dim regulatory_compliance --change-step 8 --steps 16 --seed 0 --manager-model gpt-4.1-mini --worker-model gpt-4.1-mini --execute

Score the six runs and get the verdict:

    python -m prefshift.pilot <the six run folders>

Review before running: `src/prefshift/probe_messages.json` and `src/prefshift/tags/uk_university_accreditation.json`.
Run gates 4 and 3 on different quota days, or the daily cap may stop the last episode.
