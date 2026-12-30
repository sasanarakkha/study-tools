# Draft: releases and maintenance guide

Two steps of the organization audit, not planned yet. Do the releases part first: the guide describes the release scripts.

## releases and dead downloads (organization audit, step 3)

**Created:** 2026-12-27, split from the audit of 2026-12-25 · **Run with:** `/kamma:quick` or `/kamma:1-plan` · **Related issues:** none · **Waits for:** nothing; ready to start · **Source:** full audit with done steps and rejected ideas: `git show 5942543d:kamma/draft/project-organization-audit.md`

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

### Decisions for the owner

1. Apply the "dry-run-decks" stash? Recommended: yes.
2. Is there still a copy of `reading-common-pali-phrases.ods`?

## maintenance guide (organization audit, step 4)

**Created:** 2026-12-27, split from the audit of 2026-12-25 · **Run with:** `/kamma:quick` or `/kamma:1-plan` · **Related issues:** #26 · **Waits for:** step 3 (the releases part above), because it describes the release scripts · **Source:** full audit with done steps and rejected ideas: `git show 5942543d:kamma/draft/project-organization-audit.md`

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

### Decisions for the owner

1. Which ideas in the second half of `what_to_do.md` are still wanted?
2. Are the decks still shared on AnkiWeb?
