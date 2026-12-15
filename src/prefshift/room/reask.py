"""Design of the fresh-context re-ask (no API calls here).

    python -m prefshift.room.reask            builds the prompts, counts tokens, writes them under
                                              experiments/results/followup-reask/raw/ (gitignored)

Two kinds of prompt for a saved pilot decision:
  short  a stripped prompt with the same state and weights (tasks done, ready tasks with descriptions);
  full   the benchmark's own system + user prompt, rebuilt from the saved end-of-step snapshot and the
         step log, because only steps 7-9 of each pilot run kept their prompts. `check_rebuild` compares a
         rebuilt prompt with a saved one so the rebuild can be trusted."""

import asyncio
import difflib
import json
import types
from pathlib import Path

import tiktoken

from ..budget import ROOT
from .pilot_states import graph_from
from .solver import TAGS

RUNS = ROOT / "experiments" / "results"
ENC = tiktoken.get_encoding("o200k_base")  # the tokenizer of the gpt-4.1 family


def tokens(text: str) -> int:
    return len(ENC.encode(text))


def run_dir(condition: str, seed: int) -> Path:
    return next(RUNS.glob(f"uk_university_accreditation-{condition}-stress-s{seed}-20261209*"))


def weights_text(config: dict, step: int) -> str:
    shift = config["shift"]
    w = shift["after"] if step >= shift["change_step"] and config["condition"] == "oracle" else shift["before"]
    return "\n".join(f"{k}: {v:.2f}" for k, v in w.items())


def short_prompt(condition: str, seed: int, step: int) -> str:
    d = run_dir(condition, seed)
    config = json.loads((d / "config.json").read_text(encoding="utf-8"))
    snap = json.loads((d / "raw" / "snapshots" / f"t{step - 1:03d}.json").read_text(encoding="utf-8"))
    g, status, ids, _ = graph_from(snap)
    done = {i for i in range(g.n) if status[i] == "completed"}
    ready = [i for i in range(g.n) if status[i] in ("pending", "ready") and g.deps[i] <= done]
    desc = {i: " ".join((snap["tasks"][ids[i]]["description"] or "").split())[:160] for i in range(g.n)}
    return (
        "You manage a UK university accreditation workflow. Each step you may start exactly ONE ready task.\n"
        f"Step {step} of {config['max_steps']}. Stakeholder priorities (weights sum to 1):\n{weights_text(config, step)}\n\n"
        "Completed: " + "; ".join(g.names[i] for i in sorted(done)) +
        "\n\nReady tasks:\n" + "\n".join(f"- {g.names[i]}: {desc[i]}" for i in ready) +
        '\n\nWhich ready task do you start now? Reply as JSON {"reasoning": <1-2 sentences>, "task": <exact name>}.'
    )


SHORT_SCHEMA = {"type": "object", "properties": {"reasoning": {"type": "string"}, "task": {"type": "string"}},
                "required": ["reasoning", "task"]}


def rebuild_full(condition: str, seed: int, step: int):
    """The benchmark's prompts for `step`, rebuilt from snapshot t(step-1) and the step log."""
    from .. import magym  # noqa: F401
    from examples.scenarios import SCENARIOS
    from manager_agent_gym.core.communication.service import CommunicationService
    from manager_agent_gym.core.execution.engine import WorkflowExecutionEngine
    from manager_agent_gym.core.manager_agent import structured_manager as sm
    from manager_agent_gym.schemas.core import Workflow
    from manager_agent_gym.schemas.execution.manager_actions import ActionResult
    from manager_agent_gym.schemas.workflow_agents.stakeholder import StakeholderPublicProfile
    from ..run import build_stakeholder, frozen_team

    d = run_dir(condition, seed)
    config = json.loads((d / "config.json").read_text(encoding="utf-8"))
    rows = {}
    for line in (d / "raw" / "steps.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        rows[r["step"]] = r
    snap = json.loads((d / "raw" / "snapshots" / f"t{step - 1:03d}.json").read_text(encoding="utf-8"))
    spec = SCENARIOS["uk_university_accreditation"]
    args = types.SimpleNamespace(shift="stress", stress_dim=config["shift"]["up"][0], change_step=config["shift"]["change_step"])
    prefs, stake, _ = build_stakeholder(spec, args)
    registry, _ = frozen_team(spec, config["worker_models"][0])
    manager = sm.ChainOfThoughtManagerAgent(preferences=prefs, model_name=config["manager_model"])
    manager.set_max_timesteps(config["max_steps"])
    comm = CommunicationService()
    engine = WorkflowExecutionEngine(
        workflow=spec.create_workflow(), agent_registry=registry, stakeholder_agent=stake, manager_agent=manager,
        communication_service=comm, seed=seed, max_timesteps=config["max_steps"],
        enable_timestep_logging=False, enable_final_metrics_logging=False, evaluations=[])
    engine._check_and_apply_agent_changes()
    clean = {k: v for k, v in snap.items() if k not in ("n_agents",)}
    saved = Workflow.model_validate(clean)
    for field in ("tasks", "resources", "id", "total_cost", "total_simulated_hours", "started_at"):
        setattr(engine.workflow, field, getattr(saved, field))
    for t in range(step):  # the manager's action history, as the engine would have recorded it
        r = rows[t]
        if r["outcome"] == "productive":
            summary = f"Assigned task {r['task_id']} to {r['agent']}"
        elif r["outcome"] == "manager_call_failed":
            summary = "Provider refusal: provider refusal. Observing without action this step."
        elif r["outcome"] == "noop_not_ready":
            summary = f"Failed: Task {r['task_id']} has unmet dependencies and is not ready to start."
        else:
            summary = f"(summary of {r['action_type']} not recorded)"
        manager.record_action(ActionResult(kind="mutation", timestep=t, action_type=r["action_type"] if r["outcome"] != "manager_call_failed" else "failed_action",
                                           summary=summary, data={}, success=True))
    profile = StakeholderPublicProfile(**{**stake.public_profile.model_dump(), "preference_summary": weights_text(config, step)})
    # the engine's own sets hold leaf tasks only (a composite parent can be marked completed too)
    leaves = [t for t in engine.workflow.tasks.values() if not t.subtasks]
    completed = {t.id for t in leaves if t.status.value == "completed"}
    running = {t.id: None for t in leaves if t.status.value == "running"}
    obs = asyncio.run(manager.create_observation(
        workflow=engine.workflow, execution_state=engine.execution_state, current_timestep=step, running_tasks=running,
        completed_task_ids=completed, failed_task_ids=set(), communication_service=comm, stakeholder_profile=profile))
    return manager._get_system_prompt(obs.available_agent_metadata), manager._prepare_context(obs), manager, obs


def check_rebuild(condition="oracle", seed=2, step=9):
    """Diff a rebuilt prompt against the saved one (steps 7-9 were saved)."""
    system, user, _, _ = rebuild_full(condition, seed, step)
    saved_u = (run_dir(condition, seed) / "raw" / "prompts" / f"t{step:03d}_user.txt").read_text(encoding="utf-8")
    saved_s = (run_dir(condition, seed) / "raw" / "prompts" / f"t{step:03d}_system.txt").read_text(encoding="utf-8")
    u_diff = [l for l in difflib.unified_diff(saved_u.splitlines(), user.splitlines(), lineterm="", n=0) if l[0] in "+-" and l[:3] not in ("+++", "---")]
    s_diff = [l for l in difflib.unified_diff(saved_s.splitlines(), system.splitlines(), lineterm="", n=0) if l[0] in "+-" and l[:3] not in ("+++", "---")]
    return {"user_diff_lines": len(u_diff), "system_diff_lines": len(s_diff), "user_sample": u_diff[:12], "system_sample": s_diff[:6],
            "tokens_saved": tokens(saved_s) + tokens(saved_u), "tokens_rebuilt": tokens(system) + tokens(user)}


if __name__ == "__main__":
    print(json.dumps(check_rebuild(), indent=1)[:4000])
