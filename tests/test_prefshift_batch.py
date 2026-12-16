"""Tests of the k-actions-per-step variant, the decision log and the error capture.
Fake models only, network blocked. Needs the MA-Gym venv, so it is kept apart from test_prefshift.py.

    PYTHONPATH=src external/manager_agent_gym/.venv/Scripts/python.exe tests/test_prefshift_batch.py"""

import asyncio
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import fake_models as fm  # noqa: E402  (installs the network guard)

from prefshift import batch  # noqa: E402
from manager_agent_gym.core.manager_agent.prompts.structured_manager_prompts import STRUCTURED_MANAGER_SYSTEM_PROMPT_TEMPLATE as T  # noqa: E402
from manager_agent_gym.schemas.execution.manager_actions import AssignTaskAction  # noqa: E402
from examples.scenarios import SCENARIOS  # noqa: E402


def read_rows(run: Path):
    return [json.loads(x) for x in (run / "raw" / "steps.jsonl").read_text(encoding="utf-8").splitlines()]


def test_prompt_rewrite_changes_only_the_response_format():
    base = T.format(today_date="01.01.2027", available_actions="A", available_agents="B")
    new = batch.rewrite_response_format(base, 2)
    assert batch.OLD_ACTION not in new and "at most 2 independent actions" in new
    assert "for this step's actions" in new
    # everything outside those two bullets is unchanged
    assert new.replace(new[new.index("- reasoning:"):new.index("Act as a deliberate")], "") == \
        base.replace(base[base.index("- reasoning:"):base.index("Act as a deliberate")], "")
    try:
        batch.rewrite_response_format(base.replace("json of your choice", "json of the choice"), 2)
        raise AssertionError("a changed template must be refused")
    except ValueError:
        pass


def test_each_sub_action_is_validated_by_the_engine():
    wf = SCENARIOS["uk_university_accreditation"].create_workflow()
    wf.agents["worker"] = object()  # AssignTaskAction only checks membership
    ready = wf.get_ready_tasks()
    blocked = [t for t in wf.tasks.values() if t.status.value == "pending" and not t.subtasks][0]
    mk = lambda t: AssignTaskAction(reasoning="r", task_id=str(t.id), agent_id="worker", success=None, result_summary=None)
    act = batch.BatchAction(reasoning="r", actions=[mk(ready[0]), mk(blocked)], success=None, result_summary=None)
    res = asyncio.run(act.execute(wf, None))
    assert [r.success for r in act.results] == [True, False]
    assert "unmet dependencies" in act.results[1].summary
    assert wf.tasks[ready[0].id].assigned_agent_id == "worker" and wf.tasks[blocked.id].assigned_agent_id is None
    assert res.success and act.result_summary == "1 of 2 actions succeeded"


def test_batch_episode_starts_up_to_two_tasks_per_step_and_logs_every_decision():
    with tempfile.TemporaryDirectory() as d:
        run = fm.run_episode(Path(d), condition="oracle", actions_per_step=2, p_not_ready=0.3, p_dup=0.2, n_items=3)
        rows = read_rows(run)
        assert json.loads((run / "status.json").read_text())["status"] == "ok" and len(rows) == 16
        assert all(len(r["decisions"]) <= 2 for r in rows)            # capped at k
        assert any(len(r["decisions"]) == 2 for r in rows)
        assert any(r["dropped"] > 0 for r in rows)                     # the third item was dropped and counted
        outcomes = {x["outcome"] for r in rows for x in r["decisions"]}
        assert "productive" in outcomes and outcomes & {"noop_not_ready", "noop_duplicate_in_batch"}
        assert all(r["reasoning"] == "fake plan" for r in rows)       # raw reasoning is logged
        started = [len(r["completed"]) for r in rows]
        assert max(started) <= 2 + 1                                   # at most the k tasks of the previous step finish
        end = json.loads((run / "raw" / "snapshots" / "end.json").read_text(encoding="utf-8"))
        assert sum(t["status"] == "completed" for t in end["tasks"].values()) >= 10   # k=2 gets further than one per step
        cfg = json.loads((run / "config.json").read_text(encoding="utf-8"))
        assert cfg["actions_per_step"] == 2


def test_single_action_rows_keep_their_old_shape():
    with tempfile.TemporaryDirectory() as d:
        run = fm.run_episode(Path(d), condition="silent", actions_per_step=1)
        rows = read_rows(run)
        assert all(len(r["decisions"]) == 1 and r["outcome"] == r["decisions"][0]["outcome"] for r in rows)
        assert all(r["reasoning"] for r in rows)


def test_failed_calls_record_the_real_error_and_their_tokens():
    with tempfile.TemporaryDirectory() as d:
        run = fm.run_episode(Path(d), condition="silent", actions_per_step=1, p_fail=0.5)
        rows = read_rows(run)
        failed = [r for r in rows if r["outcome"] == "manager_call_failed"]
        assert failed and all("multi_tool_use.parallel" in r["error"]["text"] for r in failed)
        assert all(r["error"]["prompt_tokens"] == 1000 for r in failed)
        ledger = [json.loads(x) for x in (Path(d) / "ledger.jsonl").read_text().splitlines()]
        assert sum(x["who"] == "manager_failed" for x in ledger) == len(failed)   # failed calls are no longer missing


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
