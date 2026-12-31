## Thread
- **ID:** 20261231_automatic_checks
- **Objective:** run all checks on GitHub for every pull request and push to `main`, and run `verify_key.py` before commits that change the word tables.

## Files Changed
- `.github/workflows/checks.yaml` — new workflow with all checks
- `.github/workflows/deploy_site.yaml`, `generate_documents.yaml` — newer action versions
- `.github/workflows/regen_patimokkha.yaml` — newer action versions, starts the checks
- `.pre-commit-config.yaml` — new `verify-key` hook
- `README.md` — `verify_key.py` entry names the hook and the workflow
- `kamma/tech.md` — CI/CD line and the `verify_key.py` note
- `kamma/drafts/automatic-checks.md` — deleted, its content is in `spec.md`

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `checks.yaml`, "Check that pre-processing changed nothing" | plain `git diff` ignores new files | a generated page that was not committed would pass | fixed |
| 2 | minor | `regen_patimokkha.yaml` | its push starts no checks | regenerated pages are first checked at the next normal push | fixed: it starts `checks.yaml` itself |
| 3 | nit | `checks.yaml`, steps with a pipe | without pipefail a failed `git ls-files` was hidden | the tool would run without file names | fixed |
| 4 | nit | `spec.md`, assumptions | "Not verified before Phase 2" was outdated | wrong picture for a later reader | fixed |

Request lines: R1, R2 and R4 to R8 met; R3 met as amended by the user's answer (latest `main`, no pinned commit).

## Fixes Applied
- The step now runs `git add -A && git diff --cached --exit-code`; a new file gives exit 1, a clean tree exit 0.
- `shell: bash` for all steps, which turns on pipefail; a failing first command now gives a non-zero exit.
- `spec.md` corrected.
- `regen_patimokkha.yaml` starts the checks, and all workflows use `checkout@v5` and `setup-uv@v7` (asked for by the user, R9).

## Test Evidence
- GitHub run 52913468230 (pull request #33, one broken cell; `origin/main` plus the workflow before the review fixes) → failed at "Check the word tables", as intended
- GitHub run 52913628016 (cell restored) → pass, all steps, 338 tests
- All workflow commands after the review fixes, with pipefail (clean copy on macOS, whole project) → pass
- `verify-key` hook in a clean copy: README only → skipped; broken cell → failed; restored → pass
- `uv run pre-commit run --files <changed files>` (before the review fixes) → pass
- `uv run python scripts/verify_key.py` (working tree, with the uncommitted notation work) → exit 0

## Not Verified
- The workflow changes made after run 52913628016 (review fixes, action versions, start of the checks from `regen_patimokkha.yaml`) have not run on GitHub.
- CodeRabbit did not review anything: rate limit reached.
- R9 partly met: courses commit `2ef4a7fe` is not pushed; that needs the user's clear go-ahead.

## Verdict
PASSED
- Review date: 2026-12-31
- Reviewer: independent subagent
