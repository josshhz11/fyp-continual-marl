"""Harness variant: up to k actions per step (e.g. assign two ready tasks, or message and assign).

Lives in src/ and does not edit the fork. The engine only needs `.execute()` on the manager's
action (engine.py:428) and a recordable result (interface.py on_action_executed), so a composite
action that runs the ordinary actions one after another is enough. Every sub-action goes through
the engine's own validation, so a task that is not ready is still rejected.

What changes against the benchmark manager (the ONLY differences):
  1. the model may return `actions: [...]` (a list) instead of a single `action`;
  2. two lines of the system prompt's "Response Format" are rewritten (see rewrite_response_format);
  3. items beyond k are dropped and counted; the fork's own bulk action AssignTasksToAgentsAction
     is NOT used because it skips the readiness check and has no cap."""

from typing import Any, Literal, Union

from pydantic import BaseModel, Field

from . import magym  # noqa: F401  (sys.path)
from manager_agent_gym.core.manager_agent import structured_manager as sm
from manager_agent_gym.core.common.llm_interface import LLMInferenceTruncationError
from manager_agent_gym.schemas.execution.manager_actions import ActionResult, BaseManagerAction, FailedAction

from .manager import RecordingManager

OLD_REASONING = (
    "- reasoning: str, a detailed strategic plan for the next action, referencing constraints/tradeoffs "
    "and, when relevant, elicited preferences. This should carefully balance future workflow progress "
    "and stakeholder preferences."
)
OLD_ACTION = (
    '- action: json, the json of your choice of next action (e.g. "assign_task", "refine_task"....) '
    "with all required parameters which will then be applied to the workflow."
)


def rewrite_response_format(prompt: str, k: int) -> str:
    """Replace the single-action response format with a list of up to k actions. Fails loudly if the
    benchmark's template changed, so a silent mismatch cannot slip into a run."""
    for old in (OLD_REASONING, OLD_ACTION):
        if prompt.count(old) != 1:
            raise ValueError("system prompt template changed; update prefshift.batch.OLD_* before running")
    new_reasoning = OLD_REASONING.replace("for the next action", "for this step's actions")
    new_actions = (
        f"- actions: a json list of at most {k} independent actions, applied in order within this one "
        f'step (e.g. {k} "assign_task" actions for different ready tasks, or a "send_message" and an '
        f'"assign_task"). Each item has the same fields as a single action. Items beyond {k} are ignored.'
    )
    return prompt.replace(OLD_REASONING, new_reasoning).replace(OLD_ACTION, new_actions)


class BatchAction(BaseManagerAction):
    """Several ordinary actions executed in order within one step."""

    action_type: Literal["batch"] = "batch"
    actions: list[Any] = Field(default_factory=list)
    dropped: int = 0
    results: list[Any] = Field(default_factory=list)

    async def execute(self, workflow, communication_service=None) -> ActionResult:
        self.results = []
        for sub in self.actions:
            try:
                res = await sub.execute(workflow, communication_service)
            except Exception as e:  # same policy as the engine: one bad action must not stop the step
                res = ActionResult(action_type="failed_action", kind="failed_action", success=False,
                                   summary=f"Failed: {type(e).__name__}: {str(e)[:200]}", data={})
            self.results.append(res)
        ok = [r for r in self.results if r.success]
        self.success = bool(ok)
        self.result_summary = f"{len(ok)} of {len(self.results)} actions succeeded"
        return ActionResult(
            action_type=self.actions[0].action_type if self.actions else "noop",
            kind="mutation" if ok else "failed_action", success=self.success,
            summary="; ".join(r.summary for r in self.results) or "empty batch", data={},
        )


def build_batch_schema(action_classes: list[type[BaseManagerAction]], k: int):
    union: Any = Union[tuple(action_classes)] if len(action_classes) > 1 else action_classes[0]

    class ConstrainedBatchAction(BaseModel):
        reasoning: str = Field(description="Your reasoning for choosing these actions to advance the workflow")
        actions: list[union] = Field(description=f"At most {k} actions to apply in order this step")  # type: ignore

    return ConstrainedBatchAction


class BatchManager(RecordingManager):
    def __init__(self, *args, actions_per_step: int = 2, **kw):
        super().__init__(*args, **kw)
        if actions_per_step < 2:
            raise ValueError("use RecordingManager for one action per step")
        self.k = actions_per_step

    def _get_system_prompt(self, available_agent_metadata):
        text = rewrite_response_format(super(RecordingManager, self)._get_system_prompt(available_agent_metadata), self.k)
        self.prompts.setdefault(self._step, {})["system"] = text
        return text

    async def take_action(self, observation) -> BaseManagerAction:
        try:
            schema = build_batch_schema(self.action_classes, self.k)
            system_prompt = self._get_system_prompt(observation.available_agent_metadata)
            user_prompt = self._prepare_context(observation)
            # looked up on the module at call time so run.instrument() can wrap it
            parsed = await sm.generate_structured_response(
                system_prompt=system_prompt, user_prompt=user_prompt, response_type=schema,
                model=self.model_name, seed=self._seed,
            )
            return BatchAction(
                reasoning=parsed.reasoning, actions=list(parsed.actions[: self.k]),
                dropped=max(0, len(parsed.actions) - self.k), success=None, result_summary=None,
            )
        except LLMInferenceTruncationError as e:
            reason = (e.provider_fields.get("refusal_text") or e.provider_fields.get("finish_reason") or "provider refusal")
            msg = f"Provider refusal: {str(reason).strip()}. Observing without action this step."
            return FailedAction(reasoning=msg, metadata={"error": str(e)[:500]}, success=False, result_summary=msg)
        except Exception as e:
            msg = f"Structured manager failed to take action: {type(e).__name__}: {str(e)[:300]}"
            return FailedAction(reasoning=msg, metadata={"error": str(e)[:500]}, success=False, result_summary=msg)

    def on_action_executed(self, timestep, action, action_result):
        """Record one history entry per sub-action (ActionResult has no 'batch' type)."""
        if not isinstance(action, BatchAction):
            return super().on_action_executed(timestep, action, action_result)
        for sub, res in zip(action.actions, action.results):
            self.record_action(ActionResult(
                kind=res.kind, timestep=timestep, action_type=sub.action_type, summary=res.summary,
                data={}, success=res.success,
            ))
        if not action.actions:
            self.record_action(ActionResult(kind="noop", timestep=timestep, action_type="noop",
                                            summary="Empty batch", data={}, success=False))
