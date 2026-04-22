---
title: Wiki Log
type: overview
status: active
created: 2026-04-11
updated: 2026-04-12
source_count: 0
source_files: []
related_pages:
  - wiki/index.md
tags:
  - log
---

# Wiki Log

Chronological record of ingest, query-save, and lint operations.

## [2026-04-12] ingest | BNY FDE Role Description

Ingested `raw/sources/BNY FDE Role Description.pdf`.

Created:

- `wiki/sources/2026-04-12-bny-fde-role-description.md`

Updated:

- `wiki/concepts/forward-deployed-engineering.md`
- `wiki/entities/bny.md`
- `wiki/overviews/bny-ai-reinvention.md`
- `wiki/index.md`

Notes:

- The source is a PDF role description rather than an article, and text extraction was not available locally because the PDF appears image-based.
- The ingest was based on direct visual inspection of rendered page images.

## [2026-04-12] lint | First structural health check

Reviewed the current wiki structure across source pages, concepts, entities, overviews, and raw-source workflow.

Quick fixes applied:

- updated `wiki/log.md` frontmatter to reflect the current modification date

Findings:

- `raw/inbox/` still contains many already-processed source files, so inbox no longer cleanly means "unprocessed"
- `raw/inbox/.obsidian/` is still present and does not belong in the raw source layer
- several source pages rely on edit-style Medium URLs or no canonical URL, so provenance is weaker in the canonical data products and governance cluster
- manuscript source pages are intentionally high-level and would benefit from later second-pass decomposition into chapter-level concepts or analyses
- `wiki/analyses/` is still empty even though the corpus is now large enough to support durable synthesis pages
- the `entities/` layer is no longer empty, but remains intentionally sparse; this still looks correct rather than incomplete

Recommendations:

- move processed raw files from `raw/inbox/` to `raw/sources/` once the current batch is considered stable
- remove or relocate `raw/inbox/.obsidian/`
- create the first analysis page from a cross-source synthesis question
- consider a second-pass decomposition of the manuscript sources if they become central references

## [2026-04-12] query | Enterprise AI operating model synthesis

Created the first durable analysis page:

- `wiki/analyses/2026-04-12-enterprise-ai-operating-model-synthesis.md`

Updated:

- `wiki/index.md`

Notes:

- The analysis synthesizes the delivery, platform maturity, governance, and data-contract branches of the wiki.
- Processed raw sources were also moved from `raw/inbox/` to `raw/sources/`, and source-page raw file references were updated accordingly.

## [2026-04-12] query | When and how to choose an orchestration layer

Created:

- `wiki/analyses/2026-04-12-when-and-how-to-choose-an-orchestration-layer.md`

Updated:

- `wiki/index.md`

Notes:

- This analysis synthesizes the orchestration, maturity, framework-selection, and repo-centered operating-model branches.

## [2026-04-12] query | When is LangGraph overkill?

Created:

- `wiki/analyses/2026-04-12-when-is-langgraph-overkill.md`

Updated:

- `wiki/index.md`

Notes:

- This analysis distills a framework-selection heuristic from the orchestration and maturity branches of the wiki.

## [2026-04-12] query | How FDE should be organized in a regulated enterprise

Created:

- `wiki/analyses/2026-04-12-how-fde-should-be-organized-in-a-regulated-enterprise.md`

Updated:

- `wiki/index.md`

Notes:

- This analysis uses the BNY FDE role description as concrete evidence for how a forward-deployed function should be structured inside a regulated institution.

## [2026-04-12] query | How ArchiMate could help the FDE intake process

Created:

- `wiki/analyses/2026-04-12-how-archimate-could-help-fde-intake.md`

Updated:

- `wiki/index.md`

Notes:

- This analysis frames ArchiMate as a lightweight intake-modeling aid rather than a heavyweight documentation requirement.

## [2026-04-12] ingest | BNY, forward deployment, and agent framework selection

Ingested:

- `raw/inbox/manuscript_ch01_ch19.md`
- `raw/inbox/consolidated_manuscript_full.md`
- `raw/inbox/draft_v2.md`

Created:

- `wiki/sources/2026-04-12-bny-ai-reinvention-manuscript.md`
- `wiki/sources/2026-04-12-forward-deployed-playbook.md`
- `wiki/sources/2026-04-12-how-to-choose-an-agent-framework.md`
- `wiki/concepts/forward-deployed-engineering.md`
- `wiki/concepts/repo-centered-orchestration.md`
- `wiki/concepts/agent-framework-selection.md`
- `wiki/concepts/financial-infrastructure-platforms.md`
- `wiki/entities/bny.md`
- `wiki/entities/mcp.md`
- `wiki/overviews/bny-ai-reinvention.md`

Updated:

- `wiki/concepts/agent-assisted-software-delivery.md`
- `wiki/concepts/git-centric-delivery.md`
- `wiki/overviews/project-overview.md`
- `wiki/index.md`

Notes:

- These sources were broader manuscripts and drafts rather than clipped articles, so the summaries are more top-down and structure-driven.
- The `entities/` folder is no longer empty because `BNY` and `MCP` are now durable enough to justify dedicated pages.

## [2026-04-12] ingest | New canonical data products and governance sources

Ingested:

- `raw/inbox/Editing Canonical AI-Ready Data Products Part 2 — Ontology and the Stability of Meaning.md`
- `raw/inbox/Editing Canonical AI-Ready Data Products Part 3 — One Product, Four Projections.md`
- `raw/inbox/Editing The Need for Human in the Loop AI Driven Architecture.md`

Created:

- `wiki/sources/2026-03-07-canonical-ai-ready-data-products-part-2.md`
- `wiki/sources/2026-03-10-canonical-ai-ready-data-products-part-3.md`
- `wiki/sources/2026-03-10-the-need-for-human-in-the-loop-ai-driven-architecture.md`
- `wiki/concepts/ontology-for-data-products.md`
- `wiki/concepts/projection-layer-for-data-products.md`
- `wiki/concepts/human-in-the-loop-ai-architecture.md`

Updated:

- `wiki/concepts/canonical-data-products.md`
- `wiki/concepts/data-architecture-for-agentic-ai.md`
- `wiki/overviews/enterprise-ai-platform-architecture.md`
- `wiki/index.md`

Notes:

- The canonical data products branch is now materially stronger and more internally connected.
- All three new clips appear to come from Medium edit-style URLs rather than clean public article pages, so provenance remains somewhat weaker than ideal.

## [2026-04-11] ingest | Batch ingest of remaining inbox sources

Ingested the remaining clipped article files from `raw/inbox/`:

- `Designing Enterprise Generative AI Platforms An Architectural Perspective.md`
- `From Pilots to Platform Operationalizing the Eight-Layer AI Architecture.md`
- `Building an Enterprise AI Gateway Control, Routing, and Guardrails.md`
- `Designing AI Systems with Judgment When to Stay Deterministic and When to Go Agentic.md`
- `Editing Canonical AI-Ready Data ProductsPart 1 — What is a Data Product Actually.md`

Created source pages:

- `wiki/sources/2026-02-10-designing-enterprise-generative-ai-platforms.md`
- `wiki/sources/2026-02-16-from-pilots-to-platform.md`
- `wiki/sources/2026-02-25-building-an-enterprise-ai-gateway.md`
- `wiki/sources/2026-02-04-designing-ai-systems-with-judgment.md`
- `wiki/sources/2026-03-02-canonical-ai-ready-data-products-part-1.md`

Created concept and overview pages:

- `wiki/concepts/ai-gateway.md`
- `wiki/concepts/eight-layer-ai-architecture.md`
- `wiki/concepts/deterministic-vs-agentic-systems.md`
- `wiki/concepts/canonical-data-products.md`
- `wiki/overviews/enterprise-ai-platform-architecture.md`

Updated:

- `wiki/concepts/enterprise-ai-platform-maturity.md`
- `wiki/overviews/project-overview.md`
- `wiki/index.md`

Notes:

- The inbox article set has now been fully processed into the wiki.
- One source clip appears to come from a Medium edit URL rather than a clean public article page, so its provenance is weaker and should be refreshed if a cleaner clip is available later.
- The wiki now has a clear center of gravity around enterprise AI platform architecture and operating models.

## [2026-04-11] ingest | Designing the Data Architecture for Agentic AI Systems

Ingested `raw/inbox/Designing the Data Architecture for Agentic AI Systems.md`.

Created:

- `wiki/sources/2026-01-28-designing-the-data-architecture-for-agentic-ai-systems.md`
- `wiki/concepts/data-architecture-for-agentic-ai.md`

Updated:

- `wiki/concepts/canonical-data-products.md`
- `wiki/overviews/enterprise-ai-platform-architecture.md`
- `wiki/index.md`

Notes:

- This source strengthens the data branch of the platform-architecture cluster by separating source-of-truth knowledge, operational context, decision traces, and evaluation concerns.

## [2026-04-11] ingest | AI Orchestration Is a Maturity Decision

Ingested `raw/inbox/AI Orchestration Is a Maturity Decision.md`.

Created:

- `wiki/sources/2026-03-11-ai-orchestration-is-a-maturity-decision.md`
- `wiki/concepts/ai-orchestration.md`
- `wiki/concepts/enterprise-ai-platform-maturity.md`

Updated:

- `wiki/concepts/agent-assisted-software-delivery.md`
- `wiki/index.md`
- `wiki/overviews/project-overview.md`

Notes:

- This source broadened the wiki from delivery workflow arguments into enterprise AI platform architecture.
- The thematic center now appears to be enterprise AI systems design, governance, orchestration, and agent-assisted operating models.

## [2026-04-11] ingest | From Jira to Agents: Rethinking the Operating System of Software Delivery

Ingested the first real clipped article from `raw/inbox/karpathykg/From Jira to Agents Rethinking the Operating System of Software Delivery.md`.

Created:

- `wiki/sources/2026-04-07-from-jira-to-agents.md`
- `wiki/concepts/agent-assisted-software-delivery.md`
- `wiki/concepts/git-centric-delivery.md`
- `wiki/concepts/ticket-centric-coordination.md`

Updated:

- `wiki/index.md`
- `wiki/overviews/project-overview.md`

Notes:

- This source is strongly opinionated and strategic rather than empirical.
- It established the first coherent topic cluster around agent-assisted delivery and Git-centric workflow design.
- The raw clipping destination includes an extra nested `karpathykg/` path and should be cleaned up in Obsidian settings.

## [2026-04-11] bootstrap | Initial scaffold

Created the initial repo structure, added `README.md`, wrote `AGENTS.md`, initialized the wiki, and added starter templates.

Touched pages:

- `README.md`
- `AGENTS.md`
- `wiki/index.md`
- `wiki/log.md`
- `wiki/overviews/project-overview.md`
- `wiki/templates/*`
