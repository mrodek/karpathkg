---
title: MCP
type: entity
status: active
created: 2026-04-12
updated: 2026-04-12
source_count: 1
source_files:
  - ../sources/2026-04-12-how-to-choose-an-agent-framework.md
related_pages:
  - ../concepts/agent-framework-selection.md
  - ../concepts/repo-centered-orchestration.md
tags:
  - protocol
  - agents
  - interoperability
confidence: medium
---

# Overview

MCP is treated in the current corpus as an interoperability protocol for exposing tools, prompts, and resources across clients and runtimes rather than as an orchestration runtime.

## Why this matters

It is strategically important because teams often confuse protocol interoperability with workflow orchestration, which leads to muddled architecture decisions.

## Key details

- Protocol layer, not runtime control plane
- Useful for cleaner cross-runtime integrations
- Does not replace persistence, orchestration, or workflow policy

## Related concepts

- [[../concepts/agent-framework-selection]]
- [[../concepts/repo-centered-orchestration]]

## Related sources

- [[../sources/2026-04-12-how-to-choose-an-agent-framework]]

## Open questions

- Where should MCP sit in a repo-centered delivery stack?
- What operational hygiene is needed once MCP servers proliferate?
