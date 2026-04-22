---
title: AI Gateway
type: concept
status: active
created: 2026-04-11
updated: 2026-04-11
source_count: 2
source_files:
  - ../sources/2026-02-25-building-an-enterprise-ai-gateway.md
  - ../sources/2026-02-10-designing-enterprise-generative-ai-platforms.md
related_pages:
  - ./eight-layer-ai-architecture.md
  - ./enterprise-ai-platform-maturity.md
  - ./ai-orchestration.md
  - ../sources/2026-02-25-building-an-enterprise-ai-gateway.md
tags:
  - gateway
  - control-plane
  - ai-platforms
confidence: medium
---

# Overview

The AI gateway is the model access boundary between applications and providers in an enterprise AI platform.

## Definition

In this wiki, it refers to an enforceable control plane that centralizes model routing, guardrails, policy, failover, and cost visibility rather than leaving those concerns embedded in application code.

## Why this matters

Without a mandatory model access boundary, governance fragments across teams and provider-specific behavior becomes difficult to control consistently.

## Related entities

- model providers
- application teams
- control planes

## Related sources

- [[../sources/2026-02-25-building-an-enterprise-ai-gateway]]
- [[../sources/2026-02-10-designing-enterprise-generative-ai-platforms]]

## Open questions

- How strict should gateway enforcement be for experimentation versus production traffic?
- Which capabilities belong in the gateway versus in higher orchestration layers?
