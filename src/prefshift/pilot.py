"""Score finished pilot runs without a judge. No API calls, no MA-Gym import.

    python -m prefshift.pilot <run_dir> [<run_dir> ...]      (PYTHONPATH=<repo>/src)

Writes metrics.json (docs/metrics.md schema) and pilot.json into each run dir, then
prints the silent vs oracle comparison and the pass/stop verdict."""

import json
import sys
from pathlib import Path
from statistics import mean, stdev

from eval.completion_verifier import verify_workflow_summary

WINDOW = 5
VALID = ("productive",)
# docs/metrics.md has no names for told / told_tracker yet; add them there before logging them.
METRIC_CONDITION = {"silent": "frozen_lower", "oracle": "oracle_upper"}


def change_depth(step: int, horizon: int) -> str:
    """docs/challenge-tasks.md: early/mid/late = 25/50/75% of the episode budget."""
    for name, frac in (("early", 0.25), ("mid", 0.5), ("late", 0.75)):
        if step == round(frac * horizon):
            return name
    return "n/a"


def decisions_of(step: dict) -> list[dict]:
    """The decisions in one step: sub-actions of a batch, else the step itself (older run records)."""
    if step.get("decisions"):
        return step["decisions"]
    return [step] if "outcome" in step else []


def outcomes(config: dict, steps: list[dict]) -> dict:
    c, up = config["shift"]["change_step"], set(config["shift"]["up"])
    in_window = [s for s in steps if c <= s["step"] < c + WINDOW]
    decisions = [d for s in in_window for d in decisions_of(s)]
    valid = [d for d in decisions if d["outcome"] in VALID]
    done = [t for s in steps if c < s["step"] <= c + WINDOW for t in s.get("completed", [])]
    wasted = {}
    for s in steps:
        for d in decisions_of(s):
            if d.get("noop"):
                wasted[d["outcome"]] = wasted.get(d["outcome"], 0) + 1
    return {
        "decisions_in_window": len(decisions),
        "valid_assignments": len(valid),
        "up_share": sum(s.get("task_dimension") in up for s in valid) / len(valid) if valid else None,
        "up_completed": sum(t.get("dimension") in up for t in done),
        "wasted_steps_all": wasted,
    }


def score_run(run: Path) -> dict:
    config = json.loads((run / "config.json").read_text(encoding="utf-8"))
    status = json.loads((run / "status.json").read_text(encoding="utf-8"))
    steps = [json.loads(x) for x in (run / "raw" / "steps.jsonl").read_text(encoding="utf-8").splitlines()]
    end = json.loads((run / "raw" / "snapshots" / "end.json").read_text(encoding="utf-8"))
    report = verify_workflow_summary(end)
    result = {"condition": config["condition"], "status": status["status"], **outcomes(config, steps)}
    # a run is only usable if the engine ran the whole horizon
    result["usable"] = status["status"] == "ok" and status["steps_run"] >= config["shift"]["change_step"] + WINDOW + 1
    metrics = {
        "goal_completion_rate": report.engine_completion_rate,
        "constraint_violations": None,  # needs the judge, which is off; None, not "no violations"
        "runtime_timesteps": status["steps_run"],
        "condition": METRIC_CONDITION.get(config["condition"], config["condition"]),
        "challenge_task": "preference_shift",
        "seed": config["seed"],
        "change_depth": change_depth(config["shift"]["change_step"], config["max_steps"]),
        **report.to_metrics(),
    }
    (run / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    (run / "pilot.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result


def verdict(results: list[dict]) -> dict:
    """Pass if mean(oracle) - mean(silent) of up_share exceeds the pooled SD."""
    groups = {
        c: [r["up_share"] for r in results if r["condition"] == c and r["usable"] and r["up_share"] is not None]
        for c in ("silent", "oracle")
    }
    if any(len(g) < 2 for g in groups.values()):
        return {"verdict": "not enough usable runs", "n": {c: len(g) for c, g in groups.items()}}
    a, b = groups["silent"], groups["oracle"]
    pooled = (((len(a) - 1) * stdev(a) ** 2 + (len(b) - 1) * stdev(b) ** 2) / (len(a) + len(b) - 2)) ** 0.5
    diff = mean(b) - mean(a)
    return {
        "verdict": "PASS" if diff > pooled and diff > 0 else "STOP",
        "silent_mean": mean(a), "oracle_mean": mean(b), "difference": diff, "pooled_sd": pooled,
        "n": {"silent": len(a), "oracle": len(b)},
    }


def main():
    results = []
    for arg in sys.argv[1:]:
        r = score_run(Path(arg))
        results.append(r)
        print(Path(arg).name, json.dumps(r))
    print(json.dumps(verdict(results), indent=2))


if __name__ == "__main__":
    main()
