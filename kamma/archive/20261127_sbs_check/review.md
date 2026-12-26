## Thread
- **ID:** 20261127_sbs_check
- **Objective:** read-only SBS check for per and sutta pages (`scripts/sbs_check.py`), with its baseline for handoff 5.

## Files Changed
- `scripts/sbs_check.py` (new): per/sutta pages vs the SBS table; pairing via shared `sbs_sync.compare`.
- `scripts/verify_key.py`: `Row.source_label`; `block_above` stops at a citation line.
- `tests/test_sbs_check.py` (new, gitignored; needs `git add -f`), `tests/test_verify_key.py`: tests.
- `README.md`, `kamma/tech.md`: script registry entries.
- `kamma/draft/5-sbs-sync-preexisting.md`: baseline counts under Inputs.
- dpd-pali-courses `kamma/edits/scripts/sbs_sync.py`: `pos_ok` uses `dpd_check.headword_key_pos`.
- dpd-pali-courses `kamma/edits/scripts/dpd_check.py`: `cs` removed from `VERB_POS`; `tests/test_sbs_sync.py` (gitignored) test updated.
- Not this thread (owner's own edits): `.gitignore` (`sources/`), `kamma/draft/3-dpd-example-rule.md`.

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `scripts/sbs_check.py` `--since` loop | A page absent at the rev aborted the whole run with exit 1 | Spec: exit 1 only for an unreadable rev; a new page is normal | Fixed: rev checked once up front (`rev_exists`); a page missing at the rev compares against empty text |
| 2 | nit | `scripts/sbs_check.py` `db_sources_without_page` | Runs on any sutta sub-folder, so a sub-folder run lists every other DB source | Noise on partial runs; already noted in plan | Skipped (owner) |
| 3 | minor | dpd-pali-courses `kamma/edits/scripts/dpd_check.py:61` `VERB_POS` | Held `cs` (conjugational sign), which is not a verb | Owner: a grammar-book term, never a POS in our materials; the 3 SBS rows on `cs` headwords have no example, so no output effect | Fixed (owner request): `cs` removed |

## Fixes Applied
- Finding 1: `rev_exists()` + empty old text for pages new since the rev; test `test_since_page_added_after_rev` (failed before the fix with exit 1, passes after).
- Finding 3: `cs` removed from `dpd_check.VERB_POS`; courses test renamed `test_pos_ok_imperf_is_verb_cs_is_not` (failed before, passes after). Before/after in both repos identical (see plan.md, Review section).

## Test Evidence
- `uv run pytest tests/test_sbs_check.py tests/test_verify_key.py` (scope: both thread test files) → 124 passed
- ruff check, ruff format, pyright (0 errors), pyrefly (0 diagnostics) on `scripts/sbs_check.py`, `scripts/verify_key.py`, both test files → clean
- `sbs_check.py docs/6-pali-class/sbs-per-analysis` and `… suttas` (scope: all 77 per + 58 sutta pages, real DB) → exit 0; output identical line for line to the recorded baseline (per 740, sutta 494); identical again after the fix
- `sbs_check.py …/suttas/sn-22/22-59.md` → no line with 20715
- `--since HEAD` on all suttas → 0 issues, exit 0; `--since nope` → exit 1; scratch repo with a page added after HEAD → 2 of 2 pages checked
- `cs` removal, before/after (scope: courses `sbs_sync check` on all 29 key files + `verify_key --course all --dpd` console/TSV; study-tools `verify_key --dpd` console/TSV + `sbs_check.py` on all per and sutta pages) → all identical; ruff/pyright/pyrefly clean on `dpd_check.py`; courses `test_sbs_sync.py` + `test_verify_key.py` 106 passed; study-tools 3 test files 137 passed
- CodeRabbit (`--type uncommitted`) → 0 findings, but reviewed tracked files only (skipped untracked `scripts/sbs_check.py`)

## Not Verified
- Courses `pos_ok` proof (29 key files, `verify_key --course all --dpd`, 38 tests) taken from the plan record, not rerun.
- `Row.source_label` carry-over into later sections without their own citation line: only covered by the baseline spot checks.
- Owner gate on `pos_ok`: yes (2026-11-27), with `cs` removed (finding 3).

## Verdict
PASSED
- Review date: 2026-11-27
- Reviewer: Claude Opus 5.5 (fresh session, independent of implementation)
