"""Tests for agent implementations."""

import pytest
import asyncio
from agents.planner import PlannerAgent
from agents.coder import CoderAgent
from agents.reviewer import ReviewerAgent
from agents.tester import TesterAgent


@pytest.fixture
def planner():
    return PlannerAgent(agent_id="test-planner-1", token_budget=500000)


@pytest.fixture
def coder():
    return CoderAgent(agent_id="test-coder-1", token_budget=2000000)


@pytest.mark.asyncio
async def test_planner_execute(planner):
    task = {"requirements": "Build REST API\nAdd authentication\nWrite tests"}
    result = await planner.execute(task)
    assert result.success
    assert result.output["total"] == 3
    assert planner.status.value == "completed"


@pytest.mark.asyncio
async def test_coder_execute(coder):
    task = {"specification": "Create a FastAPI endpoint for user registration"}
    result = await coder.execute(task)
    assert result.success
    assert result.output["files_generated"] > 0


def test_agent_stats(planner):
    stats = planner.get_stats()
    assert stats["agent_id"] == "test-planner-1"
    assert stats["type"] == "planner"
    assert stats["budget_remaining_pct"] == 100.0
