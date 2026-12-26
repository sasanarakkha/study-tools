# Spec: Image Rename, SBS Study Restoration, and Asset Verification

## Overview

Images in `docs/assets/images/` have non-intuitive names (date-stamps, hashes,
GitHub identifiers). A "Recommended ways of studying" section was lost from the
SBS Pāḷi-English Vocab page (commit `ead338f`) and must be restored. Two pages
embed images as raw HTML `<img>` tags which MkDocs cannot path-rewrite, causing
404 errors in production.

## What it should do

### One-time migration script: `scripts/migrate_images.py`

Runs once. Not added to `web_preprocessing.sh`.

1. **Rename 17 images** using `git mv` — see renaming map below.
2. **Update all markdown references** in `docs/**/*.md` to use new filenames.
3. **Convert raw HTML img tags** — Replace every `<p><img .../>` and bare
   `<img .../>` in `docs/**/*.md` with markdown `![alt](path)` syntax, and
   convert surrounding `<ul>/<li>/<p>` HTML to plain markdown where present.
   Required by CLAUDE.md and fixes active 404s in `5-dhp/study-ways.md`.
4. **Move 15 orphaned images** to `archive/images/` — the 13 un-traceable `gh-*` images plus
   `dpd_sbs_dark.png` and `dpd_sbs_light.png`, which have no markdown
   reference. Kept for potential future use.

### Content restoration (manual, before running migration)

5. **Create `docs/5-anki/1-sbs/study-ways.md`** — Restore the full "Recommended
   ways of studying" section from the original `sbs-pali-english-vocab.md`: both
   study methods, with 3 screenshots. Use new image names from the renaming map.
   Use pure markdown (no HTML tags). Add `[Back to this deck](1-sbs-vocab.md)`.
6. **Update `docs/5-anki/1-sbs/1-sbs-vocab.md`** — Change the link
   `[Recommended ways of studying this deck](../5-dhp/study-ways.md)` to point
   to `(study-ways.md)` (local).

### Permanent verification script: `scripts/verify_assets.py`

Added to `web_preprocessing.sh`. Runs every build.

7. Scan all `.md` files under `docs/`. Extract every image reference (markdown
   `![]()` syntax only — no HTML tags should remain after migration). Resolve
   each path relative to the `.md` file location. Confirm the file exists on
   disk. Exit 1 on any broken link. No cleanup, no renaming, no orphan checks.

## Image Renaming Map

| Old name | New name | Referenced in |
|---|---|---|
| `2022-04-17-20-04.png` | `anki-browse-dhp-deck.png` | `5-dhp/study-ways.md` |
| `2022-04-19-15-03.png` | `anki-browse-dhp-vagga.png` | `5-dhp/study-ways.md` |
| `2024-01-01-15-10.png` | `anki-browse-outdated-cards.png` | `10-dps/ru-test.md` |
| `2024-10-25-16-36.png` | `anki-import-field-mapping-native.png` | `9-native.md` |
| `2024-10-25-16-38.png` | `anki-import-overview-new-notes.png` | `9-native.md` |
| `2024-10-25-16-40.png` | `anki-browse-extra-notes-delete.png` | `9-native.md` |
| `2024-10-26-12-11.png` | `anki-custom-study-create.png` | `2-patimokkha/custom-study.md` |
| `2024-10-26-12-12.png` | `anki-custom-study-options.png` | `2-patimokkha/custom-study.md` |
| `2024-10-26-12-12-1.png` | `anki-custom-study-search-filter.png` | `2-patimokkha/custom-study.md` |
| `2024-12-03-18-33.png` | `anki-browse-test-filter.png` | `other/test.md` |
| `asset-7a09c7f7.png` | `anki-ru-pali-import-settings.png` | `10-dps/1-ru-pali-vocab.md` |
| `asset-61687980.png` | `anki-ru-pali-csv-import.png` | `10-dps/1-ru-pali-vocab.md` |
| `cloumn-for-your-native-language.png` | `anki-import-file-dialog.png` | `9-native.md` |
| `additions.png` | `dpd-sbs-additions.png` | `4-dictionaries/sbs-pali-dictionary.md` |
| `gh-e976350e79.png` | `anki-browse-sbs-vocab-deck.png` | `1-sbs/study-ways.md` (new) |
| `gh-48a4c95587.png` | `anki-browse-sbs-chant-tags.png` | `1-sbs/study-ways.md` (new) |
| `gh-52849fb72d.png` | `anki-browse-sbs-chant-selected.png` | `1-sbs/study-ways.md` (new) |

Images to move to `archive/images/` (orphaned, no markdown reference):
`gh-050557d294`, `gh-1479678aef`, `gh-480af08e5a`, `gh-5c58acf41d`,
`gh-5e369ffd50`, `gh-7be6a4c41f`, `gh-7fda63aca1`, `gh-80da8fc1d0`,
`gh-ad61ef3180`, `gh-b263566c3e`, `gh-c1a2792747`, `gh-c6926c0417`,
`gh-f190a1b637`, `dpd_sbs_dark.png`, `dpd_sbs_light.png`

## Constraints

- `migrate_images.py` uses `git mv` for renames and moves (preserves history).
- `verify_assets.py` is read-only — no modifications, no side effects.
- Script output style: `pr.green` / `pr.yes` / `pr.no` / `pr.warning`.
- No raw HTML `<img>` tags in any `.md` file after migration.
- `anki/` subfolder images already well-named — not touched.

## How we'll know it's done

- `uv run python scripts/verify_assets.py` exits 0
- `bash scripts/web_preprocessing.sh` completes without error
- No 404s for image paths in `mkdocs serve`
- `grep -r "<img" docs/` returns nothing
- `docs/5-anki/1-sbs/study-ways.md` exists with both study methods
- `1-sbs-vocab.md` links to local `study-ways.md`
- 15 orphaned images moved to `archive/images/`

## What's not included

- Renaming `anki/` subfolder images
- Any changes outside `docs/`, `scripts/`, and `archive/`
