# Spec: Archive One-Time Scripts

## Overview

The `scripts/` directory has accumulated one-time transformation and migration scripts alongside the permanent build pipeline and ongoing utility scripts. They are mixed together, which makes it hard to know what is actively used. This thread separates them: adds missing module descriptions, then moves all identified one-time scripts to `scripts/archive/` using `git mv` so the rename is tracked in Git history.

## What It Should Do

1. Add a one-sentence module docstring (as the first line) to any script that is missing one.
2. Use `git mv` to move every one-time script from `scripts/` to `scripts/archive/`.
3. Remove the archived scripts from the Script Registry in `README.md`.
4. Leave the build pipeline and ongoing utility scripts untouched.

## Scripts to Archive (16 total)

| Script | Has description? |
|---|---|
| `fix_pali_tables.py` | ✓ |
| `add_table_headers.py` | ✓ |
| `update_sbs_navigation.py` | ✓ |
| `find_external_links.py` | ✓ |
| `verify_all_tables.py` | needs description |
| `verify_utils.py` | needs description |
| `table_parser.py` | needs description |
| `audit_pali_tables.py` | ✓ |
| `fix_dpd_db_anki_docs.py` | ✓ |
| `convert_anki_style.py` | ✓ |
| `transform_sbs_tables.py` | needs description |
| `transform_sutta_tables.py` | needs description |
| `transform_advanced_tables.py` | needs description |
| `split_sutta_files.py` | ✓ |
| `fix_google_links.py` | needs description |
| `fix_moved_links.py` | ✓ |

## Scripts That Stay in `scripts/`

Build pipeline (called by `web_preprocessing.sh`):
- `web_preprocessing.sh`, `localize_assets.py`, `fix_links.py`, `clean_dead_links.py`, `fix_heading_hierarchy.py`, `generate_indexes.py`, `generate_mkdocs_yaml.py`

Ongoing utility / data generation:
- `compare_pali_sources.py`, `generate_patimokkha.py`, `download_patimokkha.sh`, `upload.sh`, `upload_asset.sh`, `resume_upload.sh`

## Constraints

- **DATA PRESERVATION:** No content is removed, only file locations change.
- **Git tracking:** All moves must use `git mv`, not `cp` + `rm`. Untracked files must be staged with `git add` first so `git mv` can operate on them.
- **No broken imports:** None of the scripts being archived are imported by kept scripts. The `transform_*.py` scripts import `table_parser.py`, but both are being archived together — no issue.
- **`web_preprocessing.sh` is unaffected:** None of the archived scripts are called from it.

## How We'll Know It's Done

- `ls scripts/*.py` shows only build pipeline and ongoing utility scripts.
- `ls scripts/archive/` contains all 16 scripts.
- `git status` shows renames (R) not deletions+additions.
- `bash scripts/web_preprocessing.sh` runs without errors.
- README Script Registry contains no references to archived scripts.

## What's Not Included

- Adding missing scripts to the README (e.g. `upload.sh`, `download_patimokkha.sh`) — out of scope.
- Changes to any `docs/` content — not touched.
- Modifying the kept scripts in any way — descriptions only added to scripts being archived.
