## Thread
- **ID:** 20261226_save_hidden_work
- **Objective:** make Git track the 109 files that `.gitignore` hid (83 archived threads, 20 archived scripts, the moved tool, 4 tests, the `CLAUDE.md` link).

## Files Changed
- `.gitignore` — `tests/` and `ClAUDE.md` removed, `archive` narrowed to `/archive/`
- `AGENTS.md` — obsolete "New tests are ignored by git" rule removed
- `CLAUDE.md` — link to `AGENTS.md`, now tracked
- `scripts/archive/` — 20 scripts plus `dpd_example_rule.py`, moved from `kamma/audit/scratch/`
- `tests/` — 4 test files, now tracked
- `kamma/archive/` — 83 files, now tracked

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `tests/test_sbs_sync_preexisting.py` | 3 pyright errors: types taken from a module loaded with `importlib` | The pre-commit hook runs pyright on `tests/`, so commit 1 would be refused. The spec only checked ruff | Import `scripts.archive.sbs_sync_preexisting` normally (fixed) |
| 2 | nit | `plan.md`, Phase 3 | `git ls-files` counts staged files, so both count checks pass before any commit | The check cannot fail | Use `git ls-tree -r --name-only HEAD <folder>` after the commits |
| 3 | nit | `plan.md`, Phase 3 | If the owner answers "no", an ignored `kamma/archive/` also hides this thread once finalize moves it there | The thread record would again exist only on this Mac | Include it in the separate backup |

## Fixes Applied
- Finding 1: fixed and staged. Findings 2 and 3 are notes for finalize.

## Test Evidence
- `git check-ignore` on the 4 example paths and `archive/x` → pass (only `archive/x` is ignored)
- Files on disk compared with the index in the three folders → equal, except an ignored `tests/.DS_Store` and `__pycache__`
- Staged set: 111 files = 109 + `.gitignore` + `AGENTS.md`; nothing from other work → pass
- Export of the staged files with its own `uv` environment, 4 tests by name → 90 passed, 16 test files (run before fix 1; export folder deleted)
- The same 4 tests in the working tree after fix 1 → 90 passed
- ruff, ruff format, pyright, pyrefly on the 4 tests and `dpd_example_rule.py` → clean after fix 1
- `pre-commit run --files` on the files of commits 1 and 2 → all hooks passed after fix 1
- Pattern search for keys and emails in all staged files → no real hit; the 3 Google IDs are already public
- Workflow triggers read → a push of these files starts none

## Not Verified
- Private remarks: only a keyword search was made in `kamma/archive/`, not a full read. The owner still has to answer whether it may be public.
- CodeRabbit was not run: it would send the archive to an outside service before that answer.
- The other 12 test files were not run. The archived scripts were not run, except `dpd_example_rule.py --help`; 6 known ruff errors remain in them (excluded in pre-commit).
- The tests need the sibling checkout `dpd-pali-courses` (linked modules), as before.

## Verdict
PASSED
- Review date: 2026-12-26
- Reviewer: Claude Opus subagent (did not implement the thread)
