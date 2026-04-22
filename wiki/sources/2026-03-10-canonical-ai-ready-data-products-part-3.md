---
title: Canonical AI-Ready Data Products Part 3: One Product, Four Projections
type: source
status: active
created: 2026-04-12
updated: 2026-04-12
author: Martin Rodek
published: 2026-03-10
ingested: 2026-04-12
canonical_url: ""
source_count: 1
source_files:
  - ../../raw/sources/Editing Canonical AI-Ready Data Products Part 3 — One Product, Four Projections.md
related_pages:
  - ../concepts/canonical-data-products.md
  - ../concepts/projection-layer-for-data-products.md
  - ../concepts/ontology-for-data-products.md
  - ../overviews/enterprise-ai-platform-architecture.md
tags:
  - data-products
  - projections
  - semantics
  - ai-platforms
confidence: medium
---

# Summary

This article argues that a single canonical data product should serve multiple consumer environments through projections rather than by allowing each interface to evolve its own interpretation. APIs, streams, relational schemas, and graph models are framed as generated projections of one authoritative product definition.

## Source metadata

- Title: Canonical AI-Ready Data Products Part 3: One Product, Four Projections
- Author: Martin Rodek
- Date: 2026-03-10
- Source type: clipped web article
- Raw file: `raw/sources/Editing Canonical AI-Ready Data Products Part 3 — One Product, Four Projections.md`
- Canonical URL: unavailable in clip; source appears to be an edit-view export rather than the public article URL

## Key takeaways

- A data product should be defined independently of the interface through which it is consumed.
- APIs, streams, relational views, and graph structures should be treated as projections of a canonical product contract.
- Projection discipline prevents divergence across operational, analytical, and reasoning-oriented environments.
- In fragmented enterprises, canonical product instances may need to be assembled from multiple contributing systems under explicit attribute ownership and lineage rules.

## Important claims

- Canonical does not mean one physical source system; it means one authoritative product definition.
- Projection layers are necessary to preserve meaning while adapting a product to different workloads.
- Product assembly pipelines become necessary when enterprise authority is fragmented across several operational systems.

## Evidence notes

- This source extends the canonical data products branch from definition and ontology into implementation patterns.
- Like Parts 1 and 2, the source provenance is weaker because the clip uses a Medium edit-style URL.

## Entities

- projection layer
- product assembly pipeline
- canonical product definition

## Concepts

- projection layer for data products
- product assembly
- one product multiple projections

## Open questions

- Which projections should be generated versus maintained manually?
- How should lineage and attribute ownership be represented in assembled products?
- What governance mechanisms keep projections from drifting over time?

## Related pages

- [[../concepts/canonical-data-products]]
- [[../concepts/projection-layer-for-data-products]]
- [[../concepts/ontology-for-data-products]]
- [[../overviews/enterprise-ai-platform-architecture]]
