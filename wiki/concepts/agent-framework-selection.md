---
title: Agent Framework Selection
type: concept
status: active
created: 2026-04-12
updated: 2026-04-12
source_count: 1
source_files:
  - ../sources/2026-04-12-how-to-choose-an-agent-framework.md
related_pages:
  - ./ai-orchestration.md
  - ./repo-centered-orchestration.md
  - ../entities/mcp.md
  - ../sources/2026-04-12-how-to-choose-an-agent-framework.md
tags:
  - agents
  - frameworks
  - orchestration
confidence: medium
---

# Overview

Agent framework selection is the decision process for choosing the smallest control model and runtime abstraction that fits a given agentic problem.

## Definition

In this wiki, it means distinguishing among skill files, lightweight SDKs, durable orchestration runtimes, opinionated multi-agent systems, typed application frameworks, and interoperability protocols.

## Why this matters

Teams often overbuild orchestration before their problem actually requires it, which adds coordination and debugging cost without improving outcomes.

## Related entities

- OpenAI Agents SDK
- LangGraph
- CrewAI
- MCP

## Related sources

- [[../sources/2026-04-12-how-to-choose-an-agent-framework]]

## Open questions

- What framework decision heuristics transfer well across regulated and non-regulated teams?
- When should a team switch from a simple control model to durable orchestration?
