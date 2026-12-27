# Draft: automatic checks (organization audit, step 5)

**Created:** 2026-12-27, split from the audit of 2026-12-25 · **Run with:** `/kamma:1-plan` · **Related issues:** none · **Waits for:** nothing; steps 1 and 2, which it needed, are complete · **Source:** full audit with done steps and rejected ideas: `git show 5942543d:kamma/draft/project-organization-audit.md`

**Problem.** Ruff, pyright and the strict build never run on GitHub. Tests run only in the manual Pātimokkha workflow. Six test files and `verify_key.py` need code from dpd-pali-courses.

**Fix.** Add `.github/workflows/checks.yaml` for pull requests and pushes to `main`:

1. Clone dpd-pali-courses at the pinned commit into `../../dpd-pali-courses`. All 8 symlinks should then work. This follows from the link paths and is **not tested on GitHub yet**.
2. `uv sync --frozen`, then `ruff check`, `ruff format --check`, and pyright on the tracked files outside `scripts/archive/`.
3. Run the tests by file name, never bare `pytest`.
4. Run `web_preprocessing.sh`, then `git diff --exit-code`, then `mkdocs build --strict`.
5. Run `scripts/verify_key.py` without `--dpd`.

If the clone works, use it in the deploy and PDF workflows too, instead of the `clean_markup.py` download, so there is only one way to get shared code.

Also add `verify_key.py` as a pre-commit hook for `docs/6-pali-class/` and the TSV.

**Check.** Break one table cell on a test branch: the workflow must fail. Restore it: the workflow must pass.
