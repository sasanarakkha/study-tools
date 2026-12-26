# Plan: workflow triggers and shared code

Source: `kamma/draft/project-organization-audit.md`, step 2 only. No GitHub issue.
Spec: `spec.md` in this folder.

## Architecture Decisions

- `branches: [main]` and `tags: ['artifacts-*']` are added together. The branch limit alone would stop PDF builds for new releases.
- The `clean_markup.py` download step stays; only its commit is fixed. Step 5 of the audit may replace it with a clone.
- No new scripts or tests: only three YAML files and the notes change.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
|---|---|---|---|
| 1 | Fast | Sonnet | Small edits, all specified |
| 2 | Fast | Sonnet | Commands and checks |
| 3 | Fast | Sonnet | Commit, push, watch runs |

The owner chose Sonnet for the review too (2026-12-27).

## Phase 1 — edit the workflows — *Fast*

- [x] `kamma/tech.md`, "Clean markup conventions": say that both workflows download the file at a fixed courses commit, and that a courses change reaches the build only when the commit number is raised in both
  → verify: the section no longer says "without review" or "from the courses' `main`"
  Result: `grep -nE "without review|courses. .main" kamma/tech.md` exit 1 (no match).
- [x] `.github/workflows/generate_documents.yaml`: spec items 1, 2, 3, 5 and 6
  → verify: the file parses and has the expected `branches`, `tags` and `paths`; `gh release view --json tagName -q .tagName` prints the release that `gh release list` marks as latest
  Result: parses, `branches: [main]`, `tags: ['artifacts-*']`, 9 paths; `gh release view` and the `Latest` row of `gh release list` are both `artifacts-04.12.2026_00-27-42`.
- [x] `.github/workflows/deploy_site.yaml`: spec items 4, 5 and 6
  → verify: the file parses; `grep -rhoE "dpd-pali-courses/[0-9a-f]{40}" .github | sort | uniq -c` prints one line with count 2
  Result: parses; `2 dpd-pali-courses/94fbacdc61a21e31531d108bfee5331c6c4211ea`.
- [x] `.github/workflows/regen_patimokkha.yaml`: delete the "Fetch printer.py" step, `git checkout -- tools/printer.py` and its comment
  → verify: `grep -rn "printer.py" .github` prints nothing
  Result: `grep -rn "printer.py" .github` printed nothing (exit 1).
- [x] Phase check: `git diff --stat` shows only these four files; `README.md` (paragraph on `tools/clean_markup.py`) is still correct as written
  Result: 4 files, 18 insertions, 21 deletions; the README paragraph on `tools/clean_markup.py` is still correct, unchanged.

## Phase 2 — rehearse the GitHub steps locally — *Fast*

Copy the tracked files, as they are in the working tree, to two new folders in the session scratch folder. There, `../../dpd-pali-courses` must not exist, as on GitHub. Take each command from the changed workflow files. Skip system installs, uploads, `gh-pages`, commits and pushes. Work in both folders at the same time.

- [x] Folder 1, site and PDFs: the `clean_markup.py` download, `uv sync --frozen`, `scripts/web_preprocessing.sh`, the strict build, then `scripts/generate_pdfs.py`
  → verify: each command exits 0, and `output/pdf/` has `bhikkhu-patimokkha.pdf`, `sbs-per-analysis.pdf` and `suttas.pdf`, none of them empty
  Result: all commands exit 0; `bhikkhu-patimokkha.pdf` 2040503 B, `sbs-per-analysis.pdf` 1229978 B, `suttas.pdf` 2381587 B.
- [x] Folder 2, Pātimokkha: `uv sync --frozen`, page generation, table fix, `uv run pytest tests/test_patimokkha_generation.py -q`
  → verify: each command exits 0, and `diff -r` between this folder's `docs/6-pali-class/bhikkhu-patimokkha` and the repo's shows nothing
  Result: all commands exit 0; 30 tests passed; `diff -r` exit 0, no output.
- [x] Show that strict mode can fail: in folder 1 only, add a link to a page that does not exist, then run only the build command
  → verify: the build exits with an error that names the link
  Result: exit 1, "Doc file 'index.md' contains a link 'rehearsal-missing-page.md', but the target is not found".
- [x] Phase check: `git status --short` in the repo shows only the Phase 1 files, this thread and the three untracked items that were there before (`kamma/draft/project-organization-audit.md`, `kamma/draft/sandhi-comp-parts-marking.md`, `kamma/threads/20261222_sheet_comments/`)
  Result: 4 modified Phase 1 files, this thread and the three earlier untracked items only.

## Phase 3 — commit and push, after `/kamma:3-review`, in `/kamma:4-finalize` — *Fast*

The push results are recorded in `kamma/draft/project-organization-audit.md`, step 2, so that the archived plan does not change after the commit.

- [ ] Ask the owner, then commit on `main`
  → verify: the commit has only the three workflows, `kamma/tech.md` and this thread's files
- [ ] Ask the owner, then push the commit to a temporary GitHub branch: `git push origin main:refs/heads/test-no-pdf-run`. The commit changes a file on the PDF path list, so only the branch limit can stop the build
  → verify: after 2 minutes `gh run list --branch test-no-pdf-run` is empty; then delete that remote branch
- [ ] Ask the owner, then push `main`. This deploys the site, replaces the three PDFs in the public release, and also sends the unpushed commit `1fcedd65` (#24)
  → verify: both runs pass, the three PDFs in the latest release have a new date, and the site opens
- [ ] In `kamma/draft/project-organization-audit.md`, add a status line to step 2 like the one in step 1, with a note to check the tag trigger at the next release
  → verify: the status line is there, and the original finding is unchanged
