# KarpathyKG

KarpathyKG is a local, markdown-first "LLM wiki" for building a cumulative knowledge base from curated source material.

The system has three layers:

- `raw/`: immutable source material
- `wiki/`: synthesized markdown pages maintained by the LLM
- `AGENTS.md`: the operating manual that tells the LLM how to maintain the wiki

## Core workflow

1. Place a new source file into `raw/inbox/`.
2. Ask the agent to ingest it.
3. The agent reads the source, writes or updates wiki pages, updates the index, and appends to the log.
4. Ask questions against the wiki and save valuable answers back into `wiki/analyses/`.
5. Periodically run a lint pass to find contradictions, weak coverage, or structural issues.

## Repository layout

```text
raw/
  inbox/
  sources/
  assets/
wiki/
  index.md
  log.md
  overviews/
  entities/
  concepts/
  sources/
  analyses/
  templates/
scripts/
tests/
```

## MVP principles

- Keep `raw/` read-only once a source is accepted into the collection.
- Prefer updating existing pages over creating duplicates.
- Keep markdown readable in Obsidian without extra tooling.
- Add automation only after the manual workflow feels stable.

## First milestone

The initial target is simple:

- scaffold the wiki
- document ingest, query, and lint rules
- ingest a few real sources manually
- refine templates and conventions from actual use

## Notes

- This repo is not yet a git repository.
- Search, lint, and index scripts can remain lightweight until the wiki grows large enough to justify more infrastructure.

## Helper commands

- `python scripts/md_to_pdf.py path\\to\\file.md` converts a markdown file into a simple PDF next to the source file
- `python scripts/md_to_pdf.py path\\to\\file.md -o path\\to\\file.pdf` writes the PDF to an explicit output path
