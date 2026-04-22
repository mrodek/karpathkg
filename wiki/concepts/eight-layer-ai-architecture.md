---
title: Eight-Layer AI Architecture
type: concept
status: active
created: 2026-04-11
updated: 2026-04-11
source_count: 4
source_files:
  - ../sources/2026-02-10-designing-enterprise-generative-ai-platforms.md
  - ../sources/2026-02-16-from-pilots-to-platform.md
  - ../sources/2026-03-11-ai-orchestration-is-a-maturity-decision.md
  - ../sources/2026-02-25-building-an-enterprise-ai-gateway.md
related_pages:
  - ./enterprise-ai-platform-maturity.md
  - ./ai-gateway.md
  - ./ai-orchestration.md
  - ../overviews/enterprise-ai-platform-architecture.md
tags:
  - architecture
  - ai-platforms
  - reference-model
confidence: medium
---

# Overview

The eight-layer AI architecture is a reference model for separating responsibilities across enterprise AI platform concerns such as model access, runtime execution, orchestration, data infrastructure, lifecycle management, compute, developer experience, and governance.

## Definition

In this wiki, it is the main structural frame used across several related sources to reason about platform boundaries and migration sequencing.

## Why this matters

The model helps prevent responsibility collapse by making architectural layers explicit and governable.

## Related entities

- enterprise AI platform teams
- governance functions
- runtime and model access layers

## Related sources

- [[../sources/2026-02-10-designing-enterprise-generative-ai-platforms]]
- [[../sources/2026-02-16-from-pilots-to-platform]]
- [[../sources/2026-03-11-ai-orchestration-is-a-maturity-decision]]
- [[../sources/2026-02-25-building-an-enterprise-ai-gateway]]

## Open questions

- What is the cleanest named breakdown of all eight layers?
- Which layers are most often blurred together in early implementations?
