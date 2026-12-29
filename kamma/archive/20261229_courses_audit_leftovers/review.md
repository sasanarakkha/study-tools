## Thread
- **ID:** 20261229_courses_audit_leftovers
- **Objective:** Bring three fixes from the dpd-pali-courses project audit into this repo (no GitHub issue).

## Files Changed
- `scripts/clean_dead_links.py` — deleted (it could delete list lines with broken links)
- `scripts/web_preprocessing.sh` — call to that script removed
- `README.md` — "link repair" removed from the `web_preprocessing.sh` entry
- `scripts/generate_pdfs.py` — `check_font_files`: stop when a font file is missing
- `scripts/verify_key.py` — default database path taken from `sbs_sync.DB`
- `scripts/epub_check.py` — `INDEX` and `CORPUS` built from `ROOT`
- `tests/test_generate_pdfs.py` — new test for the missing-font stop

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | nit | `README.md:53` | The line edited here still says the script "runs localization"; it has no such step (also `kamma/tech.md:12`) | Wrong description; existed before, already in the plan's Leftovers | Remove the word in both files, if the owner agrees |
| 2 | nit | `tests/test_generate_pdfs.py:10` | Only the helper is tested, not its call in `main()` or the `--html-only` skip | Removing the call would not fail a test | Optional; both were tried by hand in this review |

CodeRabbit gave one "major" question (`scripts/epub_check.py:37`: are the paths one level too high?). Rejected: this repo is one folder deeper than courses, and both paths exist.

Request lines: R1, R2, R3 (with the `epub_check.py` answer) met; R4 met (no footer in the PDF CSS, nothing to fix).

## Fixes Applied
- None

## Test Evidence
- ruff check, ruff format --check, pyright, pyrefly (scope: the 4 changed or new Python files) → pass
- `uv run pytest tests/test_generate_pdfs.py tests/test_stacked_cells_output.py tests/test_verify_key.py tests/test_epub_check.py -q` (scope: these 4 files only) → 163 passed
- All steps of `web_preprocessing.sh`, one by one, in a copy of the repo (scope: all of `docs/` and `mkdocs.yaml`) → no file changed
- `mkdocs build --strict` in the copy (scope: whole site) → exit 0; with a broken link added to a list item → warning and exit 1. With `-q` the same broken link passes (exit 0); the deploy does not use `-q`
- `generate_pdfs.py sbs-per-analysis` in the copy (scope: 1 of 3 folders) → builds, Inter fonts only; with `Inter-Bold.ttf` removed → `Missing font file: identity/fonts/Inter-Bold.ttf`, exit 1; `--html-only` still exits 0
- `verify_key.py --dpd` (scope: all sources) → exit 0 with the default database; `DPD_DB` set to a missing file → that path is reported, exit 1
- `epub_check.py` (scope: full run) → output identical with the new defaults and with the old paths passed as options

## Not Verified
- The deploy on GitHub itself; only its commands were run locally
- PDFs of `bhikkhu-patimokkha` and `suttas` were not built
- CodeRabbit covered `scripts/` only: `README.md` and the new test were left out, to keep other sessions' files out of the run
- The failing-first run of the new test is taken from `plan.md`

## Verdict
PASSED
- Review date: 2026-12-29
- Reviewer: independent subagent, model: claude-opus-5-6
- Independence: full (separate context)
