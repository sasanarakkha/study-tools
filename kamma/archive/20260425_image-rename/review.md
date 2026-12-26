## Thread
- **ID:** 20260425_image-rename
- **Objective:** Rename 17 images to intuitive names, restore SBS Pāḷi-English Vocab study section, convert HTML img tags to markdown, archive orphaned images, and add permanent asset verification script.

## Files Changed
- `docs/5-anki/1-sbs/study-ways.md` — Created with restored study methods and new image references
- `docs/5-anki/1-sbs/1-sbs-vocab.md` — Updated link to local `study-ways.md`
- `docs/5-anki/5-dhp/study-ways.md` — Rewritten in pure markdown (removed HTML tags)
- `docs/5-anki/10-dps/1-ru-pali-vocab.md` — Converted HTML img tag to markdown syntax
- `scripts/migrate_images.py` — One-time migration script for image renames and archival
- `scripts/verify_assets.py` — Permanent verification script for all image references
- `scripts/web_preprocessing.sh` — Added `verify_assets.py` to preprocessing pipeline
- `README.md` — Added `verify_assets.py` to script registry
- `docs/assets/images/` — 17 images renamed per mapping, 15 orphaned images archived
- `archive/images/` — Created with 15 orphaned images

## Findings
No findings.

## Fixes Applied
None required.

## Test Evidence
- `uv run python scripts/verify_assets.py` → exits 0, outputs "ok"
- `bash scripts/web_preprocessing.sh` → completes without error, final output "ok"
- `ls archive/images/ | wc -l` → 15 orphaned images archived
- `grep -r "<img" docs/` → no output (no HTML img tags remain)
- `grep -r "2022-04-17-20-04\|asset-7a09c7f7\|additions\.png|gh-e976350e79" docs/ --include="*.md"` → no output (old image names fully replaced)
- Image references in `docs/5-anki/1-sbs/study-ways.md` → correct (anki-browse-sbs-vocab-deck.png, anki-browse-sbs-chant-tags.png, anki-browse-sbs-chant-selected.png)
- Image references in `docs/5-anki/5-dhp/study-ways.md` → correct (anki-browse-dhp-deck.png, anki-browse-dhp-vagga.png)
- Image references in `docs/5-anki/10-dps/1-ru-pali-vocab.md` → correct (anki-ru-pali-import-settings.png, anki-ru-pali-csv-import.png)

## Verdict
PASSED

- Review date: 2026-04-25
- Reviewer: Claude Code (auto-review)
- Notes: All tasks completed per spec. Migration successful with no broken references. Permanent verification script integrated into preprocessing pipeline.
