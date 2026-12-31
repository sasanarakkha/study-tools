# Plan: clean up older damage on the pali-class pages

## Architecture Decisions

- One-time script `scripts/fix_apc_tables.py`, then `scripts/archive/`. It stops if the word sequence changes.
- Quotation marks are read place by place, because many are never closed.
- Owner: all phases run in one session on Opus (2026-12-31).

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1 | Fast | Sonnet | script with a strict check |
| 2 | Pro | Opus | each quotation must be read |
| 3 | Fast | Sonnet | checks and records |

## Phase 1 — Tables and small errors — *Fast*

- [x] Write the script, run it on the three pages
  → verify: 180 rows restored, 0 borderless left, same word sequence; a copy with one word removed fails
- [x] Read all irregular places (about 20)
  → verify: each row stands in the table of its own sentence
- [x] Apply spec items 2–5
  → verify: a search for each old form finds nothing; new rows are in their tables
- [x] Phase check
  → verify: `uv run python scripts/verify_key.py` exits 0

## Phase 2 — English quotation marks — *Pro*

- [x] Correct them page by page
  → verify: a rescan lists only nested marks and apostrophes; without quotation marks the text is unchanged
- [x] Phase check
  → verify: `uv run python scripts/verify_key.py` exits 0

## Phase 3 — Checks and records — *Fast*

- [x] Record the owner's decisions in `kamma/audit/decisions.md`
  → verify: `uv run python kamma/edits/scripts/decisions.py check` exits 0
- [x] Build the site, read changed tables in the output
  → verify: build passes, restored rows are inside tables
- [x] Archive the script, delete the draft
  → verify: both gone from their old places

## Leftovers

- Single opening marks of Pāḷi quotations. Answered: "agree with 1" (they stay; row in `kamma/audit/decisions.md`).
- Unbalanced English double marks on old pages, found by the review. Done: 13 pages, under "finihsh leftover if any".
- Stray mark in `'sleeping for the rest` (draft course). Done: removed.
