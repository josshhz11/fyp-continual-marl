"""Run one episode and write its record. Dry by default: prints config and token
estimate and exits. Pass --execute to make API calls.

    external/manager_agent_gym/.venv/Scripts/python.exe -m prefshift.run \
        --workflow icaap --condition silent          (with PYTHONPATH=<repo>/src)

In-run judging is switched off; judge the saved snapshots with prefshift.judge."""

import argparse
import asyncio
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from . import magym
from .budget import ROOT, BudgetExceeded, Ledger
from .shift import describe, stress_vector, told_text
from .batch import BatchManager
from .manager import RecordingManager, note_error

from examples.common_stakeholders import create_stakeholder_agent
from examples.scenarios import SCENARIOS
from manager_agent_gym.core.communication.service import CommunicationService
from manager_agent_gym.core.decomposition import service as decomposition
from manager_agent_gym.core.execution.engine import WorkflowExecutionEngine
from manager_agent_gym.core.manager_agent import structured_manager as sm
from manager_agent_gym.core.workflow_agents import ai_agent, human_agent, stakeholder_agent
from agents.extensions.models.litellm_model import LitellmModel
from litellm.cost_calculator import cost_per_token
from manager_agent_gym.core.common.llm_interface import build_litellm_model_id
from manager_agent_gym.core.workflow_agents.registry import AgentRegistry
from manager_agent_gym.schemas.preferences.preference import PreferenceWeights
from manager_agent_gym.schemas.workflow_agents import AIAgentConfig, HumanAgentConfig

CONDITIONS = ("silent", "told", "told_tracker", "oracle")
RESULTS = ROOT / "experiments" / "results"
TAG_DIR = Path(__file__).parent / "tags"


def git_head(path: Path, ref: str = "HEAD") -> str:
    r = subprocess.run(["git", "-C", str(path), "rev-parse", ref], capture_output=True, text=True)
    return r.stdout.strip() or "unknown"


def load_tags(workflow: str) -> dict:
    f = TAG_DIR / f"{workflow}.json"
    if not f.exists():
        raise SystemExit(f"no tag map {f}; write and review one before running this workflow")
    return json.loads(f.read_text(encoding="utf-8"))


def build_stakeholder(spec, args):
    """Replace the scripted timeline with exactly one change."""
    prefs = spec.create_preferences()
    stake = create_stakeholder_agent("balanced", prefs)
    stake.apply_weight_updates(spec.create_preference_update_requests())
    timeline = dict(stake._preference_timeline)
    native_step = sorted(timeline)[1]
    before = timeline[0].get_preference_dict()
    native_after = timeline[native_step].get_preference_dict()
    step = args.change_step if args.change_step is not None else native_step
    if args.shift == "native":
        after = native_after
    else:
        up = args.stress_dim or describe(before, native_after, step, "native")["largest_up"]
        after = stress_vector(before, up)
    new = PreferenceWeights(
        preferences=[p.model_copy(update={"weight": after[p.name]}) for p in timeline[0].preferences]
    )
    stake._preference_timeline = {0: timeline[0], step: new}
    return prefs, stake, describe(before, new.get_preference_dict(), step, args.shift)


def frozen_team(spec, worker_model):
    """Churn off: every worker that would ever join is present from step 0."""
    registry = AgentRegistry()
    models = set()
    for _, changes in spec.create_team_timeline().items():
        for action, payload, reason in changes:
            if action == "add" and isinstance(payload, (AIAgentConfig, HumanAgentConfig)):
                cfg = payload.model_copy(update={"model_name": worker_model}) if worker_model else payload
                models.add(cfg.model_name)
                registry.schedule_agent_add(0, cfg, reason)
    return registry, sorted(models)


def cheap_stakeholder(stake, model):
    """The stakeholder is an assignable agent and defaults to o3; a stray assignment must
    not spend large-pool tokens."""
    stake.config.model_name = model
    stake._stakeholder_agent.model = LitellmModel(model=build_litellm_model_id(model))


def check_prices(models):
    """Workers fail the whole task if LiteLLM cannot price their model (it needs the price
    list it downloads at import), so fail before spending anything."""
    for model in models:
        try:
            cost_per_token(model=model, prompt_tokens=1, completion_tokens=1)
        except Exception as e:
            raise SystemExit(f"LiteLLM cannot price {model!r}; check the network and retry ({type(e).__name__})")


def instrument(ledger: Ledger, side_model: str):
    """Record token use of manager, worker, stakeholder and decomposition calls.
    decompose_task hard-codes o3, so its model is overridden with side_model."""

    def structured(original, who, force_model=None):
        async def call(**kw):
            if force_model:
                kw["model"] = force_model
                ledger.require(force_model, 8_000)
            try:
                result = await original(**kw)
            except Exception as e:
                # keep the real reason, and count the tokens a failed call still used
                info = note_error(e)
                if info["prompt_tokens"] or info["completion_tokens"]:
                    ledger.add(kw.get("model", "unknown"), info["prompt_tokens"], info["completion_tokens"], who=who + "_failed")
                raise
            u = result._raw_response.usage
            ledger.add(kw.get("model", "unknown"), u.prompt_tokens, u.completion_tokens, who=who)
            return result
        return call

    sm.generate_structured_response = structured(sm.generate_structured_response, "manager")
    decomposition.generate_structured_response = structured(decomposition.generate_structured_response, "decompose", side_model)

    for module in (ai_agent, human_agent, stakeholder_agent):
        real = module.Runner

        class Recording:
            _real = real

            @classmethod
            async def run(cls, agent, *a, **kw):
                model = str(getattr(agent.model, "model", agent.model))
                ledger.require(model, 8_000)
                result = await cls._real.run(agent, *a, **kw)
                u = result.context_wrapper.usage
                ledger.add(model, u.input_tokens, u.output_tokens, who="worker")
                return result

        module.Runner = Recording


def snapshot(workflow, path: Path):
    data = workflow.model_dump(mode="json", exclude={"agents", "success_criteria"})
    data["n_agents"] = len(workflow.agents)
    path.write_text(json.dumps(data), encoding="utf-8")


async def run(args):
    spec = SCENARIOS[args.workflow]
    tagfile = load_tags(args.workflow)
    prefs, stake, shift = build_stakeholder(spec, args)
    registry, worker_models = frozen_team(spec, args.worker_model)
    cheap_stakeholder(stake, args.side_model)
    c = shift["change_step"]
    if not 0 < c < args.steps:
        raise SystemExit(f"change step {c} must lie inside the horizon {args.steps}")

    config = {
        "workflow": args.workflow, "condition": args.condition, "shift": shift,
        "told_text": told_text(shift) if args.condition.startswith("told") else None,
        "seed": args.seed, "actions_per_step": args.actions_per_step, "manager_model": args.manager_model, "worker_models": worker_models,
        "side_model": args.side_model, "judge_model": args.judge_model, "prompt_variant": args.variant, "max_steps": args.steps,
        "churn": "off: all workers present from step 0",
        "commits": {
            "fork": git_head(magym.SUBMODULE), "upstream": git_head(magym.SUBMODULE, "upstream/main"),
            "src": git_head(ROOT),
        },
        "tag_map_version": tagfile["version"],
    }
    config["config_hash"] = hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()[:16]

    est_manager = args.steps * (13_000 + (2_000 if args.condition == "told_tracker" else 0))
    est_worker = args.steps * 3_000
    print(json.dumps(config, indent=2))
    print(f"ESTIMATE tokens: manager {est_manager} ({args.manager_model}), workers ~{est_worker} {worker_models}")
    if not args.execute:
        print("dry run (no API calls). Add --execute to run.")
        return

    check_prices([*worker_models, args.side_model])
    ledger = Ledger()
    run_id = f"{args.workflow}-{args.condition}-{args.shift}-s{args.seed}-{datetime.now(timezone.utc):%Y%m%d%H%M%S}"
    out = RESULTS / run_id
    raw = out / "raw"
    (raw / "prompts").mkdir(parents=True)
    (raw / "snapshots").mkdir()
    (out / "config.json").write_text(json.dumps(config, indent=2), encoding="utf-8")

    instrument(ledger, args.side_model)
    comm = CommunicationService()
    make_manager = RecordingManager if args.actions_per_step == 1 else (
        lambda *a, **kw: BatchManager(*a, actions_per_step=args.actions_per_step, **kw))
    manager = make_manager(
        prefs, args.manager_model, ledger, tagfile["tasks"], shift,
        truth_at=lambda t: stake.get_preferences_for_timestep(t).get_preference_dict(),
        variant=args.variant, tracker=args.condition == "told_tracker",
    )

    def show(t):
        weights = stake.get_preferences_for_timestep(t).get_preference_dict()
        stake.public_profile.preference_summary = "\n".join(f"{k}: {v:.2f}" for k, v in weights.items())

    show(0)  # all conditions: shown weights = timeline[0]
    events = {"told_message_id": None, "hook_fired_steps": []}
    seen_messages: set = set()

    async def end_of_step(ctx):
        t = ctx.timestep
        events["hook_fired_steps"].append(t)
        if args.condition == "oracle":
            show(t + 1)
        if args.condition.startswith("told") and t + 1 == c:
            msg = await comm.broadcast_message(from_agent=stake.agent_id, content=config["told_text"])
            events["told_message_id"] = str(msg.message_id)
        row = manager.rows.setdefault(t, {"step": t})
        row["completed"] = [
            {"task_id": str(i), "name": ctx.workflow.tasks[i].name,
             "dimension": tagfile["tasks"].get(ctx.workflow.tasks[i].name)}
            for i in ctx.tasks_completed if i in ctx.workflow.tasks
        ]
        row["failed"] = [str(i) for i in ctx.tasks_failed]
        new = [m for m in comm.get_all_messages() if m.message_id not in seen_messages]
        seen_messages.update(m.message_id for m in new)
        row["stakeholder_messages"] = [str(m.message_id) for m in new if m.sender_id == stake.agent_id]
        snapshot(ctx.workflow, raw / "snapshots" / f"t{t:03d}.json")
        with (raw / "steps.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        prompt = manager.prompts.get(t, {})
        if t in (c - 1, c, c + 1):
            for part, text in prompt.items():
                (raw / "prompts" / f"t{t:03d}_{part}.txt").write_text(text, encoding="utf-8")

    engine = WorkflowExecutionEngine(
        workflow=spec.create_workflow(), agent_registry=registry, stakeholder_agent=stake,
        manager_agent=manager, communication_service=comm, seed=args.seed, max_timesteps=args.steps,
        enable_timestep_logging=False, enable_final_metrics_logging=False, evaluations=[],
        timestep_end_callbacks=[end_of_step],
    )

    async def no_judging(**kw):
        return None

    engine.validation_engine.evaluate_timestep = no_judging

    status, error = "ok", None
    try:
        await engine.run_full_execution(save_outputs=False)
    except BaseException as e:  # TaskGroup wraps errors, incl. BudgetExceeded
        group = getattr(e, "exceptions", [e])
        status = "aborted_budget" if any(isinstance(x, BudgetExceeded) for x in group) else "error"
        error = "; ".join(repr(x) for x in group)[:1000]
    finally:
        snapshot(engine.workflow, raw / "snapshots" / "end.json")
        # The engine swallows callback exceptions, so check the hook really ran.
        missed = [t for t in range(engine.current_timestep) if t not in events["hook_fired_steps"]]
        if status == "ok" and (missed or (args.condition.startswith("told") and not events["told_message_id"]
                                          and engine.current_timestep >= c)):
            status = "invalid_hook"
        cost = ledger.summary()
        (out / "cost.json").write_text(json.dumps(cost, indent=2), encoding="utf-8")
        (out / "status.json").write_text(
            json.dumps({"status": status, "error": error, "steps_run": engine.current_timestep, **events}),
            encoding="utf-8",
        )
        with (RESULTS / "INDEX.md").open("a", encoding="utf-8") as f:
            f.write(
                f"| {run_id} | {datetime.now():%Y-%m-%d} | 1 | preference_shift | {args.condition} | n/a | n/a "
                f"| {engine.current_timestep} | {status}; {args.shift} shift at t={c}; tokens {cost['by_pool']} |\n"
            )
    print(status, error or "", "->", out)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--workflow", required=True)
    p.add_argument("--condition", choices=CONDITIONS, required=True)
    p.add_argument("--shift", choices=("native", "stress"), default="native")
    p.add_argument("--stress-dim")
    p.add_argument("--change-step", type=int)
    p.add_argument("--steps", type=int, default=20)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--manager-model", default="gpt-4o-mini")
    p.add_argument("--worker-model", help="override every worker's model")
    p.add_argument("--side-model", default="gpt-4.1-mini", help="stakeholder-as-worker and decompose calls")
    p.add_argument("--judge-model", default="o3", help="recorded in config; used by prefshift.judge")
    p.add_argument("--variant", choices=("default", "weights_top"), default="default")
    p.add_argument("--actions-per-step", type=int, default=1, help="1 = the benchmark; k>1 = batch harness variant (prefshift.batch)")
    p.add_argument("--execute", action="store_true")
    asyncio.run(run(p.parse_args()))


if __name__ == "__main__":
    main()
