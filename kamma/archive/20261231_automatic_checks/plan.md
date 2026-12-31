# Plan: automatic checks

## Architecture Decisions

- One job with steps in order, with the same actions and Python version as `deploy_site.yaml`.
- A shell `git clone --depth 1` of courses, because `actions/checkout` cannot write outside the workspace.
- The latest courses `main`, not a pinned commit: the local links always show the current courses files, and a stale pin broke both builds on 2026-12-30.
- Test names come from `git ls-files 'tests/test_*.py'`, so a new test file is never forgotten.
- The hook sits after `patimokkha-regen`, so it checks the regenerated pages.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
|---|---|---|---|
| 1 | Fast | Sonnet | small, fully specified edits |
| 2 | Fast | Sonnet | run commands and read results |

The owner approved running both phases in the planning session (Opus).
- After review: the "changed nothing" step uses `git add -A && git diff --cached --exit-code`, because plain `git diff` misses new files; `shell: bash` turns on pipefail.

## Phase 1 — Workflow and hook — *Fast*

- [x] 1.0 Write the thread files with the draft's path and content, then delete the draft.
  → verify: `kamma/drafts/automatic-checks.md` is gone and `spec.md` quotes its asks.
- [x] 1.1 Write `.github/workflows/checks.yaml`.
  → verify: its commands, run in order in a clean copy, all exit 0.
- [x] 1.2 Add the `verify-key` hook to `.pre-commit-config.yaml`.
  → verify: in a clean copy it fails with a broken cell staged, passes once restored, and is skipped for a README-only change.
- [x] 1.3 Update the `verify_key.py` entry in the README and the "not wired into pre-commit or CI yet" line in `kamma/tech.md`; add the rule "push courses first".
  → verify: `grep -n "not wired into" kamma/tech.md` finds nothing.
- [x] 1.4 Phase check.
  → verify: the pre-commit hooks pass on the changed files.

## Phase 2 — Test on GitHub — *Fast*

- [x] 2.1 In a separate clone, make branch `test-checks` from `origin/main` with the workflow and one broken table cell. Push it and open a draft pull request.
  → verify: the run fails at the `verify_key.py` step.
  Result: pull request #33, run 52913468230 failed at "Check the word tables"; all steps before it passed.
- [x] 2.2 Restore the cell and push again.
  → verify: the run passes.
  Result: run 52913628016 passed all steps in 1 min 19 s, 338 tests.
- [x] 2.3 Close the pull request without merging and delete the branch.
  → verify: `gh pr list` is empty and the branch is gone.

## Phase 3 — Leftovers the owner asked to fix — *Fast*

- [x] 3.1 Use `actions/checkout@v5` and `astral-sh/setup-uv@v7` in all four workflows, the smallest updates that run on Node.js 24.
  → verify: no `checkout@v4` or `setup-uv@v5` is left, and both inputs used (`python-version`, `enable-cache`) exist in v7.
- [x] 3.2 `regen_patimokkha.yaml` starts `checks.yaml` after its push; `checks.yaml` gets `workflow_dispatch`.
  → verify: all workflow files parse, and the called workflow has the trigger.

## Leftovers

- Outdated Node.js 20 actions. Done: 3.1.
- `regen_patimokkha.yaml` started no checks. Done: 3.2.
- dpd-pali-courses commit `2ef4a7fe` is not pushed. Open: pushing to that repo needs the owner's clear go-ahead. The checks do not need it.
