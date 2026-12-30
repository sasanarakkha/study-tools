## Thread
- **ID:** 20261230_shared_file_builds
- **Objective:** six shared scripts are real files in study-tools and dpd-pali-courses ("courses"), so each repo works and builds alone, in any push order.

## Files Changed
study-tools:
- `tools/clean_markup.py`, `scripts/verify_pdf_content.py` — link replaced by a real file
- `tools/printer.py`, `scripts/fix_heading_hierarchy.py`, `scripts/grammar_check.py`, `scripts/rewrite_english.py` — same text as in courses
- `scripts/sync_shared_files.py`, `tests/test_sync_shared_files.py` — new sync check and its tests
- `.pre-commit-config.yaml` — two hooks: sync check, tests that use `clean_markup.py`
- `.github/workflows/deploy_site.yaml`, `generate_documents.yaml` — download step removed
- `tests/test_grammar_check.py` — moved to courses, text unchanged
- `AGENTS.md`, `README.md`, `kamma/tech.md`, `kamma/drafts/` — docs

courses:
- `scripts/grammar_check.py`, `scripts/rewrite_english.py` — link replaced by a real file
- the other four shared files — header comment; `tests/test_grammar_check.py` — new here
- `AGENTS.md`, `README.md` — docs

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `scripts/sync_shared_files.py`, `state` | A copy edited here while courses had a different uncommitted edit gave "edited only here; copy it to dpd-pali-courses" | Following the advice overwrites the unfinished work in courses | Say "both, merge by hand" (fixed) |
| 2 | minor | `tests/test_sync_shared_files.py` | The tests still passed when `home_past` was replaced by `my_past` in `state` | That rule stops the hook from overwriting an edit already committed here | Case added (fixed) |
| 3 | nit | `README.md`, `verify_pdf_content.py` entry | "Shared from dpd-pali-courses" said twice | Repetition | Shortened (fixed) |
| 4 | nit | `scripts/sync_shared_files.py` | At a commit in a linked worktree beside study-tools the hook says ok even when courses is newer | Git sets `GIT_DIR` there, so the repo is compared with itself | Not fixed: no such worktree exists; in Leftovers |
| 5 | nit | `plan.md` 1.1 | The output of the failing first test was asked for but not pasted | No record of the red run | A link was put back in a scratch clone: the test fails |

CodeRabbit (both repos, new files included): 13 findings. One is finding 1. Seven concern old behaviour of the shared scripts (in Leftovers). Five were not taken: the download step it wants removed is already gone; a missing shared file already breaks the hook; explicit UTF-8 and the state hash of `rewrite_english.py` are old behaviour with no known harm; the import of `tools` works in a separate copy.

## Fixes Applied
- Findings 1-3. The six shared files were not touched.

## Test Evidence
- study-tools: `test_sync_shared_files`, `test_markup_hook`, `test_generate_pdfs`, `test_generate_docx`, `test_stacked_cells_output` → pass; `test_sync_shared_files` again after the fixes → 15 passed
- courses: `test_clean_markup`, `test_markup_hook`, `test_verify_pdf_content`, `test_fix_heading_hierarchy`, `test_grammar_check` → 37 passed
- Each of the two new cases fails on the faulty logic → seen
- ruff, format, pyright, pyrefly (six shared files, the sync script and its test in study-tools) → pass; in courses the same four on the six files and `tests/test_grammar_check.py` → pass
- `cmp` on the six files → identical; the moved test equals the old one
- Real `git commit` in scratch clones of both repos → as specified: study-tools committed first with courses uncommitted; newer courses version, with and without `git add`; edit here; edit in both; courses version taken back; `mark_underlines` missing in courses (the tests stop the commit)
- study-tools copied alone: preprocessing, `mkdocs build --strict`, PDFs, DOCX, sync check → all exit 0
- courses copied alone: preprocessing, `mkdocs build --strict`, `verify_key.py`, `--help` of the two scripts → all exit 0

## Not Verified
- R2, R4 partly met: the real GitHub run, in either push order, is only possible after the owner's push (accepted by the owner). R1, R3, R5, R6, R7: met, tried in local copies.
- `grammar_check.py` and `rewrite_english.py` in courses beyond `--help` and the grammar tests.
- The two new hooks together with ruff, pyright and pyrefly in one commit: those three were skipped in the scratch commits.
- PDFs and DOCX: that they build, not how they look.

## Verdict
PASSED
- Review date: 2026-12-30
- Reviewer: independent subagent, model: Opus 5.6 (claude-opus-5-6); CodeRabbit CLI
- Independence: full (separate context)
