# Test Dashboard

## Coverage Matrix

| Capability | Status | Evidence | Gaps |
| --- | --- | --- | --- |
| Repo scaffold | Verified manually | File structure and starter docs created | No automated checks |
| Phase 0 conventions | Verified manually | `AGENTS.md` and templates updated with naming, citation, and workflow defaults | Needs validation with a real source |
| Ingest workflow | Verified manually | All current inbox article files ingested into source, concept, overview, index, and log pages | Still needs validation on non-article or image-heavy source types |
| Query workflow | Verified manually | First saved analysis page created in `wiki/analyses/` and indexed | Needs repetition across more question types |
| Lint workflow | Verified manually | Structural review recorded in `wiki/log.md` with workflow, provenance, and synthesis findings | No automated lint tooling yet |
| Script automation | Partially verified | Focused pytest coverage for `scripts/md_to_pdf.py` plus manual CLI validation | No broader regression suite for future helper scripts yet |

## Execution Log

| Date | Command or Check | Result | Notes |
| --- | --- | --- | --- |
| 2026-04-17 | `pytest tests/unit/test_md_to_pdf.py -q` | Pass | Verified markdown normalization, PDF byte generation, and file output for the new helper script |
| 2026-04-17 | `python scripts/md_to_pdf.py bny-fde-job-description-draft.md -o raw/assets/bny-fde-job-description-draft.pdf` | Pass | Verified CLI execution and PDF file creation with the new dependency-free exporter |
| 2026-04-12 | Manual PDF-ingest review | Pass | Verified image-based PDF rendering, source-page creation, concept and entity updates, and move of processed PDF from `raw/inbox/` to `raw/sources/` |
| 2026-04-12 | Manual inbox-cleanup and analysis review | Pass | Verified processed-source move to `raw/sources/`, root `.obsidian` relocation, source-path updates, and creation of the first saved analysis page |
| 2026-04-12 | Manual first-lint review | Pass | Reviewed wiki structure, provenance patterns, raw-source workflow, and entity or concept balance; findings recorded in `wiki/log.md` |
| 2026-04-12 | Manual manuscript-ingest review | Pass | Verified three new source pages, new concepts, first entity pages, and index plus overview updates for the manuscript and framework-comparison batch |
| 2026-04-12 | Manual new-source ingest review | Pass | Verified three new source pages, three new concept pages, and strengthening updates to the canonical data products and platform overview branches |
| 2026-04-11 | Manual final-inbox review | Pass | Re-scanned `raw/inbox`, found one remaining source, ingested it, and updated the platform-architecture branch accordingly |
| 2026-04-11 | Manual batch-ingest review | Pass | Verified five additional source pages, new shared concepts, overview creation, and index updates across the populated inbox corpus |
| 2026-04-11 | Manual second-ingest review | Pass | Verified source page creation, cross-linking into existing concepts, and index plus overview updates for `AI Orchestration Is a Maturity Decision` |
| 2026-04-11 | Manual first-ingest review | Pass | Verified source page creation, concept updates, overview update, index update, and log entry for `From Jira to Agents` |
| 2026-04-11 | Manual Phase 0 convention review | Pass | Verified clipping destination, raw-source handling, citation style, and workflow checklists in repo docs |
| 2026-04-11 | Manual scaffold review | Pass | Verified repo structure, starter pages, and `AGENTS.md` content |

## High-Risk Gaps

- The PDF export is intentionally text-first and does not attempt full-fidelity markdown layout, tables, or embedded image rendering.
- No broader regression workflow exists yet for future automation scripts beyond focused helper-script tests.
