---
title: Repo-Centered Orchestration
type: concept
status: active
created: 2026-04-12
updated: 2026-04-12
source_count: 2
source_files:
  - ../sources/2026-04-12-forward-deployed-playbook.md
  - ../sources/2026-04-12-how-to-choose-an-agent-framework.md
related_pages:
  - ./git-centric-delivery.md
  - ./agent-assisted-software-delivery.md
  - ./ticket-centric-coordination.md
  - ../sources/2026-04-12-forward-deployed-playbook.md
tags:
  - orchestration
  - repo-centered
  - agents
  - delivery
confidence: medium
---

# Overview

Repo-centered orchestration is the idea that canonical engineering artifacts, execution evidence, and completion state should live in the repository first, with external reporting or workflow surfaces acting as projections rather than as the primary system of record.

## Definition

In this wiki, it combines repository-held artifacts, agent-maintained updates, evidence-backed completion, and derived reporting overlays.

## Why this matters

It reduces drift between real engineering activity and management narratives, and it fits well with agent-assisted artifact maintenance.

## Related entities

- repositories
- reporting overlays
- agent runtimes

## Related sources

- [[../sources/2026-04-12-forward-deployed-playbook]]
- [[../sources/2026-04-12-how-to-choose-an-agent-framework]]

## Open questions

- Which external systems remain worth maintaining as bounded overlays?
- How should durable workflow runtimes integrate with repo-centered truth?
