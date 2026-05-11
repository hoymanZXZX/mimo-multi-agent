"""Planner agent — task decomposition and planning."""

from .base import BaseAgent, TaskResult, AgentStatus
import time
import uuid


class PlannerAgent(BaseAgent):
    """Decomposes complex requirements into actionable task graphs."""

    def get_agent_type(self) -> str:
        return "planner"

    async def execute(self, task: dict) -> TaskResult:
        self.status = AgentStatus.WORKING
        task_id = str(uuid.uuid4())[:8]
        start = time.time()

        requirements = task.get("requirements", "")
        subtasks = self._decompose(requirements)
        tokens = len(requirements.split()) * 3  # rough estimate

        self.tokens_consumed += tokens
        self.status = AgentStatus.COMPLETED

        result = TaskResult(
            agent_id=self.agent_id,
            task_id=task_id,
            output={"subtasks": subtasks, "total": len(subtasks)},
            tokens_used=tokens,
            duration_ms=(time.time() - start) * 1000,
            success=True,
        )
        self.task_history.append(result)
        return result

    def _decompose(self, requirements: str) -> list[dict]:
        """Break requirements into subtasks."""
        return [
            {"id": i + 1, "task": t.strip(), "priority": "high" if i < 2 else "medium"}
            for i, t in enumerate(requirements.split("\n"))
            if t.strip()
        ]
