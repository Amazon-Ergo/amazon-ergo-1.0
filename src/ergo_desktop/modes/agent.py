"""Agent mode for multi-step tasks with explicit approval before each action."""

from collections.abc import Callable
from ergo_desktop.backends.base import ErgoBackend
from ergo_desktop.models import AgentAction, Message


ApprovalCallback = Callable[[AgentAction], bool]
ExecutorCallback = Callable[[AgentAction], str]


class AgentRunner:
    """Plans multi-step tasks and requires user approval before executing each action."""

    def __init__(
        self,
        backend: ErgoBackend,
        approve_fn: ApprovalCallback,
        execute_fn: ExecutorCallback,
    ) -> None:
        self.backend = backend
        self.approve_fn = approve_fn
        self.execute_fn = execute_fn

    def plan_steps(self, goal: str) -> list[AgentAction]:
        """Ask the model to break a goal into numbered action steps."""
        prompt = (
            f"Break this task into concise, sequential steps (one per line):\n{goal}"
        )
        raw_plan = self.backend.generate([Message(role="user", content=prompt)])
        steps: list[AgentAction] = []
        for idx, line in enumerate(raw_plan.strip().splitlines(), start=1):
            cleaned = line.lstrip("0123456789.-) ").strip()
            if cleaned:
                steps.append(
                    AgentAction(
                        step_id=idx,
                        description=cleaned,
                        command_or_action=cleaned,
                    )
                )
        return steps

    def run(self, goal: str) -> list[tuple[AgentAction, str | None]]:
        """Iterate over planned steps, prompting for approval prior to every action."""
        results: list[tuple[AgentAction, str | None]] = []
        for action in self.plan_steps(goal):
            # Always pause for explicit approval before executing the action
            if not self.approve_fn(action):
                action.approved = False
                results.append((action, "Skipped (not approved)"))
                continue

            action.approved = True
            output = self.execute_fn(action)
            results.append((action, output))
        return results
