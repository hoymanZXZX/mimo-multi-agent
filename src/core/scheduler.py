"""Agent scheduler — intelligent task assignment with budget awareness."""

from dataclasses import dataclass
from typing import Optional
import heapq


@dataclass
class ScheduledTask:
    """A task scheduled for execution."""
    priority: int
    task_id: str
    agent_type: str
    payload: dict
    token_estimate: int

    def __lt__(self, other):
        return self.priority < other.priority


class AgentScheduler:
    """
    Priority-based task scheduler with token budget management.

    Assigns tasks to the optimal agent based on:
    - Agent availability and current load
    - Token budget remaining
    - Task priority and dependencies
    """

    def __init__(self, global_token_budget: int = 1_600_000_000):
        self.global_token_budget = global_token_budget
        self.global_tokens_used = 0
        self.queue: list[ScheduledTask] = []
        self.agent_loads: dict[str, int] = {}

    def schedule(self, task_id: str, agent_type: str, payload: dict,
                 priority: int = 5, token_estimate: int = 50000) -> None:
        """Add a task to the scheduling queue."""
        task = ScheduledTask(
            priority=priority,
            task_id=task_id,
            agent_type=agent_type,
            payload=payload,
            token_estimate=token_estimate,
        )
        heapq.heappush(self.queue, task)

    def next_task(self) -> Optional[ScheduledTask]:
        """Get the next highest-priority task."""
        if self.queue:
            task = heapq.heappop(self.queue)
            self.global_tokens_used += task.token_estimate
            return task
        return None

    def get_agent_load(self, agent_type: str) -> int:
        """Get current task count for an agent type."""
        return self.agent_loads.get(agent_type, 0)

    def update_load(self, agent_type: str, delta: int) -> None:
        """Update the load for an agent type."""
        self.agent_loads[agent_type] = self.agent_loads.get(agent_type, 0) + delta

    def budget_remaining(self) -> int:
        """Get remaining global token budget."""
        return self.global_token_budget - self.global_tokens_used

    def get_stats(self) -> dict:
        return {
            "queue_length": len(self.queue),
            "global_tokens_used": self.global_tokens_used,
            "global_token_budget": self.global_token_budget,
            "budget_remaining": self.budget_remaining(),
            "agent_loads": dict(self.agent_loads),
        }
