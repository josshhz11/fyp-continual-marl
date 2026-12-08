"""Judge a finished run's snapshots offline, with retries. A failed call is recorded
with score null and an error flag, never 0. Resumable. Dry unless --execute.

    python -m prefshift.judge --run <run_id> [--dims quality,compliance] [--execute]"""

import argparse
import asyncio
import json

from . import magym  # noqa: F401
from .budget import ROOT, BudgetExceeded, Ledger
from .derived import derive

from examples.scenarios import SCENARIOS
from manager_agent_gym.core.evaluation import validation_rules as vr
from manager_agent_gym.core.evaluation.validation_engine import ValidationEngine
from manager_agent_gym.schemas.core.workflow import Workflow
from manager_agent_gym.schemas.preferences.rubric import RunCondition

CALL_ESTIMATE = 14_000
ATTEMPTS = 6


def restore(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    n_agents = data.pop("n_agents")
    wf = Workflow.model_validate(data)
    wf.agents.update({f"agent_{i}": None for i in range(n_agents)})  # header shows the count
    return wf


def rubrics_for(workflow_name, dims):
    prefs = SCENARIOS[workflow_name].create_preferences()
    return prefs, [
        (p.name, r) for p in prefs.preferences if p.evaluator and (not dims or p.name in dims)
        for r in p.evaluator.rubrics if r.run_condition == RunCondition.ON_COMPLETION
    ]


def read_jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()] if path.exists() else []


async def judge(args):
    out = ROOT / "experiments" / "results" / args.run
    raw = out / "raw"
    config = json.loads((out / "config.json").read_text(encoding="utf-8"))
    model = args.model or config["judge_model"]
    dims = args.dims.split(",") if args.dims else None
    prefs, rubrics = rubrics_for(config["workflow"], dims)
    c = config["shift"]["change_step"]
    snaps = {"pre": raw / "snapshots" / f"t{c - 1:03d}.json", "end": raw / "snapshots" / "end.json"}
    target = raw / "judgements.jsonl"
    done = {(j["snapshot"], j["dimension"], j["rubric"], j["judge_model"])
            for j in read_jsonl(target) if j["score"] is not None}
    todo = [(s, d, r) for s in snaps for d, r in rubrics if (s, d, r.name, model) not in done]
    llm = sum(1 for _, _, r in todo if r.evaluator_function is None)
    print(f"{llm} judge calls on {model}, ~{llm * CALL_ESTIMATE} tokens; {len(todo) - llm} function rubrics (free)")
    if not args.execute:
        print("dry run. Add --execute to judge.")
        return

    ledger = Ledger()
    usage = {}
    original = vr.generate_structured_response

    async def capture(**kw):
        result = await original(**kw)
        u = result._raw_response.usage
        usage.update(input=u.prompt_tokens, output=u.completion_tokens)
        ledger.add(kw["model"], u.prompt_tokens, u.completion_tokens, who="judge")
        return result

    vr.generate_structured_response = capture
    engine = ValidationEngine(seed=config["seed"])
    workflows = {name: restore(path) for name, path in snaps.items()}

    for snap, dim, rubric in todo:
        wf = workflows[snap]
        ctx = engine._build_context_for_rubric(wf, c, prefs, rubric.required_context, [], [])
        rec = {"snapshot": snap, "dimension": dim, "rubric": rubric.name, "max": float(rubric.max_score),
               "judge_model": model, "score": None, "attempts": 0, "error": None, "tokens": None}
        if rubric.evaluator_function is not None:
            es, err, _ = await engine._evaluate_single_rubric(wf, rubric, ctx)
            # offline there are no manager actions or message logs to give it
            rec.update(attempts=1, error=err, judge_model="function", context_missing=bool(rubric.required_context),
                       score=None if err else max(0.0, min(rubric.max_score, float(es.score))))
        else:
            for attempt in range(ATTEMPTS):
                try:
                    ledger.require(model, CALL_ESTIMATE)
                except BudgetExceeded as e:
                    print("stopped at daily cap:", e)
                    return
                usage.clear()
                rule = vr.WorkflowValidationRule(
                    name=f"rubric::{rubric.name}", llm_prompt=rubric.llm_prompt, max_score=float(rubric.max_score),
                    description=rubric.description or "", seed=config["seed"], model=model,
                )
                result = await rule.validate(ctx)
                err = result.meta.error if result.meta else None
                rec["attempts"] = attempt + 1
                if not err and usage:
                    rec.update(score=float(result.score), error=None, tokens=dict(usage))
                    break
                rec["error"] = str(err)[:600]
                if "insufficient_quota" in rec["error"] or "invalid_api_key" in rec["error"]:
                    break
                await asyncio.sleep(min(90, 20 * (attempt + 1)))
        with target.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        print(snap, dim, rubric.name, rec["score"], "ERROR" if rec["error"] else "")

    result = derive(config, read_jsonl(raw / "steps.jsonl"), read_jsonl(target))
    (out / "derived.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("wrote", out / "derived.json")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run", required=True)
    p.add_argument("--dims")
    p.add_argument("--model")
    p.add_argument("--execute", action="store_true")
    asyncio.run(judge(p.parse_args()))


if __name__ == "__main__":
    main()
