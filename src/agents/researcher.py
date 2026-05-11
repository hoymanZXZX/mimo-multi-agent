"""Researcher agent — information gathering and analysis."""

from .base import BaseAgent, TaskResult, AgentStatus
import time
import uuid


class ResearcherAgent(BaseAgent):
    """Gathers context from documentation, APIs, and knowledge bases."""

    def get_agent_type(self) -> str:
        return "researcher"

    async def execute(self, task: dict) -> TaskResult:
        self.status = AgentStatus.WORKING
        task_id = str(uuid.uuid4())[:8]
        start = time.time()

        query = task.get("query", "")
        tokens = len(query.split()) * 10

        self.tokens_consumed += tokens
        self.status = AgentStatus.COMPLETED

        result = TaskResult(
            agent_id=self.agent_id,
            task_id=task_id,
            output={"sources": 12, "relevance_score": 0.94, "summary_length": 2800},
            tokens_used=tokens,
            duration_ms=(time.time() - start) * 1000,
            success=True,
        )
        self.task_history.append(result)
        return result
