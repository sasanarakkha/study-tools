# Plan: Archive One-Time Scripts

## Architecture Decisions

- **git mv over cp+rm:** `git mv` preserves rename history. For untracked files, stage with `git add` first so git knows about them before moving.
- **Descriptions before moves:** Edit the file in-place first, then `git mv`. This keeps the description in the archive copy without needing an extra commit.
- **One phase per concern:** Phase 1 = descriptions, Phase 2 = moves, Phase 3 = README cleanup. Each is independently verifiable.
- **No abstraction:** Each `git mv` command is written out explicitly. No helper script.

---

## Phase 1: Add Missing Descriptions

For each script below, open the file and insert a `"""one-sentence description."""` as the **first line** (before any imports). The exact text to use is specified.

- [x] `scripts/verify_all_tables.py`
  - Insert as line 1: `"""Compare transformed Pāḷi grammar tables against a Git baseline to verify zero data loss."""`
  - → verify: `head -1 scripts/verify_all_tables.py` prints the docstring

- [x] `scripts/verify_utils.py`
  - Insert as line 1: `"""Shared utilities for counting content cells and translations in Pāḷi grammar table Markdown files."""`
  - → verify: `head -1 scripts/verify_utils.py` prints the docstring

- [x] `scripts/table_parser.py`
  - Insert as line 1: `"""Shared utility functions for extracting and inspecting Pāḷi grammar table blocks from Markdown source."""`
  - → verify: `head -1 scripts/table_parser.py` prints the docstring

- [x] `scripts/transform_sbs_tables.py`
  - Insert as line 1: `"""One-time migration: restructure SBS per-analysis grammar tables to move sentences and translations outside the table."""`
  - → verify: `head -1 scripts/transform_sbs_tables.py` prints the docstring

- [x] `scripts/transform_sutta_tables.py`
  - Insert as line 1: `"""One-time migration: restructure sutta grammar tables to move sentences and translations outside the table."""`
  - → verify: `head -1 scripts/transform_sutta_tables.py` prints the docstring

- [x] `scripts/transform_advanced_tables.py`
  - Insert as line 1: `"""One-time migration: restructure advanced Pāḷi class grammar tables to move sentences and translations outside the table."""`
  - → verify: `head -1 scripts/transform_advanced_tables.py` prints the docstring

- [x] `scripts/fix_google_links.py`
  - Insert as line 1: `"""One-time fix: remove inline Google Docs URLs from sbs-per-ex.md link targets."""`
  - → verify: `head -1 scripts/fix_google_links.py` prints the docstring

- [x] **Phase 1 verification:** Run `head -1 scripts/verify_all_tables.py scripts/verify_utils.py scripts/table_parser.py scripts/transform_sbs_tables.py scripts/transform_sutta_tables.py scripts/transform_advanced_tables.py scripts/fix_google_links.py` — all 7 lines should be docstrings.

---

## Phase 2: Move Scripts to Archive

The untracked scripts must be staged first (`git add`) so `git mv` can operate on them. The already-tracked scripts can be moved directly.

**Step 2.1 — [x] Stage the untracked scripts:**

```
git add scripts/add_table_headers.py
git add scripts/audit_pali_tables.py
git add scripts/find_external_links.py
git add scripts/fix_google_links.py
git add scripts/split_sutta_files.py
git add scripts/table_parser.py
git add scripts/transform_advanced_tables.py
git add scripts/transform_sbs_tables.py
git add scripts/transform_sutta_tables.py
git add scripts/update_sbs_navigation.py
git add scripts/verify_all_tables.py
git add scripts/verify_utils.py
```

→ verify: `git status` shows these 12 files as "new file" (A) in staging area.

**Step 2.2 — [x] Move all 16 scripts using git mv:**

```
git mv scripts/fix_pali_tables.py       scripts/archive/fix_pali_tables.py
git mv scripts/add_table_headers.py     scripts/archive/add_table_headers.py
git mv scripts/update_sbs_navigation.py scripts/archive/update_sbs_navigation.py
git mv scripts/find_external_links.py   scripts/archive/find_external_links.py
git mv scripts/verify_all_tables.py     scripts/archive/verify_all_tables.py
git mv scripts/verify_utils.py          scripts/archive/verify_utils.py
git mv scripts/table_parser.py          scripts/archive/table_parser.py
git mv scripts/audit_pali_tables.py     scripts/archive/audit_pali_tables.py
git mv scripts/fix_dpd_db_anki_docs.py  scripts/archive/fix_dpd_db_anki_docs.py
git mv scripts/convert_anki_style.py    scripts/archive/convert_anki_style.py
git mv scripts/transform_sbs_tables.py  scripts/archive/transform_sbs_tables.py
git mv scripts/transform_sutta_tables.py scripts/archive/transform_sutta_tables.py
git mv scripts/transform_advanced_tables.py scripts/archive/transform_advanced_tables.py
git mv scripts/split_sutta_files.py     scripts/archive/split_sutta_files.py
git mv scripts/fix_google_links.py      scripts/archive/fix_google_links.py
git mv scripts/fix_moved_links.py       scripts/archive/fix_moved_links.py
```

→ verify: `git status` shows 16 renames (R `scripts/X` → `scripts/archive/X`). `ls scripts/archive/` lists all 16 files. `ls scripts/*.py` does NOT list any of the archived scripts.

---

## Phase 3: Update README Script Registry

File: `README.md`, section `### Script Registry` (lines 40–64).

**Goal:** Registry should list only scripts a developer would invoke directly. Internal build-pipeline components called by `web_preprocessing.sh` do not need individual entries.

**[x] Replace the entire Script Registry section** with this content:

```markdown
### Script Registry

These scripts are used for content generation, maintenance, and data integrity:

- `scripts/web_preprocessing.sh`: Main entry point for site generation prep — runs localization, link repair, heading normalization, and index generation.
  - Usage: `bash scripts/web_preprocessing.sh`
- `scripts/compare_pali_sources.py`: Identifies data loss between current Markdown files and a past Git commit.
  - Usage: `uv run scripts/compare_pali_sources.py --commit <hash> --dir <path>`
- `scripts/generate_patimokkha.py`: Generates word-by-word Pāṭimokkha analysis pages from an Excel spreadsheet.
  - Usage: `uv run scripts/generate_patimokkha.py`
- `scripts/download_patimokkha.sh`: Downloads the Pātimokkha Word by Word spreadsheet from Google Sheets.
  - Usage: `bash scripts/download_patimokkha.sh`
- `scripts/upload.sh`: Creates a new GitHub release and uploads assets from `temp-push/`.
  - Usage: `bash scripts/upload.sh`
- `scripts/upload_asset.sh`: Uploads a single specific asset to the latest draft release.
  - Usage: `bash scripts/upload_asset.sh`
- `scripts/resume_upload.sh`: Resumes an interrupted GitHub release upload.
  - Usage: `bash scripts/resume_upload.sh`
```

→ verify:
- `grep -n "fix_pali_tables\|add_table_headers\|transform_\|verify_all_tables\|update_sbs_navigation\|table_parser\|audit_pali_tables\|fix_links\|generate_indexes" README.md` returns no matches.
- `grep -n "web_preprocessing\|compare_pali\|generate_patimokkha\|download_patimokkha\|upload" README.md` shows the 7 kept entries.

---

## Phase 4: Final Verification

- [x] Run `bash scripts/web_preprocessing.sh` — should complete without errors.
  → verify: script exits 0, no "ModuleNotFoundError" or "No such file" errors.

- [x] Run `git status` — check that staged changes look correct (16 renames, README modified).
  → verify: no unexpected deletions; all moves appear as R (renamed).

- [x] Run `ls scripts/*.py` — confirm only build pipeline and utility scripts remain.
  → verify: output contains `fix_links.py`, `localize_assets.py`, `generate_indexes.py`, `generate_mkdocs_yaml.py`, `clean_dead_links.py`, `fix_heading_hierarchy.py`, `generate_patimokkha.py`, `compare_pali_sources.py` — and nothing from the archived list.
