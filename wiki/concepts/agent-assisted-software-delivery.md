---
title: Agent-Assisted Software Delivery
type: concept
status: active
created: 2026-04-11
updated: 2026-04-12
source_count: 3
source_files:
  - ../sources/2026-04-07-from-jira-to-agents.md
  - ../sources/2026-03-11-ai-orchestration-is-a-maturity-decision.md
  - ../sources/2026-04-12-forward-deployed-playbook.md
related_pages:
  - ./git-centric-delivery.md
  - ./ticket-centric-coordination.md
  - ./ai-orchestration.md
  - ./enterprise-ai-platform-maturity.md
  - ./forward-deployed-engineering.md
  - ./repo-centered-orchestration.md
  - ../sources/2026-04-07-from-jira-to-agents.md
  - ../sources/2026-03-11-ai-orchestration-is-a-maturity-decision.md
  - ../sources/2026-04-12-forward-deployed-playbook.md
tags:
  - agents
  - software-delivery
  - workflow
confidence: medium
---

# Overview

Agent-assisted software delivery treats LLM-based agents as active participants in planning, implementation, testing, documentation, review preparation, and status publication rather than as code autocomplete tools.

## Definition

In this wiki, the term refers to delivery workflows where agents can inspect the codebase, propose plans, update implementation artifacts, generate or update tests, summarize changes, and maintain surrounding documentation or reporting context.

## Why this matters

If agents can maintain more of the execution and reporting surface, the cost of keeping engineering artifacts current drops. That potentially changes which tools should sit at the center of delivery workflows.

This concept also intersects with platform maturity. As orchestration and runtime responsibility grow, the question is not only whether agents can help, but whether the underlying platform is mature enough for their coordination role to be safe and observable.

The forward-deployed manuscript extends this by emphasizing that agent assistance also needs an operating model for adoption, handoff, evidence, and institutional learning.

## Related entities

- Jira
- Git and pull request workflows

## Related sources

- [[../sources/2026-04-07-from-jira-to-agents]]
- [[../sources/2026-03-11-ai-orchestration-is-a-maturity-decision]]
- [[../sources/2026-04-12-forward-deployed-playbook]]

## Open questions

- Where do agents materially reduce coordination overhead versus just shifting it?
- What controls and evidence are needed before agent-maintained status becomes trustworthy?
- How should agent participation change as orchestration and platform complexity increase?
