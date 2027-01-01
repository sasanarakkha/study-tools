# other/github-assets-uploader(sample).sh

Version: 2e54b4fdc1
Kind: archive
Summary: The old sample of the release uploader is deleted; `scripts/upload.sh` has done this work since April 2026.
Approved: 2027-01-01

## What it does

It made a draft release on GitHub with `curl` and uploaded 29 files from the current folder. It is the sample of
`temp-push/github-assets-uploader.sh`, a copy that is not there any more.

Why the owner has no reason to start it by hand:

- `scripts/upload.sh` does the same with `gh`, and better: it takes the list from `tools/for_release.py`, and it creates nothing
  if a file is missing.
- It cannot run today. It reads the release text from `head.md`, which is not in `temp-push/`, and stops there (`set -e`).
- Its own list is old: `ru-common-roots.csv` and `ru-grammar-pali-class-gramm.csv` are missing. Every file that it names is
  also in `tools/for_release.py`, so nothing is lost with it.

## Searches

Each was run on 2027-01-01.

- `git grep -n -F -e 'github-assets-uploader' -- ':!kamma/archive' ':!kamma/threads' ':!kamma/improve'` finds one line:
  `scripts/upload.sh`, `SOURCE_SCRIPT="$ASSET_DIR/github-assets-uploader.sh"`.
- `git grep -n -F -e 'SOURCE_SCRIPT' -- ':!kamma/improve'` finds only that same line: the variable is set and never read.
- `git -C ../../dpd-db grep -n -F -e 'github-assets-uploader'` and the same in `../../dpd-pali-courses` find nothing.
- `README.md`, `.github/workflows/` and `tests/` do not name it. It has no tests.

## Files to delete

- `other/github-assets-uploader(sample).sh` (in the shell always in single quotes, because of the brackets):
  `git rm -q -- 'other/github-assets-uploader(sample).sh'`

## Lines to remove elsewhere

In `scripts/upload.sh`, the unused variable that names the old copy. Old text:

```bash
ASSET_DIR="temp-push"
SOURCE_SCRIPT="$ASSET_DIR/github-assets-uploader.sh"
```

New text:

```bash
ASSET_DIR="temp-push"
```

Then `bash -n scripts/upload.sh` and `uv run pytest tests/test_upload.py -v`. Do not run `scripts/upload.sh` itself: it makes a
release on GitHub.
