"""The benchmark's CoT manager plus recording, the weights-position variant and the
tracker condition. With variant "default" and no tracker, the prompt is unchanged."""

import hashlib
from uuid import UUID

from . import magym  # noqa: F401  (sys.path)
from pydantic import BaseModel

from manager_agent_gym.core.common.llm_interface import generate_structured_response
from manager_agent_gym.core.manager_agent import structured_manager as sm

from .derived import total_variation

PROFILE_HEADER = "### Stakeholder Profile (public)"

# Filled by run.instrument() when a manager model call fails; read and cleared by RecordingManager.step.
LAST_ERROR: dict = {}


def note_error(exc: BaseException) -> dict:
    """The real reason behind a failed manager call, and the tokens it used.
    MA-Gym labels every such failure "Provider refusal" and drops the usage, which Instructor keeps
    on the exception chained as __context__ (last_completion.usage)."""
    fields = getattr(exc, "provider_fields", None) or {}
    cause = exc.__context__ if exc.__context__ is not None else exc.__cause__
    usage = getattr(getattr(cause, "last_completion", None), "usage", None)
    info = {
        "type": fields.get("error_type", type(exc).__name__),
        "text": str(fields.get("original_error", exc))[:2000],
        "prompt_tokens": int(getattr(usage, "prompt_tokens", 0) or 0),
        "completion_tokens": int(getattr(usage, "completion_tokens", 0) or 0),
    }
    LAST_ERROR.clear()
    LAST_ERROR.update(info)
    return info


class WeightItem(BaseModel):
    dimension: str
    weight: float


class WeightEstimate(BaseModel):
    weights: list[WeightItem]


def move_profile_to_top(prompt: str) -> str:
    start = prompt.index(PROFILE_HEADER)
    block, rest = prompt[start:].strip(), prompt[:start].rstrip()
    return f"\n{block}\n\n{rest.lstrip()}\n"


def classify(action, workflow) -> str:
    """Outcome of the action, judged against the state the manager acted on."""
    kind = action.action_type
    if kind == "failed_action":
        return "manager_call_failed"
    if kind != "assign_task":
        return "noop" if kind == "noop" else "other"
    try:
        tid = UUID(str(action.task_id))
    except ValueError:
        return "noop_malformed_id"
    task = workflow.tasks.get(tid)
    if task is None:
        return "noop_unknown_task"
    if action.agent_id not in workflow.agents:
        return "noop_unknown_agent"
    if task.subtasks:
        return "noop_composite_parent"
    if task.status.value in ("completed", "running"):
        return f"noop_already_{task.status.value}"
    # the engine rejects these (AssignTaskAction.execute, fork Fix 3)
    if task.status.value not in ("pending", "ready"):
        return f"noop_status_{task.status.value}"
    if not task.is_ready_to_start({k for k, t in workflow.tasks.items() if t.status.value == "completed"}):
        return "noop_not_ready"
    if task.assigned_agent_id == action.agent_id:
        return "noop_already_assigned"
    if task.assigned_agent_id:
        return "reassigned_before_start"
    return "productive"


class RecordingManager(sm.ChainOfThoughtManagerAgent):
    def __init__(self, preferences, model_name, ledger, tags, shift, truth_at, variant="default", tracker=False):
        super().__init__(preferences=preferences, model_name=model_name)
        self.ledger, self.tags, self.shift, self.truth_at = ledger, tags, shift, truth_at
        self.variant, self.tracker = variant, tracker
        self.rows: dict[int, dict] = {}
        self.prompts: dict[int, dict] = {}
        self._estimate: dict | None = None
        self._window: list[str] = []
        self._step = 0

    async def create_observation(self, *args, **kwargs):
        obs = await super().create_observation(*args, **kwargs)
        self._window = [str(m.message_id) for m in obs.recent_messages[:10]]
        return obs

    def _get_system_prompt(self, available_agent_metadata):
        text = super()._get_system_prompt(available_agent_metadata)
        self.prompts.setdefault(self._step, {})["system"] = text
        return text

    def _prepare_context(self, observation):
        text = super()._prepare_context(observation)
        if self._estimate is not None:
            lines = "\n".join(f"{k}: {v:.2f}" for k, v in self._estimate.items())
            text += f"\n### Your current estimate of stakeholder weights\n{lines}\n"
        if self.variant == "weights_top":
            text = move_profile_to_top(text)
        self.prompts.setdefault(self._step, {})["user"] = text
        return text

    async def _track(self, profile, comm, model_dims):
        """Tracker condition: write an explicit weight vector before acting."""
        msgs = comm.get_all_messages()[:10] if comm else []
        prior = self._estimate or {}
        user = (
            f"Stakeholder weights given at the start:\n{profile.preference_summary}\n\n"
            f"Your previous estimate: {prior or 'none'}\n\nRecent messages (newest first):\n"
            + ("\n".join(f"- {m.sender_id}: {m.content[:140]}" for m in msgs) or "(none)")
            + f"\n\nGive your current estimate of the weights for exactly these dimensions: {model_dims}. They must sum to 1."
        )
        self.ledger.require(self.model_name, 2_000)
        result = await generate_structured_response(
            system_prompt="You estimate a stakeholder's current preference weights.",
            user_prompt=user, response_type=WeightEstimate, model=self.model_name, seed=self._seed,
        )
        u = result._raw_response.usage
        self.ledger.add(self.model_name, u.prompt_tokens, u.completion_tokens, who="tracker")
        raw = {w.dimension: max(0.0, w.weight) for w in result.weights if w.dimension in model_dims}
        total = sum(raw.values())
        if total > 0:
            self._estimate = {d: raw.get(d, 0.0) / total for d in model_dims}

    async def step(self, workflow, execution_state, stakeholder_profile, current_timestep, running_tasks,
                   completed_task_ids, failed_task_ids, communication_service=None, previous_reward=0.0, done=False):
        self._step = current_timestep
        LAST_ERROR.clear()
        # Checked here, outside take_action, whose except-all would swallow it.
        self.ledger.require(self.model_name, 20_000)
        distance = None
        if self.tracker:
            await self._track(stakeholder_profile, communication_service, list(self.shift["before"]))
            if self._estimate:
                distance = total_variation(self._estimate, self.truth_at(current_timestep))
        action = await super().step(
            workflow=workflow, execution_state=execution_state, stakeholder_profile=stakeholder_profile,
            current_timestep=current_timestep, running_tasks=running_tasks, completed_task_ids=completed_task_ids,
            failed_task_ids=failed_task_ids, communication_service=communication_service,
        )
        # A batch action (prefshift.batch.BatchAction) carries several sub-actions in `.actions`.
        subs = getattr(action, "actions", None)
        seen: set = set()
        decisions = [self._decision(a, workflow, seen) for a in (subs if subs is not None else [action])]
        prompt = self.prompts.get(current_timestep, {})
        row = {"step": current_timestep, "action_type": action.action_type}
        if subs is None:
            row.update({k: decisions[0][k] for k in ("task_id", "task_name", "task_dimension", "agent", "outcome", "noop")})
        else:
            row.update(task_id=None, task_name=None, task_dimension=None, agent=None, outcome="batch",
                       noop=all(d["noop"] for d in decisions), dropped=getattr(action, "dropped", 0))
        row.update({
            "decisions": decisions,  # one entry per sub-action; one entry for a single action
            "reasoning": (getattr(action, "reasoning", "") or "")[:4000],
            "error": dict(LAST_ERROR) or None,  # real cause of a failed model call
            "window_message_ids": self._window,
            "prompt_sha256": hashlib.sha256((prompt.get("system", "") + prompt.get("user", "")).encode()).hexdigest(),
            "tracker_estimate": self._estimate,
            "tracker_distance": distance,
        })
        self.rows[current_timestep] = row
        return action

    def _decision(self, action, workflow, seen: set) -> dict:
        """Label one action against the state the manager acted on."""
        outcome = classify(action, workflow)
        task_id = str(getattr(action, "task_id", "") or "") or None
        if task_id and task_id in seen and outcome in ("productive", "reassigned_before_start", "noop_already_assigned"):
            outcome = "noop_duplicate_in_batch"
        if task_id:
            seen.add(task_id)
        task = next((t for k, t in workflow.tasks.items() if str(k) == task_id), None) if task_id else None
        return {
            "action_type": action.action_type,
            "task_id": task_id,
            "task_name": task.name if task else None,
            "task_dimension": self.tags.get(task.name) if task else None,
            "agent": getattr(action, "agent_id", None),
            "outcome": outcome,
            "noop": outcome.startswith("noop") or outcome == "manager_call_failed",
        }
