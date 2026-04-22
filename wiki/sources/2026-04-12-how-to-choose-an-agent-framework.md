---
title: How to Choose an Agent Framework: OpenAI Agents SDK vs LangGraph vs CrewAI, and Where MCP Fits
type: source
status: active
created: 2026-04-12
updated: 2026-04-12
author: unknown
published: 2026-04-12
ingested: 2026-04-12
canonical_url: ""
source_count: 1
source_files:
  - ../../raw/sources/draft_v2.md
related_pages:
  - ../concepts/agent-framework-selection.md
  - ../concepts/repo-centered-orchestration.md
  - ../concepts/ai-orchestration.md
  - ../entities/mcp.md
tags:
  - agents
  - frameworks
  - orchestration
  - mcp
confidence: medium
---

# Summary

This article argues that teams often ask the agent-framework question too late and too vaguely. Instead of treating every problem as a multi-agent orchestration problem, it recommends starting with the smallest control model that works, then choosing among skill files, lightweight SDKs, durable orchestration runtimes, or interoperability protocols based on the actual control problem.

## Source metadata

- Title: How to Choose an Agent Framework: OpenAI Agents SDK vs LangGraph vs CrewAI, and Where MCP Fits
- Author: not stated in the draft header
- Date: 2026-04-12 file date
- Source type: draft article
- Raw file: `raw/sources/draft_v2.md`
- Canonical URL: none

## Key takeaways

- The primary decision should be the control model, not the framework brand.
- Many use cases are better served by stable skill files or capability packs than by orchestration-heavy runtimes.
- OpenAI Agents SDK, LangGraph, CrewAI, Semantic Kernel, Google ADK, and PydanticAI fit different runtime and abstraction needs.
- MCP is strategically important as an interoperability protocol, but it is not itself an orchestration runtime.
- Durable workflow concerns such as persistence, resumability, approval routing, and replay should drive framework selection.

## Important claims

- Teams frequently over-adopt multi-agent structure before simpler control models have failed.
- Runtime architecture matters most when workflows need to branch, wait, resume, coordinate, or recover.
- Repo-centered and artifact-centered operating models remain relevant even when framework choice is under discussion.

## Evidence notes

- This is a framework-comparison draft rather than a vendor-neutral spec.
- It is especially useful for clarifying distinctions among orchestration, typed application design, and interoperability protocols.

## Entities

- OpenAI Agents SDK
- LangGraph
- CrewAI
- MCP

## Concepts

- agent framework selection
- control model selection
- smallest control model that works
- protocol vs runtime distinction

## Open questions

- Which framework choices best align with the repo-centered operating model emerging elsewhere in the wiki?
- When should teams graduate from skills or SDKs to durable orchestration runtimes?
- Which dimensions matter most in regulated environments versus product teams?

## Related pages

- [[../concepts/agent-framework-selection]]
- [[../concepts/repo-centered-orchestration]]
- [[../concepts/ai-orchestration]]
- [[../entities/mcp]]
