# Plan: courses audit leftovers (20261229_courses_audit_leftovers)

No GitHub issue. Spec: `spec.md` in this folder. "courses" = `../../dpd-pali-courses` (read only).

## Architecture Decisions

- **Dead links:** no replacement script. `mkdocs build --strict` in the deploy already reports broken links.
- **Font check:** copy `check_font_files` from courses `scripts/generate_pdfs.py`. It is 7 lines, and the two generators are separate local files, so no shared module.
- **Database path:** reuse `sbs_sync.DB`, as `scripts/sbs_check.py` does, instead of a second default.
- **`epub_check.py`:** build both paths from its existing `ROOT` (`ROOT.parent.parent / "dpd-db" / …`). They are not the database, so `$DPD_DB` does not apply.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1 | Fast | Sonnet | Small, fully specified edits and checks |

## Phase 1 — Apply the fixes — *Fast*

- [x] 1.1 Dead links: `git rm scripts/clean_dead_links.py`. Remove its comment and call from `scripts/web_preprocessing.sh`, and "link repair" from its entry in README.md.
  → verify: `git grep -n clean_dead_links -- ':!kamma'` prints nothing; `bash -n scripts/web_preprocessing.sh` passes
- [x] 1.2 Failing test first: create `tests/test_generate_pdfs.py`, starting with a one-sentence purpose line. A temporary CSS file names `fonts/Gone.ttf`; `check_font_files` must raise `SystemExit` with `Gone.ttf` in the message. Model: `test_missing_font_file_stops_with_its_name` in courses.
  → verify: `uv run pytest tests/test_generate_pdfs.py -v` fails because the function is missing; paste the output here
  Output: `AttributeError: module 'scripts.generate_pdfs' has no attribute 'check_font_files'` — 1 failed in 0.06s
- [x] 1.3 Add `check_font_files` to `scripts/generate_pdfs.py` (import `Path`). Call it in `main()` with `CSS_PATHS[0]` after the arguments are parsed, unless `--html-only`.
  → verify: the 1.2 test passes; `uv run python scripts/generate_pdfs.py sbs-per-analysis` ends with "ok"; `pdffonts output/pdf/sbs-per-analysis.pdf` lists only Inter fonts
- [x] 1.4 `scripts/verify_key.py`: import `DB` from `sbs_sync`, set `DEFAULT_DPD = Path(DB)`, and give the new default in the docstring (`$DPD_DB`, else `dpd-db/dpd.db` beside the courses repo).
  → verify: `uv run python scripts/verify_key.py --dpd` finds the database; `DPD_DB=/nonexistent/x.db uv run python scripts/verify_key.py --dpd` reports that path as missing
- [x] 1.5 `scripts/epub_check.py`: save its output, then build `INDEX` and `CORPUS` from `ROOT`.
  → verify: both paths exist when printed; the output of `uv run python scripts/epub_check.py` is the same before and after the edit; `git grep -n "/Users/" -- scripts ':!scripts/archive'` prints nothing
- [x] 1.6 Phase check, Python: run on the four changed or new files (`scripts/generate_pdfs.py`, `scripts/verify_key.py`, `scripts/epub_check.py`, `tests/test_generate_pdfs.py`): `uv run ruff check --fix`, `uv run ruff format`, `uv run pyright`, and `uv run --with pyrefly pyrefly check --min-severity warn`. Then `uv run pytest tests/test_generate_pdfs.py tests/test_stacked_cells_output.py tests/test_verify_key.py tests/test_epub_check.py -v`. Never the full suite.
  → verify: all pass
- [x] 1.7 Phase check, site: note `git status --short`, then run `bash scripts/web_preprocessing.sh` and `uv run mkdocs build --strict -d temp/site_audit_leftovers`.
  → verify: both exit 0; `git diff --stat -- docs mkdocs.yaml` is empty. If it is not, stop and show the owner the diff; do not revert or commit it.
  Deviation: another session had uncommitted changes in `docs/` (`236-as.md`) and the TSV, so the diff could not be empty. Checked instead with a hash of every file in `docs/` and `mkdocs.yaml` before and after: identical; both commands exit 0.

## Leftovers

- README.md, `web_preprocessing.sh` entry, and `kamma/tech.md`, build step 1: both say the script localizes assets, but it has no such step. (Review nit 1.) **Done:** README.md and `kamma/tech.md` corrected, in the follow-up to this thread.
- `scripts/generate_pdfs.py`: `mark_wide_tables`, `remove_empty_thead` and `process_footnotes_for_pdf` have no callers. **Done:** the three functions deleted; the HTML for all three PDFs is identical before and after, in the follow-up to this thread.
- The PDFs have no footer or page numbers. **Dropped:** a new feature the owner has not asked for.
- Review nit 2: no test covers the call of `check_font_files` in `main()`. **Dropped:** a one-line call, tried by hand in the review.
- Not verified: the deploy on GitHub. **Dropped:** it runs the same commands, which pass locally, and shows its own result on the next push.
- Not verified: PDFs of `bhikkhu-patimokkha` and `suttas`. **Dropped:** the new check runs once, before any folder, and does not depend on the folder.
- Not verified: CodeRabbit on `README.md` and the new test. **Dropped:** a two-word edit and a short test, both read by the reviewer.
- Not verified: the failing-first test run, in review. **Done:** seen in the implementing session and recorded under task 1.2.
- Full test suite not run. **Dropped:** the owner runs it.
