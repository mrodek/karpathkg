# Progress Tracker

Use this file for chronological implementation notes with newest entries first.

## [2026-04-17] - Markdown to PDF helper script

### Summary
- Added `scripts/md_to_pdf.py` to convert markdown files into simple text-first PDFs without external dependencies
- Added focused tests for markdown normalization and PDF output generation
- Updated repo documentation so the new helper command is discoverable

### Decisions
- Kept the converter dependency-free so it works in the repo's lightweight local workflow without requiring a separate PDF toolchain
- Chose a text-first PDF rendering approach rather than full markdown styling because the immediate need is simple export, not pixel-perfect publishing

### Issues & Resolution
- Python's standard library does not include a high-level PDF authoring tool
- Resolved by writing a minimal PDF generator that emits paginated text content directly

### Lessons Learned
- A lightweight export utility fits the repo well when it stays deterministic and easy to run from the terminal
- Focused tests are enough here because the script has a narrow surface area and no external service dependencies

### Next Steps
- [ ] Decide later whether richer markdown styling or image handling is worth adding
- [ ] Consider whether a batch-conversion mode would be useful once the workflow repeats

## [2026-04-12] - Ingest of BNY FDE role description PDF

### Summary
- Ingested the new `BNY FDE Role Description.pdf` source
- Created a new source page and updated the BNY, forward-deployed engineering, and BNY overview pages
- Moved the processed PDF from `raw/inbox/` to `raw/sources/`

### Decisions
- Treated the PDF as a concrete operational source that validates the forward-deployed engineering branch rather than as a separate isolated branch
- Kept the ingest at source-plus-concept-update level because the existing concept structure already fit the material well

### Issues & Resolution
- The PDF appeared to be image-based, so normal text extraction returned empty results
- Resolved by rendering the PDF to page images and reading them directly before writing the source page

### Lessons Learned
- PDFs can add especially valuable evidence when they show operating-model intent in a more concrete form than blog posts
- The inbox workflow is now behaving as intended: ingest, then move to `raw/sources/`

### Next Steps
- [ ] Create another analysis page, likely either finance-specific or FDE-specific
- [ ] Consider whether `ArchiMate` or similar recurring standards now deserve entity pages
- [ ] Keep an eye on whether more PDF-based ingest support should be automated later

## [2026-04-12] - Inbox cleanup and first analysis page

### Summary
- Moved processed raw source files from `raw/inbox/` to `raw/sources/`
- Moved the misplaced `.obsidian/` folder from `raw/inbox/` to the repo root
- Updated source-page raw file references to match the new location
- Created the first saved analysis page in `wiki/analyses/`

### Decisions
- Preserved `raw/inbox/README.md` as the only inbox resident so the folder again clearly means "new, unprocessed sources"
- Chose a cross-source operating-model synthesis for the first analysis page because it connects the strongest branches already present in the wiki

### Issues & Resolution
- Cleaning the inbox revealed stale raw-file references inside multiple source pages
- Resolved by updating both frontmatter `source_files` and human-readable `Raw file` metadata entries

### Lessons Learned
- The wiki is now much easier to operate because inbox state and processed-source state are no longer conflated
- Analysis pages are the next major value multiplier because they turn the concept graph into durable judgments

### Next Steps
- [ ] Create additional analysis pages for the finance branch and the framework-selection branch
- [ ] Decide whether to decompose the broad manuscripts further
- [ ] Consider automating source moves and path updates later

## [2026-04-12] - First lint pass

### Summary
- Ran the first structural wiki health check
- Recorded findings in `wiki/log.md`
- Applied a small metadata fix to keep the log frontmatter current

### Decisions
- Kept the entity layer intentionally sparse because the current corpus still organizes more naturally around concepts than named entities
- Deferred larger cleanup actions such as moving processed raw files out of `raw/inbox/` until after confirming the current ingest batch is stable

### Issues & Resolution
- `raw/inbox/` currently mixes new and already-processed sources, which weakens inbox semantics
- Several source pages still have weaker provenance because the clips were captured from edit-style URLs

### Lessons Learned
- The wiki is structurally coherent enough to navigate, but the next quality gains will come from workflow cleanup and synthesis pages rather than from more scaffolding

### Next Steps
- [ ] Move processed raw files from `raw/inbox/` to `raw/sources/`
- [ ] Remove or relocate `raw/inbox/.obsidian/`
- [ ] Create the first saved analysis page
- [ ] Decide whether to decompose the manuscripts further

## [2026-04-12] - Ingest of new manuscripts and first real entity pages

### Summary
- Ingested three new inbox files: a BNY manuscript, a forward-deployed enterprise AI manuscript, and an agent framework comparison draft
- Added three source pages, four concept pages, one new overview, and the first two entity pages
- Updated the project overview, index, log, and relevant existing concepts

### Decisions
- Treated the manuscripts as top-down source documents rather than trying to atomize every chapter immediately
- Created `BNY` and `MCP` as the first entity pages because these new sources finally justified durable named-entity coverage
- Added `repo-centered-orchestration` as a distinct concept because the new operating-model material made it stronger than a sub-note on git-centric delivery alone

### Issues & Resolution
- The manuscripts are much broader than the clipped articles, so the ingest is intentionally structure-led and not fully chapter-exhaustive
- Preserved that limitation in the source pages rather than pretending a deeper read had already happened

### Lessons Learned
- The repo now has enough breadth that entity pages can be justified selectively
- The knowledge base is branching into enterprise AI operating models, platform architecture, and finance-specific AI infrastructure

### Next Steps
- [ ] Run the first lint pass now that concepts, entities, and overviews are all populated
- [ ] Decide whether to split more manuscript chapters into standalone concept pages
- [ ] Move processed raw files out of `raw/inbox/` once the current ingest batch is stable

## [2026-04-12] - New source ingest for ontology, projections, and human oversight

### Summary
- Ingested three newly added source articles from `raw/inbox/`
- Added three source pages and three concept pages
- Strengthened the canonical data products branch and updated the enterprise platform overview and index

### Decisions
- Treated the new canonical data products articles as extensions of the existing data branch rather than separate isolated notes
- Added dedicated concepts for ontology and projection layers because the new sources made those distinctions durable
- Modeled the human-in-the-loop piece as a governance concept rather than creating entity pages from its named standards references

### Issues & Resolution
- The new clips again appear to use Medium edit-style URLs instead of clean public URLs
- Preserved them as provisional sources and recorded the provenance limitation in the pages and log

### Lessons Learned
- The wiki is now gaining depth within branches, not just breadth across topics
- The data-products cluster is becoming one of the strongest organized areas in the vault

### Next Steps
- [ ] Decide whether to create entity pages for recurring standards, tools, or authors once they are central enough
- [ ] Run the first lint pass over the larger concept graph
- [ ] Create the first analysis page from a synthesis question across the platform and data branches

## [2026-04-11] - Final inbox catch-up ingest

### Summary
- Processed the last uningested article in `raw/inbox/`
- Added a source page and a new concept for agentic AI data architecture
- Updated the platform architecture overview, index, and canonical data products concept

### Decisions
- Treated this source as part of the platform-architecture cluster rather than starting a separate branch
- Connected it directly to canonical data products because both focus on the data layer as a source of system stability

### Issues & Resolution
- The extra file only surfaced during the final inbox re-scan
- Resolved by adding one more ingest pass instead of assuming the earlier batch was complete

### Lessons Learned
- Re-scanning the inbox after batch work is worth doing because clipping sessions can change quickly
- The platform-architecture branch now has enough depth to support synthesis questions

### Next Steps
- [ ] Run the first lint pass
- [ ] Create the first saved analysis page
- [ ] Decide whether to move processed source files from `raw/inbox/` to `raw/sources/`

## [2026-04-11] - Batch ingest of all remaining inbox articles

### Summary
- Processed all remaining article files in `raw/inbox/`
- Added five new source pages, four new concept pages, and one new overview page
- Updated the index, overview, and maturity concept to reflect the now-coherent architecture branch

### Decisions
- Batched the remaining ingests because the sources strongly overlap and benefit from shared concepts
- Introduced an `Enterprise AI Platform Architecture` overview page because the current corpus now supports a stable thematic branch
- Treated the data products clip as provisional because its source URL appears to be an edit view rather than a clean public article

### Issues & Resolution
- The inbox contains non-source files such as `README.md` and `.obsidian/`; these were ignored during ingest
- One clip has weaker provenance due to the edit-style URL and was marked accordingly in the source page

### Lessons Learned
- The wiki is now transitioning from setup mode into actual knowledge-base mode
- Shared concepts are emerging quickly enough that overview pages are already valuable

### Next Steps
- [ ] Decide whether to clean non-source artifacts out of `raw/inbox/`
- [ ] Run the first lint pass now that the wiki has meaningful structure
- [ ] Save the first analysis page by asking a comparative or synthesis question across the new sources

## [2026-04-11] - Second source ingest and thematic expansion

### Summary
- Ingested `AI Orchestration Is a Maturity Decision`
- Added source and concept pages for orchestration and enterprise AI platform maturity
- Updated the overview, index, and an existing concept page to reflect the broader architecture theme

### Decisions
- Chose the orchestration article next because it deepens the current topic cluster instead of creating a disconnected branch
- Preserved the wiki's early center of gravity around enterprise AI delivery and platform design

### Issues & Resolution
- Obsidian now places article files directly in `raw/inbox/`, which is correct
- A `.obsidian/` folder exists inside `raw/inbox/`, which is likely accidental configuration spillover rather than source material

### Lessons Learned
- The wiki is already starting to behave as intended: new sources are enriching prior concepts rather than only creating isolated summaries
- Topic clustering will likely matter more than source chronology as the wiki grows

### Next Steps
- [ ] Clean up the accidental `.obsidian/` folder inside `raw/inbox/`
- [ ] Ingest either the AI gateway or deterministic-vs-agentic article next
- [ ] Consider adding an overview page for enterprise AI platform architecture if the pattern continues

## [2026-04-11] - First real source ingest

### Summary
- Ingested the first clipped article from `raw/inbox/`
- Created one source page and three concept pages
- Updated the wiki overview, index, and log

### Decisions
- Chose `From Jira to Agents` as the first ingest because it was the cleanest clipped article and aligned with the repo's emerging workflow theme
- Kept the raw file in place for now rather than moving it out of the inbox before validating the clipping setup

### Issues & Resolution
- The Web Clipper destination currently creates an extra nested `raw/inbox/karpathykg/` path and one malformed nested path
- Captured the issue in the log and left raw content untouched so provenance is preserved

### Lessons Learned
- The workflow is viable end-to-end with the current conventions
- The next meaningful refinement should probably focus on clipping destination hygiene and possibly raw filename normalization

### Next Steps
- [ ] Fix the Obsidian Web Clipper destination pattern
- [ ] Ingest a second source to test whether the page taxonomy still feels right
- [ ] Decide whether to create an ADR for Git-centric vs ticket-centric workflow framing

## [2026-04-11] - Phase 0 convention refinement

### Summary
- Tightened `AGENTS.md` with explicit Phase 0 defaults, citation style, raw source handling, and definition-of-done checklists
- Expanded source and analysis templates to capture provenance and confidence more clearly

### Decisions
- Standardized clipped sources to `raw/inbox/`
- Chose page-level wiki citations as the default working citation style
- Made ingest, query, and lint completion criteria explicit before the first real source ingest

### Issues & Resolution
- The initial scaffold was usable but still too ambiguous for consistent first-run ingest behavior
- Resolved by encoding concrete conventions directly in repo instructions and templates

### Lessons Learned
- This project benefits from more operational specificity than a normal notes vault because consistency is part of the product

### Next Steps
- [ ] Ingest the first real clipped article
- [ ] See which conventions feel awkward in real use
- [ ] Create the first ADR if a structural convention needs a durable decision

## [2026-04-11] - Initial wiki scaffold

### Summary
- Created the markdown-first repository scaffold
- Added `README.md`, `AGENTS.md`, wiki starter pages, and templates
- Added the initial implementation plan

### Decisions
- Chose a markdown-first MVP before adding search or automation
- Kept raw sources separate from the synthesized wiki layer

### Issues & Resolution
- No git repository was initialized yet, so commit-related workflow remains preparatory

### Lessons Learned
- The repo benefits from explicit operating rules early because future wiki maintenance is highly process-dependent

### Next Steps
- [ ] Ingest the first real source
- [ ] Decide whether to initialize git
- [ ] Add the first epic or ADR when a non-trivial workflow decision arises
