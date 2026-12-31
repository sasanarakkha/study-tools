## Thread
- **ID:** 20261231_old_page_leftovers
- **Objective:** clean up older damage on the pali-class pages: lost table borders, garbled lines, quotation marks

## Files Changed
- `docs/6-pali-class/advanced/apc-key-to-*.md` (3) — 183 rows back in their tables, 13 tags, idiom rows, doubled and unclosed marks
- `docs/6-pali-class/sbs-per-analysis/*.md` (18), `sbs-per-analysis.md`, `sbs-per-ex.md`, `suttas/mn-107-…`, `suttas/sn-56/` (6), `draft-advanced-pali-course.md` — quotation marks in English
- `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md` — also the parts of `chand'āharaṇañ'ca`
- `kamma/audit/decisions.md` (in dpd-pali-courses) — two decisions
- `scripts/archive/fix_apc_tables.py` — the one-time script
- `kamma/drafts/old-page-leftovers.md` — removed

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `apc-key-to-exercises-40-50.md`, `cāhaṃ` | one borderless row left (`ind+pn`) | R1 | fixed |
| 2 | major | `56-27.md` | `'noble truths'` missed | R1 | fixed |
| 3 | major | `per-23` | four quotations without an opening mark | half-fixed passage | fixed |
| 4 | minor | 10 per pages, pubbakicca, APC 30-39, idioms | older unbalanced double marks | quotation rule | fixed |
| 5 | minor | draft course | `'sleeping` never closed | stray mark | removed |
| 6 | nit | script | matched only `pron`, `noun`, `verb` | missed 1 | one-time script; page fixed by hand |
| 7 | — | CodeRabbit, `pubbakicca-analysis.md` | "restore the gloss for `chand'ārahānaṃ`" | false: its row and gloss are still there | none |

## Fixes Applied
- Findings 1–5.

## Test Evidence
- Word comparison with HEAD, marks and borders ignored (all changed pages) → only the approved corrections; `mn-107` also shows root changes of the thread 20261231_root_meanings
- Script word check on a copy with one word removed (3 pages) → fails as it should
- `uv run python scripts/verify_key.py` (whole project) → exit 0
- `uv run python kamma/edits/scripts/decisions.py check` → ok
- `web_preprocessing.sh` and `mkdocs build` into a scratch folder → pass; restored rows inside tables, none outside
- ruff, pyright, pyrefly on the script → clean
- CodeRabbit on `scripts` and `docs`, before the review fixes → 1 finding, false

## Not Verified
- Whether other tags inside tables that were never broken are right (outside the spec).

## Verdict
PASSED
- Review date: 2026-12-31
- Reviewer: independent subagent, plus kamma (inline) for the fixes
