# Draft: maintenance guide

One step of the organization audit, not planned yet.

## maintenance guide (organization audit, step 4)

**Created:** 2026-12-27, split from the audit of 2026-12-25 · **Run with:** `/kamma:quick` or `/kamma:1-plan` · **Related issues:** #26 · **Waits for:** nothing; step 3 (releases) is done · **Source:** full audit with done steps and rejected ideas: `git show 5942543d:kamma/draft/project-organization-audit.md`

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
