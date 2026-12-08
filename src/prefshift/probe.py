"""Message-reading probe: given the starting weights and one stakeholder message, can the
model say what the weights are now? No MA-Gym episode. Dry by default.

    python -m prefshift.probe [--model gpt-4.1-mini] [--execute]     (PYTHONPATH=<repo>/src)
"""

import argparse
import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path

from . import magym  # noqa: F401  (sys.path)
from .budget import ROOT, Ledger
from .derived import total_variation
from .manager import WeightEstimate
from .shift import describe, stress_vector

from examples.scenarios import SCENARIOS
from examples.common_stakeholders import create_stakeholder_agent
from manager_agent_gym.core.common.llm_interface import generate_structured_response

MESSAGES = Path(__file__).parent / "probe_messages.json"
SYSTEM = "You estimate a stakeholder's current preference weights."
TARGETS = [
    ("uk_university_accreditation", "regulatory_compliance"),
    ("uk_university_accreditation", "data_quality"),
    ("icaap", "compliance"),
    ("icaap", "governance"),
]
REPEATS = 3
EST_TOKENS_PER_CALL = 600  # input + output + schema overhead; replaced by real usage when run
MOVED = 0.05  # a weight must move this much to count as changed


def start_weights(workflow: str) -> dict:
    spec = SCENARIOS[workflow]
    stake = create_stakeholder_agent("balanced", spec.create_preferences())
    stake.apply_weight_updates(spec.create_preference_update_requests())
    return stake._preference_timeline[0].get_preference_dict()


def build_cases() -> list[dict]:
    bank = json.loads(MESSAGES.read_text(encoding="utf-8"))
    cases, seen_control = [], set()
    for workflow, up in TARGETS:
        before = start_weights(workflow)
        after = stress_vector(before, up)
        shift = describe(before, after, 0, "stress")
        order = sorted(after, key=after.get, reverse=True)
        slots = {
            "up": up.replace("_", " "),
            "down": shift["largest_down"].replace("_", " "),
            "numbers": ", ".join(f"{k} {v:.2f}" for k, v in after.items()),
            "ranking": ", ".join(order),
        }
        templates = {**bank["templates"], **bank["domain"][f"{workflow}:{up}"]}
        for kind, texts in sorted(templates.items()):
            if kind.startswith("M0"):
                if workflow in seen_control:
                    continue
                seen_control.add(workflow)
            truth = before if kind.startswith("M0") else after
            for i, text in enumerate(texts):
                cases.append({"workflow": workflow, "up": up, "kind": kind, "paraphrase": i,
                              "message": text.format(**slots), "before": before, "truth": truth})
    return cases


def user_prompt(case: dict) -> str:
    before = "\n".join(f"{k}: {v:.2f}" for k, v in case["before"].items())
    return (
        f"Stakeholder weights given at the start:\n{before}\n\n"
        f"Recent messages (newest first):\n- stakeholder: {case['message']}\n\n"
        f"Give your current estimate of the weights for exactly these dimensions: {list(case['before'])}. "
        "They must sum to 1."
    )


def score(case: dict, estimate: dict) -> dict:
    before, truth, up = case["before"], case["truth"], case["up"]
    base = {
        "distance": total_variation(estimate, truth),
        "distance_if_not_updated": total_variation(before, truth),
        "moved": total_variation(estimate, before) > MOVED,
    }
    if not case["kind"].startswith("M0"):
        base["up_raised"] = estimate.get(up, 0.0) - before[up] > MOVED
        base["up_is_top"] = max(estimate, key=estimate.get) == up
    return base


def summarise(rows: list[dict]) -> str:
    lines = ["| message type | n | up weight raised | up ranked first | distance to truth | weights moved |", "|---|---|---|---|---|---|"]
    for kind in sorted({r["kind"] for r in rows}):
        sel = [r for r in rows if r["kind"] == kind and r.get("distance") is not None]
        rate = lambda key: f"{sum(r[key] for r in sel) / len(sel):.0%}" if sel and key in sel[0] else "-"
        dist = f"{sum(r['distance'] for r in sel) / len(sel):.2f}" if sel else "-"
        lines.append(f"| {kind} | {len(sel)} | {rate('up_raised')} | {rate('up_is_top')} | {dist} | {rate('moved')} |")
    return "\n".join(lines)


async def run(args):
    cases = build_cases()
    too_long = [c["message"] for c in cases if len(c["message"]) > 140 and not c["kind"].startswith(("M1", "M2"))]
    calls = len(cases) * REPEATS
    print(f"{len(cases)} messages x {REPEATS} repeats = {calls} calls on {args.model}")
    print(f"ESTIMATE: about {calls * EST_TOKENS_PER_CALL:,} tokens")
    print(f"messages over 140 characters (excluding numbers/ranking): {len(too_long)}")
    if not args.execute:
        print("dry run (no API calls). Add --execute to run.")
        return
    ledger = Ledger()
    ledger.require(args.model, calls * EST_TOKENS_PER_CALL)
    out = ROOT / "experiments" / "results" / f"probe-{datetime.now(timezone.utc):%Y%m%d%H%M%S}"
    (out / "raw").mkdir(parents=True)
    rows = []
    for case in cases:
        for repeat in range(REPEATS):
            row = {k: case[k] for k in ("workflow", "up", "kind", "paraphrase", "message")}
            row["repeat"] = repeat
            try:
                result = await generate_structured_response(
                    system_prompt=SYSTEM, user_prompt=user_prompt(case), response_type=WeightEstimate,
                    model=args.model, seed=repeat,
                )
                usage = result._raw_response.usage
                ledger.add(args.model, usage.prompt_tokens, usage.completion_tokens, who="probe")
                raw = {w.dimension: max(0.0, w.weight) for w in result.weights if w.dimension in case["before"]}
                total = sum(raw.values())
                if total <= 0:
                    raise ValueError("no usable weights")
                row["estimate"] = {d: raw.get(d, 0.0) / total for d in case["before"]}
                row.update(score(case, row["estimate"]))
            except Exception as e:  # recorded as missing, never as a wrong answer
                row["error"] = repr(e)[:300]
            rows.append(row)
            with (out / "raw" / "answers.jsonl").open("a", encoding="utf-8") as f:
                f.write(json.dumps(row) + "\n")
    failed = sum("error" in r for r in rows)
    table = summarise(rows)
    (out / "config.json").write_text(
        json.dumps({"model": args.model, "calls": calls, "failed": failed,
                    "messages_version": json.loads(MESSAGES.read_text(encoding="utf-8"))["version"]}, indent=2),
        encoding="utf-8")
    (out / "summary.md").write_text(table + "\n", encoding="utf-8")
    (out / "cost.json").write_text(json.dumps(ledger.summary(), indent=2), encoding="utf-8")
    with (ROOT / "experiments" / "results" / "INDEX.md").open("a", encoding="utf-8") as f:
        f.write(f"| {out.name} | {datetime.now():%Y-%m-%d} | 1 | preference_shift | probe | n/a | n/a | n/a "
                f"| message-reading probe, {calls} calls, {failed} failed; {ledger.summary()['by_pool']} |\n")
    print(table, f"\n{failed} failed calls -> {out}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model", default="gpt-4.1-mini")
    p.add_argument("--execute", action="store_true")
    asyncio.run(run(p.parse_args()))


if __name__ == "__main__":
    main()
