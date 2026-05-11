"""Base agent class for all MiMo agents."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Optional
import time
import uuid


class AgentStatus(Enum):
    IDLE = "idle"
    WORKING = "working"
    WAITING = "waiting"
    ERROR = "error"
    COMPLETED = "completed"


@dataclass
class AgentMessage:
    """Message passed between agents."""
    sender: str
    receiver: str
    content: Any
    message_type: str = "task"
    timestamp: float = field(default_factory=time.time)
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])


@dataclass
class TaskResult:
    """Result from an agent task execution."""
    agent_id: str
    task_id: str
    output: Any
    tokens_used: int
    duration_ms: float
    success: bool
    error: Optional[str] = None


class BaseAgent(ABC):
    """Base class for all agents in the MiMo Multi-Agent System."""

    def __init__(self, agent_id: str, model: str = "mimo-v2.5-pro", token_budget: int = 500000):
        self.agent_id = agent_id
        self.model = model
        self.token_budget = token_budget
        self.tokens_consumed = 0
        self.status = AgentStatus.IDLE
        self.message_queue: list[AgentMessage] = []
        self.task_history: list[TaskResult] = []

    @abstractmethod
    async def execute(self, task: dict) -> TaskResult:
        """Execute a task and return the result."""
        ...

    @abstractmethod
    def get_agent_type(self) -> str:
        """Return the type identifier for this agent."""
        ...

    async def receive_message(self, message: AgentMessage) -> None:
        """Receive a message from another agent."""
        self.message_queue.append(message)

    async def send_message(self, receiver: str, content: Any, msg_type: str = "result") -> AgentMessage:
        """Send a message to another agent."""
        msg = AgentMessage(
            sender=self.agent_id,
            receiver=receiver,
            content=content,
            message_type=msg_type,
        )
        return msg

    def get_stats(self) -> dict:
        """Get agent statistics."""
        return {
            "agent_id": self.agent_id,
            "type": self.get_agent_type(),
            "model": self.model,
            "status": self.status.value,
            "tokens_consumed": self.tokens_consumed,
            "token_budget": self.token_budget,
            "tasks_completed": len(self.task_history),
            "budget_remaining_pct": round(
                (1 - self.tokens_consumed / self.token_budget) * 100, 1
            ) if self.token_budget > 0 else 0,
        }
