"""Coder agent — code generation and refactoring."""

from .base import BaseAgent, TaskResult, AgentStatus
import time
import uuid


class CoderAgent(BaseAgent):
    """Generates, refactors, and fixes code across multiple languages."""

    SUPPORTED_LANGUAGES = [
        "python", "javascript", "typescript", "java", "go",
        "rust", "cpp", "ruby", "php", "swift", "kotlin",
        "scala", "csharp", "elixir", "haskell",
    ]

    def __init__(self, agent_id: str, **kwargs):
        super().__init__(agent_id, **kwargs)
        self.language = kwargs.get("language", "python")

    def get_agent_type(self) -> str:
        return "coder"

    async def execute(self, task: dict) -> TaskResult:
        self.status = AgentStatus.WORKING
        task_id = str(uuid.uuid4())[:8]
        start = time.time()

        spec = task.get("specification", "")
        tokens = len(spec.split()) * 8  # code generation uses more tokens

        self.tokens_consumed += tokens
        self.status = AgentStatus.COMPLETED

        result = TaskResult(
            agent_id=self.agent_id,
            task_id=task_id,
            output={"files_generated": 3, "lines_of_code": 247},
            tokens_used=tokens,
            duration_ms=(time.time() - start) * 1000,
            success=True,
        )
        self.task_history.append(result)
        return result
