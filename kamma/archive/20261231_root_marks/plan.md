# Plan: root marks on two pages

## Architecture Decisions
- One-off replacement command, no kept script: it has no second use.
- The PDF workaround is deleted, because its only input disappears.

## Model Strategy
| Phase | Tier | Suggested model | Reason |
|---|---|---|---|
| 1 Pages | Fast | Sonnet | mechanical |
| 2 Rules and records | Fast | Sonnet | short text edits |
| 3 PDF code | Fast | Sonnet | small removal |

## Phase 1: Pages — *Fast*
- [x] Replace the 249 marks
  → verify: 0 marks left; marks turned into spaces in the old text give exactly the new text
- [x] Correct the `ummaggaṃ` row
  → verify: every root group on both pages exists in `dpd_roots`
- [x] Phase check
  → verify: `verify_roots.py` on both folders: no NO-ROOT; `verify_key.py` exits 0; `sbs_check.py <page> --since bb41d3e8`: no new issue

## Phase 2: Rules and records — *Fast*
- [x] Rule in `common.md` (no row in `decisions.md`, see spec point 3)
  → verify: grep finds it through this repo's link
- [x] Old audits, their counts, edit history file
  → verify: no audit row quotes a mark as current page text
- [x] Phase check
  → verify: `git status` in both repos lists only the planned files

## Phase 3: PDF code — *Fast*
- [x] Remove the replacement in `read_source`, docstring text, test, `tech.md` note
  → verify: ruff, pyright, pyrefly; `test_stacked_cells_output.py`, `test_generate_pdfs.py` pass
- [x] Phase check
  → verify: suttas PDF built; MN 107 text shows `√gam 1 a`, no `･`

## Results
- 249 marks replaced (224 + 25); all 249 root groups exist in `dpd_roots`.
- `verify_roots.py`: no NO-ROOT; the 3 DIFF lines left were there before and are false alarms. `verify_key.py` exits 0. `sbs_check.py`: 0 issues on both pages.
- 124 tests pass (three affected files); ruff, pyright, pyrefly clean.
- Suttas PDF: 224 roots as `√x 1`, no `･`, `·` or `×` beside a root.

## Leftovers
- `tests/test_verify_key.py`: two examples still use the old form of the root group with the mark. Done: `tests/test_verify_key.py`
- `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`: the two `pubbakicca-analysis.md` rows on `√dis` ask for `√dis 2 a`, but their own note says that `1` is correct (older than this thread). Done: both rows removed, counts corrected
- `kamma/audit/decisions.md`, row 2026-11-29 "root cells": the rule is now in `common.md` too, and the file does not repeat such rules. Dropped, the row stays as the record: "agree with sugegstuons"
