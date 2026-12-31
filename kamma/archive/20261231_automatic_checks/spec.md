# Spec: automatic checks

Source: `kamma/drafts/automatic-checks.md` (organization audit, step 5; removed once this thread held its content). Full audit: `git show 5942543d:kamma/draft/project-organization-audit.md`. GitHub issue: none.

## Overview

Ruff, pyright and `scripts/verify_key.py` never run on GitHub, and tests run only in the manual Pātimokkha workflow. Add one workflow that runs all checks, and one pre-commit hook.

## Request lines

- R1: "kamma/drafts/automatic-checks.md" (the draft, whose asks are R2 to R8)
- R2: "Add `.github/workflows/checks.yaml` for pull requests and pushes to `main`"
- R3: "Clone dpd-pali-courses at the pinned commit into `../../dpd-pali-courses`."
  - Answer (user, 2026-12-31): "yes go on with the execution", to a plan that uses the latest `main` instead of a pinned commit.
- R4: "`uv sync --frozen`, then `ruff check`, `ruff format --check`, and pyright on the tracked files outside `scripts/archive/`."
- R5: "Run the tests by file name, never bare `pytest`."
- R6: "Run `web_preprocessing.sh`, then `git diff --exit-code`, then `mkdocs build --strict`." and "Run `scripts/verify_key.py` without `--dpd`."
- R7: "Also add `verify_key.py` as a pre-commit hook for `docs/6-pali-class/` and the TSV."
- R8: "Break one table cell on a test branch: the workflow must fail. Restore it: the workflow must pass."
- R9: "fix those commit and archive the thread" (2026-12-31, about the leftovers: the Node.js 20 warning, the unpushed courses commit, and the Pātimokkha workflow that starts no checks)

## What it should do

- Every pull request and every push to `main` runs all checks; any failure turns the run red. `regen_patimokkha.yaml` starts the checks itself after its push, because GitHub starts no workflows for pushes made with its own token.
- A commit that touches `docs/6-pali-class/` or `data/patimokkha_word_by_word.tsv` is stopped if `verify_key.py` finds an error.

## Assumptions & uncertainties

- Verified before planning, in clean clones laid out as on GitHub (also shallow ones): every step passes, 338 tests pass, and `verify_key.py` exits 1 on a table row with a missing cell.
- Verified in Phase 2: the clone outside the workspace on a GitHub runner, and the tests on Linux.
- `kamma/edits/scripts` and `kamma/audit/scripts` are links to `../../dpd-pali-courses` as seen from the repo root. Six test files and `verify_key.py` import from there.
- The DOCX tests need pandoc and the PDF code needs pango.

## Constraints

- Read-only permissions; no change to the deploy, PDF or release workflows, except the action versions (R9).
- Nothing is pushed to `main` by the agent. The commit was asked for in R9.
- Courses must be pushed before study-tools when a change touches both.

## How we'll know it's done

- On a test pull request the run fails with a broken table cell and passes once it is restored.
- The hook stops a commit with a broken cell and lets a good one through.

## What's not included

- Blocking the deploy, branch protection, pyrefly and the `--dpd` check on GitHub.
