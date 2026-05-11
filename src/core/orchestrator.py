"""Core orchestrator — coordinates agent swarms and workflows."""

from dataclasses import dataclass, field
from typing import Any, Optional
import asyncio
import time
import uuid


@dataclass
class WorkflowStep:
    """A single step in a workflow DAG."""
    name: str
    agent_type: str
    input_source: str
    parallel: bool = False
    retry: int = 1
    gate: Optional[str] = None


@dataclass
class Workflow:
    """A complete workflow definition."""
    name: str
    steps: list[WorkflowStep]
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    status: str = "pending"


class Orchestrator:
    """
    Core orchestrator for the MiMo Multi-Agent System.

    Manages workflow execution, agent lifecycle, and task routing
    across the entire agent swarm.
    """

    def __init__(self, model: str = "mimo-v2.5-pro", max_concurrent: int = 50):
        self.model = model
        self.max_concurrent = max_concurrent
        self.workflows: dict[str, Workflow] = {}
        self.agents: dict[str, Any] = {}
        self.running_tasks: dict[str, asyncio.Task] = {}
        self.total_tokens_consumed = 0
        self._start_time = time.time()

    def register_agent(self, agent: Any) -> None:
        """Register an agent with the orchestrator."""
        self.agents[agent.agent_id] = agent

    def create_workflow(self, name: str, steps: list[dict]) -> Workflow:
        """Create a new workflow from a definition."""
        workflow_steps = [
            WorkflowStep(
                name=s["name"],
                agent_type=s["agent"],
                input_source=s.get("input", ""),
                parallel=s.get("parallel", False),
                retry=s.get("retry", 1),
                gate=s.get("gate"),
            )
            for s in steps
        ]
        workflow = Workflow(name=name, steps=workflow_steps)
        self.workflows[workflow.id] = workflow
        return workflow

    async def execute_workflow(self, workflow_id: str, initial_input: Any = None) -> dict:
        """Execute a workflow by running its steps in sequence/parallel."""
        workflow = self.workflows.get(workflow_id)
        if not workflow:
            raise ValueError(f"Workflow {workflow_id} not found")

        workflow.status = "running"
        results = {}
        current_input = initial_input

        for step in workflow.steps:
            agent = self._find_agent(step.agent_type)
            if not agent:
                raise RuntimeError(f"No agent of type '{step.agent_type}' available")

            task = {"input": current_input}
            result = await agent.execute(task)

            if not result.success:
                for attempt in range(step.retry):
                    result = await agent.execute(task)
                    if result.success:
                        break

            results[step.name] = result
            current_input = result.output
            self.total_tokens_consumed += result.tokens_used

        workflow.status = "completed"
        return results

    def _find_agent(self, agent_type: str) -> Optional[Any]:
        """Find an available agent of the given type."""
        for agent in self.agents.values():
            if agent.get_agent_type() == agent_type:
                return agent
        return None

    def get_stats(self) -> dict:
        """Get orchestrator statistics."""
        uptime = time.time() - self._start_time
        return {
            "registered_agents": len(self.agents),
            "workflows_created": len(self.workflows),
            "active_workflows": sum(1 for w in self.workflows.values() if w.status == "running"),
            "total_tokens_consumed": self.total_tokens_consumed,
            "uptime_seconds": round(uptime, 1),
        }
