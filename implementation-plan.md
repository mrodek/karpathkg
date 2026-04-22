# Implementation Plan for LLM Wiki

## Goal
Build a local, markdown-first knowledge system where:

- `raw/` stores immutable source material.
- `wiki/` stores LLM-maintained synthesized knowledge.
- `AGENTS.md` defines the maintenance rules and operating workflows.
- lightweight tooling helps ingest, query, and lint the wiki as it grows.

This plan assumes a local git repo and an LLM agent that can read files, edit markdown, and run shell commands.

## Success criteria

By the end of the first usable version, we should be able to:

1. add a new source file to `raw/`
2. ask the agent to ingest it
3. have the agent create or update multiple wiki pages consistently
4. keep an up-to-date `wiki/index.md` and `wiki/log.md`
5. answer questions from the wiki with page-level citations
6. run a repeatable wiki health-check workflow

## Guiding decisions

- Start with plain markdown and directory conventions before building custom tooling.
- Keep raw sources immutable and treat the wiki as a compiled artifact.
- Prefer deterministic workflows documented in `AGENTS.md` over hidden prompt behavior.
- Delay embeddings, vector search, and databases until markdown + index search becomes insufficient.
- Optimize for human inspectability in Obsidian from day one.

## Proposed repository structure

```text
.
├─ AGENTS.md
├─ README.md
├─ raw/
│  ├─ inbox/
│  ├─ sources/
│  └─ assets/
├─ wiki/
│  ├─ index.md
│  ├─ log.md
│  ├─ overviews/
│  ├─ entities/
│  ├─ concepts/
│  ├─ sources/
│  ├─ analyses/
│  └─ templates/
├─ scripts/
│  ├─ ingest.py
│  ├─ lint_wiki.py
│  ├─ rebuild_index.py
│  └─ search_wiki.py
└─ tests/
```

## Delivery phases

## Phase 0: Define the operating model

Objective: lock down conventions before generating content.

Work:

- write `README.md` explaining the system and intended workflow
- write `AGENTS.md` with clear rules for ingest, query, and lint operations
- define page types:
  - source summary pages
  - entity pages
  - concept pages
  - analysis pages
  - overview pages
- define metadata conventions in YAML frontmatter
- define linking rules, citation style, filename rules, and log entry format
- define when the agent should create a new page vs update an existing one

Deliverables:

- `README.md`
- `AGENTS.md`
- page templates in `wiki/templates/`

Exit criteria:

- a fresh session of the agent can follow the repo rules without extra chat context

## Phase 1: Create the wiki skeleton

Objective: create the initial markdown structure the agent will maintain.

Work:

- create `raw/` and `wiki/` directories
- add starter `wiki/index.md`
- add starter `wiki/log.md`
- add at least one top-level overview page describing the current knowledge domain
- add template examples for each page type

Deliverables:

- directory scaffolding
- initialized wiki files

Exit criteria:

- the repo can be opened in Obsidian and browsed meaningfully even before ingestion

## Phase 2: Manual-first ingest MVP

Objective: make ingestion work end-to-end without requiring sophisticated tooling.

Workflow:

1. user places one markdown or text source into `raw/inbox/`
2. agent reads the source
3. agent writes a source summary page under `wiki/sources/`
4. agent updates relevant entity and concept pages
5. agent updates `wiki/index.md`
6. agent appends a structured entry to `wiki/log.md`
7. agent moves or renames the source into `raw/sources/` if the workflow should mark it as processed

Work:

- define source-page template with fields like:
  - title
  - source type
  - ingest date
  - status
  - related pages
  - confidence / open questions
- define expected outputs of a single ingest
- define maximum and minimum number of wiki pages touched during ingest
- document a review checklist for the human after each ingest

Deliverables:

- a documented ingest checklist in `AGENTS.md`
- at least 3 manually ingested sources to test the pattern

Exit criteria:

- one source can reliably produce a coherent summary and wiki updates in a single session

## Phase 3: Query workflow

Objective: make the wiki useful for answering questions and preserving the best answers.

Work:

- define a standard query procedure:
  - read `wiki/index.md`
  - identify candidate pages
  - read those pages
  - answer with citations to wiki pages
  - optionally save the result as a new analysis page
- define output formats:
  - concise answer
  - comparison page
  - timeline
  - briefing memo
  - slide deck stub
- define criteria for when a query answer should be promoted into `wiki/analyses/`

Deliverables:

- query instructions in `AGENTS.md`
- at least 5 example saved analyses

Exit criteria:

- repeated questions produce faster, more cumulative answers because the wiki is already synthesized

## Phase 4: Lint and maintenance workflow

Objective: keep the wiki coherent as it grows.

Checks:

- orphan pages
- missing backlinks
- duplicated concepts
- stale claims superseded by newer sources
- contradictions across pages
- pages with missing citations
- empty or weak summaries
- entities mentioned repeatedly but missing dedicated pages

Work:

- document lint prompts and a repeatable lint procedure
- create a structured maintenance report format
- define severity levels:
  - critical contradiction
  - likely duplication
  - missing structure
  - suggestion

Deliverables:

- lint section in `AGENTS.md`
- `scripts/lint_wiki.py` for basic structural checks
- a maintenance report template

Exit criteria:

- the agent can perform a health check and produce actionable fixes, not just observations

## Phase 5: Lightweight automation

Objective: reduce repetitive work while staying markdown-native.

Initial tools:

- `scripts/rebuild_index.py`
  - scans wiki pages and regenerates `wiki/index.md`
- `scripts/search_wiki.py`
  - simple full-text or BM25-style search over markdown files
- `scripts/lint_wiki.py`
  - validates frontmatter, broken links, missing required sections, and orphan pages
- `scripts/ingest.py`
  - optionally scaffolds a source summary page and log entry for the agent to complete

Recommended implementation choices:

- Python for scripts
- markdown files remain the source of truth
- keep outputs deterministic where possible
- avoid writing a complex service too early

Exit criteria:

- routine maintenance no longer depends on manually editing index and log files

## Phase 6: Search upgrade

Objective: improve retrieval when the wiki and source collection outgrow simple index navigation.

Options:

- start with local file search using ripgrep or a simple Python search tool
- add BM25 ranking over markdown content
- later evaluate `qmd` or a similar local search tool
- only introduce vector search if query quality demonstrably needs it

Decision gate:

- do not implement this phase until the repo has enough pages that `index.md` is becoming a bottleneck

## Phase 7: Rich source handling

Objective: support more than plain text sources.

Possible extensions:

- images stored in `raw/assets/`
- PDF extraction pipeline
- article clipping workflow from Obsidian Web Clipper
- attachment download conventions
- per-source manifests describing related assets

Guardrail:

- keep the first version text-first unless image-heavy domains are central to the use case

## Phase 8: Obsidian polish

Objective: make the wiki pleasant to inspect and navigate.

Work:

- standardize backlinks and page naming for graph readability
- add Dataview-friendly frontmatter
- design dashboard pages for recent ingests, open questions, and key entities
- optionally add templates for briefings and presentations

Exit criteria:

- a human can explore the wiki visually without needing the agent for every interaction

## Suggested page conventions

## `wiki/index.md`

Should include:

- sections by page type
- one-line summary for each page
- optionally last updated date
- optionally source count / evidence count

## `wiki/log.md`

Use a parseable heading style such as:

```md
## [2026-04-11] ingest | Source Title
## [2026-04-11] query | Question Topic
## [2026-04-11] lint | Weekly Health Check
```

Each entry should note:

- what changed
- which pages were touched
- unresolved questions

## Wiki page frontmatter

Baseline fields:

```yaml
---
title:
type:
status:
created:
updated:
source_count:
source_files: []
related_pages: []
tags: []
---
```

## AGENTS.md responsibilities

`AGENTS.md` should teach the agent to:

- treat `raw/` as read-only
- prefer updating existing pages over creating duplicates
- preserve citations and note uncertainty clearly
- update `index.md` and `log.md` on every meaningful operation
- save valuable query outputs back into the wiki
- perform periodic maintenance, not just reactive edits

## Risks and mitigations

## Risk: wiki sprawl

Mitigation:

- define page creation thresholds
- prefer sections on existing pages before creating shallow new pages

## Risk: contradictory summaries

Mitigation:

- require pages to record contested claims explicitly
- track superseded claims during lint passes

## Risk: agent inconsistency across sessions

Mitigation:

- encode the workflow in `AGENTS.md`
- use templates and deterministic file naming

## Risk: overengineering too early

Mitigation:

- prove value with 3 to 10 sources before investing in search infrastructure

## Risk: weak provenance

Mitigation:

- require every synthesis page to link back to source summary pages
- make unsupported claims easy to detect during lint

## Recommended MVP scope

For the first milestone, build only this:

- repo scaffolding
- `README.md`
- `AGENTS.md`
- wiki templates
- `wiki/index.md`
- `wiki/log.md`
- manual ingest workflow
- manual query workflow
- basic lint checklist

Do not build yet:

- vector search
- database storage
- background daemons
- automatic bulk ingestion
- heavy UI beyond Obsidian

## Concrete first 2 weeks

## Week 1

- create repo structure
- draft `AGENTS.md`
- draft templates
- initialize wiki files
- ingest 3 representative sources by hand
- refine conventions based on what breaks

## Week 2

- add `rebuild_index.py`
- add `lint_wiki.py`
- save 3 to 5 query outputs as analysis pages
- evaluate whether the page taxonomy is working
- adjust frontmatter and logging based on real usage

## Definition of done for v1

Version 1 is done when:

- a new source can be added and processed in one session
- the wiki gains cumulative structure instead of isolated summaries
- questions can be answered from the wiki with citations
- maintenance can be run systematically
- the system still feels simple enough to inspect entirely through markdown files

## Immediate next actions

1. rename `kartpathygist.md` if needed for consistency
2. create the repo scaffold
3. write `AGENTS.md`
4. add starter templates and index/log files
5. test the workflow with 3 real sources before building any extra tooling
