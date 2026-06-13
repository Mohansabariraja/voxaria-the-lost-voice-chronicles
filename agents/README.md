# Agents — Voxaria

This directory contains the multi-agent system for Voxaria: The Lost Voice Chronicles.

## Overview

Four specialized agents collaborate via a shared orchestrator to deliver adaptive, memory-aware, accessible quest experiences.

| Agent | Role | Key Responsibility |
|-------|------|--------------------|
| Quest Agent | Narrative Driver | Story generation, quest selection, world state |
| Coach Agent | Motivational Guide | Encouragement, frustration detection, tone adaptation |
| Accessibility Agent | Inclusion Guardian | UI adaptation, reading level, voice support |
| Memory Agent | Keeper of Stories | Foundry IQ read/write, context distribution |

## Structure

```
agents/
├── orchestrator.py           ← Agent orchestrator — intent routing and dispatch
├── requirements.txt          ← Agent system dependencies
├── base_agent.py             ← Abstract base class for all agents
├── quest_agent.py            ← Quest Agent implementation
├── coach_agent.py            ← Coach Agent implementation
├── accessibility_agent.py    ← Accessibility Agent implementation
├── memory_agent.py           ← Memory Agent + Foundry IQ integration
├── prompts/
│   ├── quest_system.txt      ← Quest Agent system prompt
│   ├── coach_system.txt      ← Coach Agent system prompt
│   └── accessibility_system.txt ← Accessibility Agent system prompt
└── tests/
    ├── test_orchestrator.py
    ├── test_quest_agent.py
    └── test_memory_agent.py
```

## Getting Started

```bash
pip install -r requirements.txt
python orchestrator.py
```

## Agent Communication

Agents communicate via a shared in-memory context dict injected by the orchestrator.
The Memory Agent distributes the Foundry IQ payload to all other agents before each interaction.

See [`docs/agent-design.md`](../docs/agent-design.md) for full design documentation.
