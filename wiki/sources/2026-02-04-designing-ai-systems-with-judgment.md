---
title: Designing AI Systems with Judgment: When to Stay Deterministic and When to Go Agentic
type: source
status: active
created: 2026-04-11
updated: 2026-04-11
author: Martin Rodek
published: 2026-02-04
ingested: 2026-04-11
canonical_url: https://medium.com/@martin_rodek/designing-ai-systems-with-judgment-when-to-stay-deterministic-and-when-to-go-agentic-597d2922bcfb
source_count: 1
source_files:
  - ../../raw/sources/Designing AI Systems with Judgment When to Stay Deterministic and When to Go Agentic.md
related_pages:
  - ../concepts/deterministic-vs-agentic-systems.md
  - ../concepts/agent-assisted-software-delivery.md
  - ../concepts/ai-orchestration.md
tags:
  - agentic-ai
  - system-design
  - determinism
  - decision-making
confidence: high
---

# Summary

This article distinguishes genuinely agentic systems from deterministic workflows that merely happen to call LLMs. Its central point is that discretion, goal-directed judgment, and dynamic choice of next action are what make a system agentic, not just the presence of model calls.

## Source metadata

- Title: Designing AI Systems with Judgment: When to Stay Deterministic and When to Go Agentic
- Author: Martin Rodek
- Date: 2026-02-04
- Source type: clipped web article
- Raw file: `raw/sources/Designing AI Systems with Judgment When to Stay Deterministic and When to Go Agentic.md`
- Canonical URL: https://medium.com/@martin_rodek/designing-ai-systems-with-judgment-when-to-stay-deterministic-and-when-to-go-agentic-597d2922bcfb

## Key takeaways

- Deterministic systems remain the right design for many compliance-heavy or straightforward workflows.
- Calling an LLM within a fixed sequence does not by itself make the workflow agentic.
- Agentic behavior requires meaningful discretion over what to do next in pursuit of a goal.
- Design clarity improves when teams explicitly separate deterministic control flow, probabilistic models, and truly goal-directed behavior.

## Important claims

- Much of what is labeled agentic AI is still automation with better language models.
- The question is not whether agentic behavior is fashionable, but whether the task actually benefits from judgment under changing conditions.
- Determinism and agentic behavior are complementary design choices, not ideological camps.

## Evidence notes

- The article uses investment management examples, but the framing generalizes well to enterprise system design.
- It gives the wiki a useful conceptual distinction that can anchor later architecture discussions.

## Entities

- deterministic workflows
- agentic systems
- goal-directed behavior

## Concepts

- discretionary control
- judgment in AI systems
- deterministic vs agentic design

## Open questions

- What tests best distinguish real agentic behavior from embellished automation?
- Which governance controls differ most between deterministic and agentic workflows?
- When should systems mix deterministic gating with agentic choice?

## Related pages

- [[../concepts/deterministic-vs-agentic-systems]]
- [[../concepts/agent-assisted-software-delivery]]
- [[../concepts/ai-orchestration]]
