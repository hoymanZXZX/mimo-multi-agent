"""Quick start example for MiMo Multi-Agent System."""

import asyncio
from core.orchestrator import Orchestrator
from agents.planner import PlannerAgent
from agents.coder import CoderAgent
from agents.reviewer import ReviewerAgent
from agents.tester import TesterAgent


async def main():
    # Initialize orchestrator
    orch = Orchestrator(model="mimo-v2.5-pro")

    # Register agents
    agents = [
        PlannerAgent("planner-1", token_budget=500_000),
        CoderAgent("coder-1", token_budget=2_000_000),
        CoderAgent("coder-2", token_budget=2_000_000),
        ReviewerAgent("reviewer-1", token_budget=800_000),
        TesterAgent("tester-1", token_budget=1_200_000),
    ]

    for agent in agents:
        orch.register_agent(agent)

    # Create workflow
    workflow = orch.create_workflow("Quick API Build", [
        {"name": "plan", "agent": "planner"},
        {"name": "implement", "agent": "coder"},
        {"name": "review", "agent": "reviewer"},
        {"name": "test", "agent": "tester"},
    ])

    # Execute
    results = await orch.execute_workflow(
        workflow.id,
        initial_input={"requirements": "Build a user authentication API with JWT"}
    )

    # Print results
    for step_name, result in results.items():
        print(f"  {step_name}: {result.output} ({result.tokens_used} tokens)")

    # Stats
    stats = orch.get_stats()
    print(f"\nTotal tokens consumed: {stats['total_tokens_consumed']:,}")


if __name__ == "__main__":
    asyncio.run(main())
