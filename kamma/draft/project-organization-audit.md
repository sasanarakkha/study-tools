# Draft: project organization audit and fix plan

**Created:** 2026-12-25 · **Audited commit:** `ae96d99b` · **Run with:** one kamma thread per step (`/kamma:1-plan`), or `/kamma:quick` for steps 1 to 4 · **Related issues:** #26 (step 4), #21 (step 6), #19, #22, #23, #24 (step 7)

Scope: how the repo is organized and maintained. Pāḷi content, single audit findings and the DPD/Anki export steps were not checked. Nothing below is implemented yet.

## State at the audit

Working well, so do not "fix" these:

- `mkdocs build --strict` gives no warnings, and `web_preprocessing.sh` changes nothing in the committed sources.
- All 302 tests pass (212 in tracked files, 90 in the 4 local-only files). Ruff and pyright are clean.
- `scripts/verify_key.py` reports 0 findings.
- Every repo path named in `AGENTS.md`, `README.md`, `kamma/tech.md` and `kamma/edits/guide.md` exists.

## Order and dependencies

1. Save hidden work in Git. Do this first: it is the only step that protects against data loss.
2. Correct the workflow triggers and pin the shared code.
3. Make releases stop on missing files, and repair the dead downloads.
4. Rewrite the maintenance guide (#26). After step 3, because it describes the release scripts.
5. Add automatic checks. After steps 1 and 2.
6. Close finished threads.
7. Work through the open audits.
8. Small cleanups, at any time.
9. Fix the black boxes in the PDFs. Independent of the other steps; do it next, because readers see them now.

## Step 1: save hidden work in Git

**Status: complete (2026-12-26).** Commits `e6e55051`, `32401683`, `9a45db09`; thread `kamma/archive/20261226_save_hidden_work/`. A fresh clone has the `CLAUDE.md` link and all 16 test files. The `/Users/<name>/` paths were left as they are, as decided in that thread's spec. The text below is the original finding.

**Problem.** `.gitignore` hides 108 files that exist only on the owner's Mac:

- `tests/` hides `test_dpd_example_rule.py`, `test_epub_apply.py`, `test_epub_check.py` and `test_sbs_sync_preexisting.py`.
- `archive` matches a folder of that name at any depth. It hides all 83 files in `kamma/archive/` and 20 of the 23 scripts in `scripts/archive/`; 15 of those scripts have no commit under `scripts/` or `scripts/archive/`.
- `ClAUDE.md` (typo) still matches `CLAUDE.md` on macOS, so a new clone has no `CLAUDE.md` link.

**Fix.**

1. In `.gitignore`: delete the `tests/` line and its comment, delete `ClAUDE.md`, and change `archive` to `/archive/` (the root image folder stays ignored).
2. Run `git status --short -uall`. Expected: the 108 files above, plus drafts and threads that are not committed yet.
3. Privacy check before staging, because the repo is **public**:
   - No keys, tokens or email addresses were found in the 107 files of the three folders (pattern search only).
   - 19 of them contain home-folder paths (`/Users/<name>/`). Replace these with `~/`, except where a script needs the path to run.
   - 9 contain Google Docs or Drive links. The owner checks that these may be public: `kamma/archive/20260413_patimokkha-gen/` (plan, spec), `20260423_pali_table_restructure/handoff.md`, `20260423_format_pali_class/draft_future_plan.md`, `20261224_clean_markdown/` (plan, spec), and `scripts/archive/` (`find_external_links.py`, `split_sutta_files.py`, `update_sbs_navigation.py`).
4. In `AGENTS.md`, delete the rule "New tests are ignored by git". No other guide links to it.
5. Commit in three parts: tests, archived scripts, archived threads.

**Options for `kamma/archive/`.** (a) Commit it all after the privacy check: recommended, because `tech.md` and the drafts refer to it. (b) Keep only `kamma/archive/` ignored (add `/kamma/archive/`) and back it up elsewhere.

**Check.** `git check-ignore tests/x.py scripts/archive/x.py CLAUDE.md` prints nothing. A fresh clone contains `CLAUDE.md` and all 16 test files.

## Step 2: workflow triggers and shared code

**Status: complete (2026-12-27).** Commit `9c176723`; thread `kamma/archive/20261227_workflow_triggers/`. A push of the commit to the temporary branch `test-no-pdf-run` started no run; the branch was then deleted. The push to `main` ran `deploy_site.yaml` and `generate_documents.yaml`, both successfully, the three PDFs in release `artifacts-04.12.2026_00-27-42` got a new date (2026-12-26 17:05 UTC), and the site returned 200. Still to check at the next release: the tag push starts the PDF build. The text below is the original finding.

**Problems.**

- `generate_documents.yaml` has no branch limit. A push to any branch that touches `docs/6-pali-class/` replaces the PDFs in the public release.
- `deploy_site.yaml` ignores changes in `tools/`, `scripts/`, `pyproject.toml` and `uv.lock`, although the site is built from them. No past stale site was found; this is a gap, not an incident.
- The PDF workflow does not run when `scripts/generate_pdfs.py`, `tools/` or the PDF styles in `identity/` change.
- `gh release list --limit 1` can pick an unpublished draft, so PDFs may go to the wrong release.
- All three workflows replace the tracked `tools/printer.py` with a different version from `dpd-db-sbs`. This is a leftover from when the file was a symlink. The tracked file has every method the other one has.
- `clean_markup.py` is downloaded from the courses' `main`, so an unreviewed change there reaches the live site.

**Fix.**

1. `generate_documents.yaml`: under `push` add `branches: [main]` **and** `tags: ['artifacts-*']`. Never add the branch line alone: publishing a release pushes its tag, and that tag push is what builds the PDFs for the new release (seen on 2026-07-11 and 2026-12-04). GitHub ignores `paths` for tag pushes.
2. Same file, `paths`: add `scripts/generate_pdfs.py`, `tools/**`, `identity/sbs-pdf*.css`, `identity/fonts/**`, `pyproject.toml`, `uv.lock` and the workflow file itself.
3. Same file, upload step: get the tag with `gh release view --json tagName -q .tagName`. It returns the published "latest" release, which is the one the site links to.
4. `deploy_site.yaml`, `paths`: add `tools/**`, `scripts/**`, `pyproject.toml`, `uv.lock`. Change the build line to `uv run mkdocs build --strict`.
5. All three workflows: delete the "Fetch printer.py" step. In `regen_patimokkha.yaml` also delete `git checkout -- tools/printer.py` and its comment.
6. `deploy_site.yaml` and `generate_documents.yaml`: in the `clean_markup.py` URL replace `main` with commit `94fbacdc61a21e31531d108bfee5331c6c4211ea`. That version is identical to the current local file.
7. Update "Clean markup conventions" in `kamma/tech.md`: a courses change now reaches the build only when this commit number is raised in both workflows.

**Check.** Push to `main`: both workflows pass, and the three PDFs in the latest release get a new date. Push a test branch that touches `docs/6-pali-class/`: no PDF run starts. At the next release, confirm that the tag push starts the PDF build.

## Step 3: releases and dead downloads

**Problems.**

- `scripts/upload.sh` skips missing files and still prints "Successfully created". The site links to the latest release, so each skipped file becomes a dead download.
- Four downloads return 404. In `docs/5-anki/other/reading-common-pali-phrases.md`: the `.ods`, `.apkg` and `.csv` files. In `docs/5-anki/other/sbs-anumodana.md`: the `.apkg` file.
- For about 5 minutes after each release, the three PDF links are dead, until the workflow has uploaded the PDFs.
- `scripts/generate_docx.py` calls `pr.warning`, which does not exist, so it crashes when Pandoc is missing instead of downloading it.

**Fix.**

1. The stash "dry-run-decks" (2026-11-09) already adds a `DRY_RUN` mode with a missing-file check to `upload.sh` and `upload_asset.sh`, and it applies cleanly. Ask the owner, then run `git stash apply` on it. Do not drop it until the change is committed. dpd-db's `update_decks.sh` has no `--dry-run` option yet, so that side is unfinished.
2. In `upload.sh`, move the missing-file check out of the dry-run block so that it always runs, before `gh release create`. If a file is missing, list all missing files and exit 1.
3. Add `set -e` to `upload.sh`, so that a failed release or upload stops the script.
4. Point three links to the last release that has the files (all three return 200): `https://github.com/sasanarakkha/study-tools/releases/download/artifacts-12.04.2023_03-10-19/<file>`.
5. The `.ods` file is in none of the 26 releases. Ask the owner for the file. Do not delete the sentence without the owner's approval (data preservation rule).
6. In `generate_docx.py` use `pr.amber` and remove the `type: ignore` comment.
7. Optional: let `upload.sh` also attach `output/pdf/*.pdf` to the draft. This closes the 5-minute gap, and the workflow replaces them with fresh ones.

**Check.** Rename one file in `temp-push/`: `DRY_RUN=1 bash scripts/upload.sh` and the normal run must both exit 1 and name that file, with no release created. Rename it back. All four links return 200, or the `.ods` decision is written down.

## Step 4: maintenance guide (#26)

**Problem.** `what_to_do.md` describes an old process. Its 4 `dpd-db-sbs` script links and 4 old site page links return 404, and it still uses the frozen Google Sheet. The real process is not written down in this repo.

**Fix.**

1. Add a section "Monthly update" to `README.md`. Base it on the source, not on the old text: `scripts/bash/update_decks.sh` and `move_decks.sh` in dpd-db, then `upload.sh` here. Outline:
   1. Commit any changes to the Pātimokkha TSV.
   2. Run `update_decks.sh` in dpd-db. It exports the CSVs, updates the Anki collection, saves the decks to `temp-push/` and offers to call `upload.sh`.
   3. Check the draft release on GitHub and publish it.
   4. Wait for the PDF workflow, then test one deck link and one PDF link.
   5. Share the decks on AnkiWeb (the owner confirms whether this is still done).
2. The second half of `what_to_do.md` ("plans on pali projects") holds open ideas. The owner marks what is still wanted; move that into GitHub issues, then remove the file.
3. Correct the README script list: `upload_asset.sh` needs a file name and uploads to the latest release, not only to a draft; `web_preprocessing.sh` no longer localizes assets; add `scripts/cl/sbs-build-website`.
4. Correct `kamma/tech.md`: remove "localize assets" from Build Workflow, and remove or correct `use_directory_urls: false`. `mkdocs.yaml` does not set it, and the old `.html` addresses tested return 404.
5. Remove double descriptions. README: what a script does and how to run it. `tech.md`: reasons, limits and design.

**Check.** The owner follows the new section for one real update without other help.

## Step 5: automatic checks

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

## Step 6: finished threads and stashes

- `20260520_pdf_docx_pali_class`: review PASSED. Finalize it.
- `20260619_pdf_docx_improvement_loop`: all cycles are done, but it was never reviewed. Run `/kamma:3-review`, then finalize. After that, ask the owner whether #21 can be closed, since DOCX generation is switched off in the workflow.
- Both produce files for the owner, so the owner must confirm the look of the PDFs before archiving.
- The stash of 2026-06-02 (18 files, mostly the first PDF and DOCX scripts) looks replaced by later commits. Compare it with `HEAD` and ask the owner before dropping it.
- Commit the untracked `kamma/draft/sandhi-comp-parts-marking.md` and `kamma/threads/20261222_sheet_comments/`.

## Step 7: open audits

#19, #22 and #23 wait for the owner to remove rejected rows; #24 also has open findings. The delay is in owner review, not in agent work.

1. Start no new audit until one is finished.
2. Suggested order, shortest first: site (#19), suttas (#23), Pātimokkha (#24), per (#22). Start Pātimokkha changes only after #31, because both edit the same TSV.
3. For each audit, an agent first lists only the `undecided` rows, so the owner decides those and does not reread the full file.

## Step 8: small cleanups

- `temp/pali-english-recitations` (641 MB) is a clean clone with nothing uncommitted. Delete it if the owner no longer uses it.
- `temp/site_nohook` and `temp/site_check` (46 MB each) look like old test builds. Ask first.
- `dpd_operations.log` is 9.4 MB and grows with every script run. Empty it, or limit its size in `printer.py`.
- In `pyproject.toml`, move ruff, pyright, pyrefly, pytest and pre-commit to a `dev` dependency group, and remove the blank lines.
- Three videos in `docs/assets/videos/` (17 MB) are not used by any page. Link them or leave them; do not delete them (data preservation rule).

## Step 9: black boxes in the PDFs

**Status: complete (2026-12-27).** Commit `b8808088`; no thread (quick run). The PDF and site workflows passed, and the `suttas.pdf` built on GitHub has 222 `·` in Inter and no `･`; the owner confirmed the look. `read_source` in `scripts/generate_pdfs.py` replaces `･` with `·`, with a test. Only `suttas.pdf` was affected: `pubbakicca-analysis.md` is in none of the three PDFs. The text below is the original finding.

Found on 2026-12-27, while testing step 2.

**Problem.** The character `･` (U+FF65), as in `√bhū･1`, shows as a black box in the public `suttas.pdf`. The PDF font Inter lacks it, and GitHub has no other font for it. Macs have one, so PDFs made there look right. It is the only character in the `docs/6-pali-class/` sources that the font lacks: 222 times in `mn-107-ganakamoggallanasuttam.md` and 25 times in `pubbakicca-analysis.md`.

**Fix.** In `scripts/generate_pdfs.py`, replace it with `·` (U+00B7) at build time. The font has that dot in all four styles. `docs/` stays unchanged.

**Check.** A test passes. After the push, no black box is left in the `suttas.pdf` built on GitHub; a PDF made on a Mac does not prove this. Check `sbs-per-analysis.pdf` too: a text search of the public file did not find the character, so it may not be affected. The owner confirms the look.

## Rejected ideas

- **Rewriting Git history** to remove about 900 MB of old decks and zips. It breaks every clone and commit link. For new copies use `git clone --filter=blob:none`.
- **Limiting the PDF workflow to `main` only.** It would stop the PDF build for new releases (see step 2).
- **Replacing the symlinks with copies.** It goes against the rule that shared tools live in dpd-pali-courses.

## Decisions for the owner

1. Commit `kamma/archive/` to the public repo? Recommended: yes, after the privacy check.
2. Apply the "dry-run-decks" stash? Recommended: yes.
3. Is there still a copy of `reading-common-pali-phrases.ods`?
4. Which ideas in the second half of `what_to_do.md` are still wanted?
5. Can `temp/pali-english-recitations` be deleted?
6. Is this Mac backed up? If not, do step 1 now.
