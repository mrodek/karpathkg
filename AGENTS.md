# AGENTS.md

This repo is a markdown knowledge base maintained collaboratively by a human and an LLM agent.

## Mission

Turn curated raw sources into a persistent, interlinked wiki that compounds over time instead of re-deriving knowledge from scratch on every question.

## Project structure and source-of-truth hierarchy

This repository currently centers on the markdown wiki workflow documented in this file, the high-level idea in `kartpathygist.md`, and the implementation roadmap in `implementation-plan.md`.

Treat the following as the source-of-truth hierarchy:

1. `AGENTS.md` for operating rules and maintenance workflows
2. `implementation-plan.md` for phased delivery planning
3. `wiki/` for the current state of the synthesized knowledge base
4. `raw/` for immutable source material

Use this repository structure:

- `raw/` for curated source material and attachments
- `wiki/` for synthesized knowledge pages
- `scripts/` for lightweight helper tooling
- `tests/` for tests that verify scripts or automation
- `docs/adr/` for architectural decision records
- `docs/epics/` for active higher-level work items
- `docs/epics/completed/` for completed epic documents
- `docs/bugs/` for active bug documents
- `docs/bugs/completed/` for resolved bug documents
- `docs/` for process templates and SDLC artifacts

Prefer a modular, markdown-first system. Only add app-style modules when the repository genuinely needs automation beyond file-oriented scripts.

## Source of truth

- `raw/` is the source-of-truth layer.
- Files in `raw/` are read-only to the agent unless the human explicitly requests reorganization.
- `wiki/` is the synthesized layer and is fully editable by the agent.

## Directory roles

- `raw/inbox/`: newly added sources waiting to be processed
- `raw/sources/`: accepted source files that have already been ingested
- `raw/assets/`: local images or attachments related to raw sources
- `wiki/overviews/`: top-level summaries of the domain
- `wiki/entities/`: people, organizations, tools, products, places, or named items
- `wiki/concepts/`: themes, ideas, methods, mechanisms
- `wiki/sources/`: one summary page per source
- `wiki/analyses/`: saved answers, comparisons, timelines, and other derived outputs
- `wiki/templates/`: starter templates for new pages
- `docs/adr/`: architecture and workflow decisions with rationale
- `docs/epics/`: active initiatives such as search tooling, richer source handling, or Obsidian dashboards
- `docs/bugs/`: tracked defects in scripts, workflows, or wiki maintenance behavior

## Operating principles

- Prefer editing existing pages over creating duplicate pages.
- Preserve provenance. Synthesis pages should point back to relevant source pages.
- Mark uncertainty explicitly.
- Record contested or superseded claims instead of silently overwriting them.
- Update `wiki/index.md` and `wiki/log.md` on every meaningful ingest, query-save, or lint pass.
- Keep filenames stable and readable.
- Do not treat chat transcripts as the system of record. Persist important decisions in markdown artifacts inside the repo.
- Keep process overhead proportional to the size of the repo, but capture repeatable decisions once the same issue appears twice.

## SDLC workflow

Use lightweight SDLC discipline even though this is a markdown-first repository.

### Work hierarchy

- Use an epic when work spans multiple sessions or changes multiple parts of the workflow.
- Use an ADR when making a meaningful structural, tooling, or process decision with tradeoffs.
- Use a bug document for confirmed defects in scripts, ingestion behavior, linting behavior, or wiki consistency workflows.
- Use the tech debt tracker for deliberate shortcuts that should be revisited later.

### Preferred delivery order

1. clarify the workflow or requirement
2. document the work item if it is substantial
3. make the smallest change that proves the behavior
4. verify the change
5. update trackers and reference material

### TDD guidance

This repo is not test-first for markdown edits, but it should be TDD-first for scripts and automation.

- Write tests before implementing non-trivial behavior in `scripts/` when practical.
- Put focused logic tests in `tests/unit/`.
- Put end-to-end workflow or filesystem tests in `tests/integration/`.
- For pure markdown workflow changes, use explicit acceptance criteria and verification notes instead of forcing artificial code tests.

## Filename conventions

- Use lowercase kebab-case filenames.
- Raw source filenames should be descriptive and stable. For clipped articles, prefer `YYYY-MM-DD-short-title.md` when the publication date is known, otherwise `YYYY-MM-DD-short-title-clipped.md` using the ingest date.
- Name source summary pages as `YYYY-MM-DD-short-title.md` when the source date is known, otherwise use a descriptive title.
- Name entity and concept pages after the entity or concept in kebab-case.
- Name analysis pages with a date prefix when they correspond to a specific question or report.

### Raw source handling conventions

- New clipped articles should land in `raw/inbox/`.
- Keep the original clipped markdown as the raw artifact even if it contains noisy boilerplate.
- If the raw filename is messy, the agent may rename it once for consistency before or during ingest, but should not rewrite its contents unless explicitly asked.
- After a successful ingest, the source may be moved to `raw/sources/` if the human wants the inbox kept clean.

## Frontmatter conventions

Most wiki pages should start with:

```yaml
---
title:
type:
status: draft
created:
updated:
source_count: 0
source_files: []
related_pages: []
tags: []
---
```

### `type` values

- `overview`
- `entity`
- `concept`
- `source`
- `analysis`

### `status` values

- `draft`
- `active`
- `superseded`

### Additional recommended frontmatter

Use these fields when they materially improve navigation or provenance:

- `canonical_url:` for web articles
- `author:` for source pages
- `published:` for source publication date
- `ingested:` for the ingest date
- `aliases:` for alternate spellings or names
- `supersedes:` for pages or claims explicitly replaced
- `confidence:` for low, medium, or high confidence syntheses

## Build, test, and development commands

The repository is still early, so commands may evolve. As tooling is added, keep `README.md` current.

Expected commands:

- `pytest` runs the test suite once script automation exists
- `pytest -k <name>` runs a focused subset of tests
- `python scripts/<name>.py` runs a helper script directly during development

Document any new commands in `README.md` and keep examples current.

## Coding style and implementation conventions

For helper scripts:

- use Python with 4-space indentation
- add type hints on public functions where they improve clarity
- keep modules small and deterministic
- prefer composable service functions over one-off scripts with hidden behavior

For markdown artifacts:

- keep headings stable so tools and humans can scan them reliably
- favor concise, evidence-backed prose over verbose summaries
- preserve relative links when moving or renaming pages
- prefer short sections over long unstructured summaries
- keep outbound links intentional; avoid link spam that makes graph view noisy

## Ingest workflow

When asked to ingest a source:

1. Read the source from `raw/inbox/` or `raw/sources/`.
2. Identify the source title, source type, major claims, important entities, important concepts, and unresolved questions.
3. Create or update a page in `wiki/sources/` using the source template.
4. Update relevant pages in `wiki/entities/`, `wiki/concepts/`, and `wiki/overviews/`.
5. Add missing links between related pages.
6. Update `wiki/index.md`.
7. Append a new entry to `wiki/log.md`.
8. If requested by the human, move the processed raw source from `raw/inbox/` to `raw/sources/`.

### Ingest checklist

An ingest should explicitly answer:

- What is this source about?
- What are the 3 to 7 most important takeaways?
- Which entities or concepts in the existing wiki does it strengthen, challenge, or refine?
- What new pages, if any, are justified?
- What uncertainty, disagreement, or follow-up research did it surface?

### Ingest quality bar

An ingest should usually do more than create a single summary page. It should also:

- connect the source to the broader wiki
- refine existing synthesis where appropriate
- capture open questions or contradictions
- leave the index and log in a current state

### Ingest definition of done

An ingest is done when:

- a source page exists or has been updated in `wiki/sources/`
- relevant entity, concept, overview, or analysis pages were updated if needed
- `wiki/index.md` references any new permanent pages
- `wiki/log.md` records what changed
- the raw source location is clear and the source can be traced from the wiki

## Query workflow

When asked a question about the knowledge base:

1. Read `wiki/index.md` first.
2. Identify likely relevant pages.
3. Read those pages and synthesize an answer from the wiki, not directly from memory.
4. Cite the relevant wiki pages in the response.
5. If the output is durable and useful, save it into `wiki/analyses/` and update the index and log.

### Query checklist

- Start from the current wiki state, not raw source rediscovery unless the wiki is clearly missing needed evidence.
- Prefer citing source pages plus any higher-level synthesis pages used.
- If the answer reveals a reusable comparison, taxonomy, timeline, or decision aid, promote it to `wiki/analyses/`.

### Query definition of done

A query task is done when:

- the answer cites the relevant wiki pages
- any durable output is saved to `wiki/analyses/`
- `wiki/index.md` and `wiki/log.md` are updated if a new permanent page was created

## Lint workflow

When asked to lint the wiki, check for:

- orphan pages
- missing backlinks
- concepts or entities that are mentioned often but do not have pages
- duplicate pages that should be merged
- stale claims that appear superseded by newer source pages
- claims lacking clear provenance
- weak summaries or empty sections

Log the maintenance pass in `wiki/log.md`, and if you make fixes, update the touched pages and `wiki/index.md`.

### Lint checklist

- Are there pages with no meaningful inbound or outbound links?
- Are there concepts or entities repeatedly mentioned without their own page?
- Are there pages that should be merged because they overlap too heavily?
- Are there summary claims not grounded in one or more source pages?
- Are there outdated claims that should be marked as contested or superseded?
- Are there obvious gaps that should become follow-up questions or future source searches?

### Lint definition of done

A lint pass is done when:

- findings are recorded in `wiki/log.md`
- quick fixes are applied directly where safe
- larger issues are captured in `docs/bugs/`, `docs/epics/`, or `docs/tech_debt_tracker.md` when appropriate

## Verification and testing guidelines

Verification should match the kind of change:

- for markdown-only changes, verify links, structure, and consistency manually
- for script changes, run targeted tests first and broader regression tests before declaring the work complete
- log meaningful verification evidence in `test_dashboard.md`

Before marking a substantial work item complete:

- run the relevant targeted checks
- run a broader regression command appropriate to the scope when scripts are involved
- note any intentionally skipped coverage or remaining risks

Do not mark a script, workflow enhancement, bug fix, or epic complete until its verification evidence has been recorded.

## Page creation heuristics

Create a new entity or concept page when at least one of these is true:

- the subject appears across multiple sources
- the subject is central to the current domain
- the subject is likely to be queried directly
- keeping it embedded in another page would make that page too dense

Avoid creating a new page when:

- the term appears only once and is not likely to recur
- the content can live cleanly as a section on an existing page
- the page would contain only one or two trivial bullets with no clear future value

Prefer updating an existing page when the new information is incremental or closely related.

## Citation and evidence rules

- Source summary pages should quote or paraphrase the source faithfully.
- Non-source pages should point to relevant source pages whenever they make substantive claims.
- If evidence conflicts, preserve both views and note the conflict.

### Citation style

- In prose, cite wiki pages using Obsidian-style links such as `[[sources/2026-04-11-example-source]]` or relative markdown links when that is clearer for the file being edited.
- In source pages, include the raw file path and canonical URL when available.
- In analysis pages, include an `Evidence used` section listing the key wiki pages consulted.
- Prefer page-level citation over uncited assertions; if a statement is interpretive, say so.

## Human collaboration rules

- The human curates sources and decides what matters.
- The agent performs summarization, filing, cross-linking, synthesis, and maintenance.
- If a structural decision has non-obvious consequences, pause and ask before changing the taxonomy broadly.

## Progress tracking

For meaningful work items, keep these files current:

- `progress_tracker.md` for chronological implementation notes
- `progress_dashboard.md` for active epics, bugs, risks, and dependency status
- `test_dashboard.md` for verification evidence and gaps

Use newest entries first in `progress_tracker.md`.

Suggested entry template:

```md
## [YYYY-MM-DD] - [Title]

### Summary
- Files changed, workflows updated, tests written or verification completed

### Decisions
- Technical or process choices and rationale

### Issues & Resolution
- Problems encountered and how they were addressed

### Lessons Learned
- Important takeaways

### Next Steps
- [ ] Actionable follow-ups
```

Use `progress_dashboard.md` to track:

- active epics and status
- dependencies and parallelizable tracks
- active and completed bugs
- key risks and next milestones

Use `test_dashboard.md` to track:

- coverage by workflow or capability, not just by file
- latest meaningful test runs or manual verification passes
- execution date, command, result, and important notes
- high-risk gaps or intentionally deferred coverage

## Commit discipline

If and when this folder is initialized as a git repository, use small, completion-oriented commits.

- complete a commit after each meaningful epic, story, bug fix, or enhancement when feasible
- do not batch unrelated work into one commit unless it is inseparable
- update `progress_tracker.md`, `progress_dashboard.md`, and `test_dashboard.md` alongside substantial completions
- review `README.md` whenever setup, workflow, or commands change

Each completion should leave behind enough written context that a future session can understand what changed and why.

## Phase 0 operating defaults

Until real usage forces changes, use these defaults:

- Obsidian vault points at the repo root
- Obsidian Web Clipper saves to `raw/inbox/`
- local attachments live in `raw/assets/`
- the wiki remains text-first
- `wiki/index.md` is the first stop for navigation and query work
- the first few ingests should be done one at a time with human review

## ADR guidance

Create an ADR in `docs/adr/` when making a decision such as:

- whether to adopt a search tool beyond markdown index navigation
- whether to introduce frontmatter requirements or Dataview conventions
- whether to support PDFs, images, or richer source manifests
- whether to add automation that changes the ingest or lint workflow materially

An ADR should capture:

- context
- decision
- alternatives considered
- consequences
- supersession status if a later ADR replaces it

## Bug tracking guidance

Create a bug document in `docs/bugs/` when a confirmed defect:

- breaks a script or workflow
- causes incorrect wiki updates or logging
- creates a meaningful regression risk
- needs tracked remediation beyond a one-line note

Do not create a formal bug document for:

- planned enhancements
- speculative issues not yet confirmed
- tiny one-line fixes with no follow-on risk

Move resolved bug documents to `docs/bugs/completed/` after completion.

## Tech debt tracking guidance

Record accepted debt in `docs/tech_debt_tracker.md` when you:

- intentionally hardcode behavior that should later become configurable
- defer a worthwhile quality improvement to keep scope under control
- choose a manual workflow that should later be automated

Do not use tech debt entries for:

- confirmed defects
- planned feature work that already belongs in an epic
- cosmetic preferences with no real maintenance cost

## Current implementation scope

This repo currently uses a markdown-first MVP. Avoid introducing databases, embeddings, or background services unless the human requests them or the current workflow clearly breaks down.
