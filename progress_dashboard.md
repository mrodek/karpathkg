# Progress Dashboard

## Epics

| Epic | Status | Depends On | Parallel Tracks | Notes |
| --- | --- | --- | --- | --- |
| Wiki MVP scaffold | Completed | None | First source ingest, SDLC setup | Core repo structure and operating docs are in place |
| Phase 0 convention refinement | Completed | Wiki MVP scaffold | First source ingest, git init | Naming, citation, and workflow defaults are now explicit |
| First source ingest workflow | Completed | Phase 0 convention refinement | SDLC templates, git init | First clipped source ingested successfully with source, concept, overview, index, and log updates |
| Initial inbox processing | Completed | First source ingest workflow | Git init, first lint pass | All current inbox article sources have been ingested into the wiki |
| Manuscript expansion | Completed | Initial inbox processing | First lint pass, raw-source reorganization | Broader manuscripts and drafts ingested, with first durable entity pages created |
| First lint pass | Completed | Manuscript expansion | Raw-source reorganization, first analysis page | Structural review completed; main remaining issues are workflow hygiene and synthesis gaps |
| Basic automation scripts | In Progress | First source ingest workflow | Obsidian polish | Added a first helper script for markdown-to-PDF export; index and lint helpers still pending |

## Bugs

| Bug | Status | Notes |
| --- | --- | --- |
| None | N/A | No tracked bugs yet |

## Risks

- The page taxonomy may need adjustment after the first few real ingests.
- The Web Clipper destination is currently adding an extra nested folder structure that could create raw-source sprawl.
- One source page currently has weaker provenance because the clip came from an edit-style URL rather than a clean public article.
- Several newly added sources also use edit-style URLs, so the provenance issue now affects a small cluster rather than a single page.
- The new manuscript sources are broad enough that some chapters may deserve deeper second-pass decomposition later.
- PDF-based sources may require manual visual inspection unless a better local extraction workflow is added.
- Tracker overhead could become too heavy if applied to very small edits; use judgment for tiny changes.
- Search and lint requirements are still based on planning assumptions rather than observed pain points.

## Next Milestones

- create another analysis page for either the finance branch or the framework-selection branch
- decide whether to initialize git for versioned wiki maintenance
- add the first ADR if a structural decision arises during ingestion
