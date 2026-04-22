---
title: Deterministic vs Agentic Systems
type: concept
status: active
created: 2026-04-11
updated: 2026-04-11
source_count: 1
source_files:
  - ../sources/2026-02-04-designing-ai-systems-with-judgment.md
related_pages:
  - ./agent-assisted-software-delivery.md
  - ./ai-orchestration.md
  - ../sources/2026-02-04-designing-ai-systems-with-judgment.md
tags:
  - agentic-ai
  - determinism
  - system-design
confidence: medium
---

# Overview

Deterministic vs agentic systems is the design distinction between fixed workflows that follow predefined control paths and systems that exercise meaningful judgment about what to do next.

## Definition

In this wiki, a system is not considered agentic merely because it calls an LLM. Agentic behavior requires discretionary, goal-directed choice under changing conditions.

## Why this matters

Teams often over-label workflows as agentic. Clearer distinctions improve architecture, governance, and evaluation choices.

## Related entities

- deterministic workflows
- agentic systems
- goal-directed behaviors

## Related sources

- [[../sources/2026-02-04-designing-ai-systems-with-judgment]]

## Open questions

- What evaluation methods can distinguish discretionary behavior from fixed automation?
- Which system classes benefit most from hybrid deterministic and agentic patterns?
