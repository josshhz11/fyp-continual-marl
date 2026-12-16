"""Fake model calls for end-to-end tests of the runner. No API calls; the network is blocked.
Importing this module installs the guards, so import it only in a test process.

    run_episode(out_dir, condition, actions_per_step, ...) -> path of the run folder"""

import asyncio
import functools
import logging
import random
import socket
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

_connect = socket.socket.connect


def _guarded(self, addr):
    if isinstance(addr, tuple) and addr[0] not in ("127.0.0.1", "::1"):
        raise RuntimeError(f"network blocked: {addr}")
    return _connect(self, addr)


socket.socket.connect = _guarded
logging.disable(logging.CRITICAL)

from prefshift import budget  # noqa: E402
from prefshift import run as R  # noqa: E402
from prefshift.manager import RecordingManager  # noqa: E402
from manager_agent_gym.core.common.llm_interface import LLMInferenceTruncationError  # noqa: E402
from manager_agent_gym.core.manager_agent import structured_manager as sm  # noqa: E402
from manager_agent_gym.core.workflow_agents import ai_agent, human_agent, stakeholder_agent  # noqa: E402
from manager_agent_gym.schemas.core.resources import Resource  # noqa: E402
from manager_agent_gym.schemas.execution.manager_actions import AssignTaskAction  # noqa: E402
from manager_agent_gym.schemas.workflow_agents.outputs import AITaskOutput, HumanWorkOutput  # noqa: E402

R.cost_per_token = ai_agent.cost_per_token = stakeholder_agent.cost_per_token = lambda **kw: (0.0, 0.0)  # offline
STATE: dict = {}
_step = RecordingManager.step


async def _capture(self, workflow, *a, **kw):
    STATE["wf"] = workflow
    return await _step(self, workflow, *a, **kw)


RecordingManager.step = _capture


class _InstructorLike(Exception):
    """Stands in for instructor's InstructorRetryException (keeps the usage of the failed call)."""

    last_completion = types.SimpleNamespace(usage=types.SimpleNamespace(prompt_tokens=1000, completion_tokens=50))


def make_fake_manager(rng, p_fail=0.0, p_not_ready=0.0, p_dup=0.0, n_items=None):
    async def fake_manager(system_prompt, user_prompt, response_type, model, seed=None, **kw):
        if rng.random() < p_fail:  # same shape as llm_interface.generate_structured_response
            try:
                raise _InstructorLike("34 validation errors ... input_value='multi_tool_use.parallel'")
            except Exception:
                raise LLMInferenceTruncationError(
                    "LLM request failed", model=model,
                    provider_fields={"original_error": "34 validation errors ... 'multi_tool_use.parallel'",
                                     "error_type": "InstructorRetryException"})
        wf = STATE["wf"]
        ready = [t for t in wf.get_ready_tasks() if not t.assigned_agent_id]
        pending = [t for t in wf.tasks.values() if t.status.value == "pending" and not t.subtasks]
        agents = list(wf.agents)

        def assign(task):
            return AssignTaskAction(reasoning="fake", task_id=str(task.id), agent_id=rng.choice(agents),
                                    success=True, result_summary="fake")

        batch = "actions" in response_type.model_fields
        want = n_items or (3 if batch else 1)
        picks = rng.sample(ready, min(want, len(ready)))
        if pending and rng.random() < p_not_ready:
            picks.append(rng.choice(pending))
        if picks and rng.random() < p_dup:
            picks.append(picks[0])
        if not picks:
            picks = [rng.choice(list(wf.tasks.values()))]
        obj = (response_type(reasoning="fake plan", actions=[assign(t) for t in picks]) if batch
               else response_type(reasoning="fake plan", action=assign(picks[0])))
        object.__setattr__(obj, "_raw_response", types.SimpleNamespace(usage=types.SimpleNamespace(
            prompt_tokens=len(system_prompt + user_prompt) // 4, completion_tokens=100)))
        return obj
    return fake_manager


class FakeRunner:
    @classmethod
    async def run(cls, agent, prompt, **kw):
        res = [Resource(name="fake output", description="fake", content="A fake but non-empty deliverable.", content_type="text/plain")]
        kind = getattr(agent.output_type, "output_type", agent.output_type)
        out = (HumanWorkOutput(reasoning="r", resources=res, work_process="w", challenges_encountered=[],
                               confidence_level="high", quality_notes="q") if kind is HumanWorkOutput
               else AITaskOutput(reasoning="r", resources=res, confidence=0.8, execution_notes=[]))
        usage = types.SimpleNamespace(input_tokens=1000, output_tokens=200, requests=1, total_tokens=1200,
                                      input_tokens_details=types.SimpleNamespace(cached_tokens=0),
                                      output_tokens_details=types.SimpleNamespace(reasoning_tokens=0))
        return types.SimpleNamespace(final_output=out, context_wrapper=types.SimpleNamespace(usage=usage), raw_responses=[])


_REAL = (sm.generate_structured_response, ai_agent.Runner, human_agent.Runner, stakeholder_agent.Runner)


def run_episode(out_dir: Path, condition="oracle", actions_per_step=1, seed=0, steps=16, **fake_kw) -> Path:
    """One full episode with fake models; returns the run folder."""
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "INDEX.md").touch()
    R.RESULTS = out_dir
    R.Ledger = functools.partial(budget.Ledger, path=out_dir / "ledger.jsonl")
    sm.generate_structured_response = make_fake_manager(random.Random(seed + 1), **fake_kw)
    ai_agent.Runner = human_agent.Runner = stakeholder_agent.Runner = FakeRunner  # re-wrapped by run.instrument each time
    args = types.SimpleNamespace(
        workflow="uk_university_accreditation", condition=condition, shift="stress", stress_dim="regulatory_compliance",
        change_step=8, steps=steps, seed=seed, manager_model="gpt-4.1-mini", worker_model="gpt-4.1-mini",
        judge_model="o3", side_model="gpt-4.1-mini", variant="default", execute=True, actions_per_step=actions_per_step)
    before = set(p.name for p in out_dir.iterdir())
    asyncio.run(R.run(args))
    new = [p for p in out_dir.iterdir() if p.is_dir() and p.name not in before]
    return new[0]
