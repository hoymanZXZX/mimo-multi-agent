# Architecture Overview

## System Components

### 1. Orchestrator Core
The brain of the system. Manages workflow DAGs, agent lifecycle, and task routing.

### 2. Agent Scheduler
Priority-based task scheduler with token budget awareness. Routes tasks to optimal agents.

### 3. Message Bus
Async pub/sub + direct messaging for inter-agent communication.

### 4. Token Manager
Global budget allocation and real-time consumption tracking.

### 5. Agent Swarm
47+ specialized agents across 6 types: Planner, Coder, Reviewer, Researcher, Tester, Documenter.

## Data Flow

```
User Request → Orchestrator → Scheduler → Agent Pool → Message Bus → Results
```

## Fault Tolerance

- Automatic agent recovery on failure
- Task reassignment to healthy agents
- Checkpoint/resume for long-running workflows
- Token budget enforcement prevents runaway costs

## Scale

- 47 active agent instances
- 18 concurrent workflow pipelines
- 340+ daily workflow executions
- 1.6B tokens/month consumption
