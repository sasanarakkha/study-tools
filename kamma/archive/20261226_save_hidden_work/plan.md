# Plan: save hidden work in Git

Source: `kamma/draft/project-organization-audit.md`, step 1 only. No GitHub issue.
Spec: `spec.md` in this folder.

**Decisions.** Use `/archive/` so that only the root image folder stays ignored. Import the moved tool as `scripts.archive.dpd_example_rule`. Test an export of the staged files, so that problems show before anything is committed.

### Phase 1: make the files visible
- [x] `.gitignore`: delete `tests/` with its comment, delete `ClAUDE.md`, change `archive` to `/archive/`
  → verify: `git check-ignore tests/x.py scripts/archive/x.py kamma/archive/x.md CLAUDE.md` prints nothing; `git check-ignore archive/x` still prints the path
- [x] Move `dpd_example_rule.py` to `scripts/archive/`; correct the import and docstring in its test, and the tool's own path in its usage text
  → verify: ruff, pyright and pyrefly are clean on both files; `uv run pytest tests/test_dpd_example_rule.py -v` passes
- [x] `AGENTS.md`: delete the rule "New tests are ignored by git"
  → verify: `grep -n "add -f" AGENTS.md` prints nothing
- [x] Phase check: `git status --short -uall` shows the 109 files, the edits above, this thread's files and the changes that were there before, nothing else

### Phase 2: stage and test
- [x] Repeat the pattern search for keys and emails; read the hits
  → verify: only the 2 known harmless hits (`secrets.GITHUB_TOKEN` in a plan, `LINE_TOKEN` in `epub_apply.py`)
- [x] Stage the files by name, never `git add -A`
  → verify: `git diff --cached --name-only` has no `pat-audit-tsv.md`, `.DS_Store`, `kamma/draft/` or `20261222_sheet_comments/`
- [x] Export with `git checkout-index -a --prefix=../study-tools-check/` (next to this repo, so the links to dpd-pali-courses work) and run the 4 tests there by name with its own `uv` environment
  → verify: 90 tests pass, 16 test files are present, `CLAUDE.md` points to `AGENTS.md`; then delete only that export folder

### Phase 3: commit and push, after `/kamma:3-review`, in `/kamma:4-finalize`
- [ ] Ask the owner whether `kamma/archive/` may be public (not answered yet, see spec); if no, unstage it and ignore it
  → verify: the answer is written here. 2026-12-26: not answered; commits are local only, the push waits for the answer
- [ ] Three commits on `main`: (1) tests, the moved tool, `.gitignore`, `AGENTS.md`, `CLAUDE.md`; (2) archived scripts; (3) archived threads
  → verify: `git ls-tree -r --name-only HEAD kamma/archive | wc -l` gives at least 83; `git ls-tree -r --name-only HEAD scripts/archive | wc -l` gives 24
- [ ] Ask the owner, then push
  → verify: `git status -sb` shows `main` level with `origin/main`
