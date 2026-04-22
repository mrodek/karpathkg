---
title: Git-Centric Delivery
type: concept
status: active
created: 2026-04-11
updated: 2026-04-12
source_count: 2
source_files:
  - ../sources/2026-04-07-from-jira-to-agents.md
  - ../sources/2026-04-12-forward-deployed-playbook.md
related_pages:
  - ./agent-assisted-software-delivery.md
  - ./ticket-centric-coordination.md
  - ./repo-centered-orchestration.md
  - ../sources/2026-04-07-from-jira-to-agents.md
  - ../sources/2026-04-12-forward-deployed-playbook.md
tags:
  - git
  - software-delivery
  - workflow
confidence: medium
---

# Overview

Git-centric delivery is the idea that the repository and its adjacent systems should be the primary home of engineering truth.

## Definition

The model centers repositories, pull requests, CI, tests, evaluations, ownership metadata, and generated dashboards instead of relying on a manually maintained ticket layer as the main execution system.

## Why this matters

A Git-centric model promises lower drift between reported status and actual engineering evidence. It becomes more attractive as automation and agents make it easier to keep repository-adjacent artifacts current.

The forward-deployed playbook strengthens this by arguing that canonical repo artifacts, agent-maintained updates, and evidence-backed completion can become the basis for reporting and operational coordination.

## Related entities

- Jira
- CI systems
- pull requests

## Related sources

- [[../sources/2026-04-07-from-jira-to-agents]]
- [[../sources/2026-04-12-forward-deployed-playbook]]

## Open questions

- What non-code coordination needs remain poorly served by a Git-centric workflow?
- How much metadata discipline is required for this model to work reliably at scale?
