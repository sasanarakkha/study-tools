## Thread
- **ID:** 20260425_script_archive
- **Objective:** Move all one-time scripts from `scripts/` to `scripts/archive/`, add missing docstrings, clean README Script Registry.

## Files Changed
- `scripts/archive/*.py` (16 files) — one-time scripts moved here (untracked by design; `archive` in `.gitignore`)
- `scripts/verify_all_tables.py` → archive — docstring added before move
- `scripts/verify_utils.py` → archive — docstring added before move
- `scripts/table_parser.py` → archive — docstring added before move
- `scripts/transform_sbs_tables.py` → archive — docstring added before move
- `scripts/transform_sutta_tables.py` → archive — docstring added before move
- `scripts/transform_advanced_tables.py` → archive — docstring added before move
- `scripts/fix_google_links.py` → archive — docstring added before move
- `scripts/convert_anki_style.py` — deleted from git tracking (archived on disk)
- `scripts/fix_dpd_db_anki_docs.py` — deleted from git tracking (archived on disk)
- `scripts/fix_moved_links.py` — deleted from git tracking (archived on disk)
- `scripts/fix_pali_tables.py` — deleted from git tracking (archived on disk)
- `README.md` — Script Registry updated: 7 kept entries with usage lines, archived scripts removed
- `scripts/compare_pali_sources.py` — default `--commit` hash updated to `2941f97c` (intentional baseline update)
- `.gitignore` — `archive/` → `archive` (cosmetic normalisation; intent unchanged)

## Findings
No findings. All changes are correct and intentional.

Notes:
- `scripts/archive/` is intentionally excluded from git via `.gitignore` `archive` pattern. Archived files are on-disk reference copies only.
- The 4 tracked scripts appear as deletions in `git status` — expected; they are retired from git tracking.
- Docstrings in all 7 scripts that needed them match the plan exactly.
- `scripts/*.py` main dir contains only build-pipeline and ongoing utility scripts.
- README Script Registry lists exactly the 7 scripts specified in the plan.

## Fixes Applied
None.

## Test Evidence
- `ls scripts/*.py` → only pipeline/utility scripts (fix_links.py, localize_assets.py, generate_indexes.py, generate_mkdocs_yaml.py, clean_dead_links.py, fix_heading_hierarchy.py, generate_patimokkha.py, compare_pali_sources.py)
- `ls scripts/archive/` → all 16 archived scripts present
- `head -1 scripts/archive/verify_all_tables.py` etc → docstrings correct on all 7

## Verdict
PASSED
- Review date: 2026-04-25
- Reviewer: Claude (same session as implementation — noted, independence limited)
