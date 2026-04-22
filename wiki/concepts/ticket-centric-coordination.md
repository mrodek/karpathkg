---
title: Ticket-Centric Coordination
type: concept
status: active
created: 2026-04-11
updated: 2026-04-11
source_count: 1
source_files:
  - ../sources/2026-04-07-from-jira-to-agents.md
related_pages:
  - ./agent-assisted-software-delivery.md
  - ./git-centric-delivery.md
  - ../sources/2026-04-07-from-jira-to-agents.md
tags:
  - jira
  - planning
  - coordination
confidence: medium
---

# Overview

Ticket-centric coordination organizes software delivery around planning and tracking tools that require humans to maintain task state, dependencies, and reporting as distinct artifacts.

## Definition

In this wiki, the term refers to workflows where systems like Jira act as a central coordination surface for execution status, planning structure, and management visibility.

## Why this matters

This model historically solved real coordination problems, but it can create drift when the authoritative evidence of work already exists in code, reviews, CI, tests, runbooks, and dashboards.

## Related entities

- Jira
- backlog and sprint workflows

## Related sources

- [[../sources/2026-04-07-from-jira-to-agents]]

## Open questions

- When does ticket-centric coordination still add enough value to justify its maintenance cost?
- Which coordination problems remain fundamentally organizational rather than technical?
