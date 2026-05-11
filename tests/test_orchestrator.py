"""Tests for the orchestrator."""

import pytest
import asyncio
from core.orchestrator import Orchestrator
from agents.planner import PlannerAgent
from agents.coder import CoderAgent


@pytest.fixture
def orchestrator():
    return Orchestrator(model="mimo-v2.5-pro")


@pytest.fixture
def agents():
    return [
        PlannerAgent(agent_id="planner-1"),
        CoderAgent(agent_id="coder-1"),
    ]


def test_register_agents(orchestrator, agents):
    for agent in agents:
        orchestrator.register_agent(agent)
    assert len(orchestrator.agents) == 2


def test_create_workflow(orchestrator, agents):
    for agent in agents:
        orchestrator.register_agent(agent)
    workflow = orchestrator.create_workflow("test-pipeline", [
        {"name": "plan", "agent": "planner"},
        {"name": "code", "agent": "coder"},
    ])
    assert workflow.name == "test-pipeline"
    assert len(workflow.steps) == 2
    assert workflow.status == "pending"


def test_orchestrator_stats(orchestrator, agents):
    for agent in agents:
        orchestrator.register_agent(agent)
    stats = orchestrator.get_stats()
    assert stats["registered_agents"] == 2
    assert stats["workflows_created"] == 0
