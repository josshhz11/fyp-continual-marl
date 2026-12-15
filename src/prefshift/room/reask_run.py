"""Run the SHORT re-ask (paid, ~10K mini tokens). Needs an explicit go-ahead; checks the ledger first.

    python -m prefshift.room.reask_run [repeats]

Four saved decisions x repeats calls, the manager model of the pilot (gpt-4.1-mini), default temperature.
Writes raw reasoning to experiments/results/followup-reask/raw/short_calls.jsonl and prints it."""
import asyncio
import json
import os
import sys
from pathlib import Path

from ..budget import Ledger, ROOT
from .reask import SHORT_SCHEMA, short_prompt, run_dir, graph_from, tokens
from .solver import TAGS

MODEL = "gpt-4.1-mini"
STATES = [("FAIL", "oracle", 2, 10), ("FAIL", "oracle", 0, 12), ("CONTROL", "oracle", 0, 10), ("CONTROL", "oracle", 1, 12)]
OUT = ROOT / "experiments" / "results" / "followup-reask" / "raw"


def env_key():
    for line in (ROOT / "external" / "manager_agent_gym" / ".env").read_text(encoding="utf-8").splitlines():
        if line.startswith("OPENAI_API_KEY="):
            os.environ["OPENAI_API_KEY"] = line.split("=", 1)[1].strip().strip('"')


async def main(repeats=5):
    from openai import AsyncOpenAI
    env_key()
    ledger = Ledger()
    ledger.require(MODEL, 12_000)
    print("quota day pool used before:", ledger.used_today("mini"))
    client = AsyncOpenAI()
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for label, cond, seed, step in STATES:
        prompt = short_prompt(cond, seed, step)
        for rep in range(repeats):
            r = await client.chat.completions.create(
                model=MODEL, messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_schema", "json_schema": {"name": "pick", "schema": SHORT_SCHEMA}})
            u = r.usage
            ledger.add(MODEL, u.prompt_tokens, u.completion_tokens, who="reask_short")
            try:
                out = json.loads(r.choices[0].message.content)
            except Exception:
                out = {"reasoning": r.choices[0].message.content, "task": None}
            tag = TAGS.get(out.get("task"))
            rows.append(dict(label=label, cond=cond, seed=seed, step=step, rep=rep, task=out.get("task"), tag=tag,
                             compliance=(tag == "regulatory_compliance"), reasoning=out.get("reasoning"),
                             prompt_tokens=u.prompt_tokens, completion_tokens=u.completion_tokens))
    with (OUT / "short_calls.jsonl").open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    return rows


if __name__ == "__main__":
    rows = asyncio.run(main(int(sys.argv[1]) if len(sys.argv) > 1 else 5))
    for label, cond, seed, step in STATES:
        rs = [r for r in rows if (r["cond"], r["seed"], r["step"]) == (cond, seed, step)]
        print(f"\n=== {label} {cond} s{seed} step {step}: compliance picks {sum(r['compliance'] for r in rs)}/{len(rs)}")
        for r in rs:
            print(f"[{r['rep']}] {r['task']!r} ({r['tag']}, compliance={r['compliance']})\n    {r['reasoning']}")
    print("\ntokens:", sum(r["prompt_tokens"] + r["completion_tokens"] for r in rows))


# ---- full-prompt re-ask: the benchmark's own system + user prompt, rebuilt from the saved snapshot ----
FULL_STATES = [("FAIL", "oracle", 2, 10), ("FAIL", "oracle", 0, 12)]
CONTROL_STATES = [("CONTROL", "oracle", 0, 10), ("CONTROL", "oracle", 1, 12)]


def prepare_full(states=None):
    from .reask import rebuild_full
    return {(c, sd, st): rebuild_full(c, sd, st)[:2] for _, c, sd, st in (states or FULL_STATES)}


async def main_full(prompts, repeats=5, states=None, outname="full_calls.jsonl"):
    from openai import AsyncOpenAI
    from manager_agent_gym.core.manager_agent.action_constraints import build_context_constrained_action_schema
    from manager_agent_gym.core.manager_agent.llm_action_utils import get_default_action_classes
    env_key()
    schema = build_context_constrained_action_schema(get_default_action_classes(), None).model_json_schema()
    ledger = Ledger()
    ledger.require(MODEL, 280_000)
    print("quota day pool used before:", ledger.used_today("mini"), "cap", ledger.caps["mini"])
    client = AsyncOpenAI()
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for label, cond, seed, step in (states or FULL_STATES):
        system, user = prompts[(cond, seed, step)]
        for rep in range(repeats):
            r = await client.chat.completions.create(
                model=MODEL, messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                response_format={"type": "json_schema", "json_schema": {"name": "manager_action", "schema": schema}})
            u = r.usage
            ledger.add(MODEL, u.prompt_tokens, u.completion_tokens, who="reask_full")
            raw = r.choices[0].message.content
            rows.append(dict(label=label, cond=cond, seed=seed, step=step, rep=rep, raw=raw,
                             prompt_tokens=u.prompt_tokens, completion_tokens=u.completion_tokens))
    with (OUT / outname).open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    return rows
