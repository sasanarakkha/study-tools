## Thread
- **ID:** 20261227_workflow_triggers
- **Objective:** Correct the workflow triggers, the release choice and the source of `tools/printer.py` and `tools/clean_markup.py`.

## Files Changed
- `.github/workflows/generate_documents.yaml` — branch and tag limits, longer path list, latest published release, fixed courses commit, no printer.py download
- `.github/workflows/deploy_site.yaml` — longer path list, `--strict`, fixed courses commit, no printer.py download
- `.github/workflows/regen_patimokkha.yaml` — printer.py download and restore removed
- `kamma/tech.md` — the fixed commit is explained

## Findings
No blocking or major findings. All 7 items of "What it should do" are met against the files.

| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor (path list older than this thread; spec item 2 is met as written) | `.github/workflows/generate_documents.yaml` paths | `docs/2-sbs-book.md` is an input of `sbs-per-analysis.pdf` but is not listed: `sbs-per-analysis.md` links `../2-sbs-book.md` and `get_markdown_files()` includes every linked page | A change to that page alone does not rebuild the PDF | Decision 2026-12-27: leave it as it is |

CodeRabbit raised 2 questions, both refuted: `tools/printer.py` is a regular tracked file, and `scripts/upload.sh` makes drafts, never prereleases (26 releases, 0 prereleases, 1 draft).

## Fixes Applied
- None

## Test Evidence
Scratch copies of the tracked working-tree files; `../../dpd-pali-courses` did not resolve.
- `clean_markup.py` download from the fixed commit → exit 0; same content as the local link target
- `uv sync --frozen`, `scripts/web_preprocessing.sh`, `uv run mkdocs build --strict`, `scripts/generate_pdfs.py` (all three PDFs, on macOS) → all exit 0; 2040503 / 1229978 / 2381587 B
- Preprocessing changed no tracked file under `docs/` or `mkdocs.yaml`, so these PDFs match the CI input
- Added broken link, strict build → exit 1, names the link
- Pātimokkha: sync, generation, table fix, `pytest tests/test_patimokkha_generation.py -q` → exit 0, 30 passed; pages equal the repo's
- Same with one TSV cell edited and a local bare remote that had moved: commit, `git status` clean, `git pull --rebase` and push → exit 0
- Workflow YAML parses; `gh release view --json tagName -q .tagName` → `artifacts-04.12.2026_00-27-42`, not draft, not prerelease
- `gh run list`: the tag pushes of 2026-07-11 and 2026-12-04 each started a successful PDF run
- GitHub docs (github/docs source): with `branches` and `tags` both set, either may match; `paths` is not evaluated for tag pushes; a branch push needs branch and path to match, so other branches, new ones included, start no run
- CodeRabbit on a scratch repo with only the four changed files → completed, 2 findings (above)

## Not Verified
- No run on GitHub: the new filters, the Ubuntu system packages, the upload step and `regen_patimokkha.yaml`
- The tag trigger with the branch limit is confirmed only from the docs; check at the next release
- Local `gh` was tested, not the runner's version
- The spec has no request line beyond R1 (audit step 2); its post-push checks are Phase 3, still open

## Verdict
PASSED
- Review date: 2026-12-27
- Reviewer: independent subagent, model: claude-sonnet-5-6
- Independence: full (separate context)
