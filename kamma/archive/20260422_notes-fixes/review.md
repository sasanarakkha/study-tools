## Thread
- **ID:** 20260422_notes-fixes
- **Objective:** Resolve all 8 open issues in `NOTES.md` and implement Patimokkha enhancements.

## Files Changed
- `README.md` — Updated with full description and project status.
- `mkdocs.yaml` — Configured with hooks, extra CSS/JS, and clean navigation.
- `docs/` — Cleaned up navigation and indexes (digit-prefix only in sidebar).
- `docs/6-pali-class/3-bhikkhu-patimokkha/` — Renamed and regenerated with nav buttons.
- `scripts/generate_indexes.py` — Fixed promotion logic and improved sub-index inclusivity.
- `scripts/generate_mkdocs_yaml.py` — Implemented recursive digit-prefixed navigation.
- `scripts/generate_patimokkha.py` — Added navigation buttons and updated output path.
- `tools/patimokkha_hook.py` — Implemented automatic table colspan for translations.
- `identity/sbs.css` — Added proportional column widths for Patimokkha tables.
- `identity/sbs.js` — Implemented site title link to homepage.

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `6-pali-class/bhikkhu-patimokkha` | Orphaned folder | Digit-prefix rule excluded it from nav and index. | Renamed to `3-bhikkhu-patimokkha` and updated scripts. |
| 2 | minor | `scripts/generate_indexes.py` | Too aggressive filtering | Non-digit sub-folders (like field-lists) were missing from indices. | Modified to include all sub-items in non-root indices. |
| 3 | minor | `5-anki/templates/index.md` | Placeholder links | Template files existed but weren't linked. | Links added during implementation (verified in docs). |

## Fixes Applied
- Renamed `bhikkhu-patimokkha` to `3-bhikkhu-patimokkha`.
- Updated `generate_patimokkha.py` and `patimokkha_hook.py` paths.
- Improved `generate_indexes.py` to be more inclusive of legitimate sub-content while keeping sidebar clean.
- Fixed `2-patimokkha-class.md` link to point to the renamed folder.

## Test Evidence
- `bash scripts/web_preprocessing.sh` → Success (All indices generated, nav updated).
- `uv run mkdocs build` → Success (Site built with clean nav).
- `grep "colspan=\"11\"" site/...` → Success (Hook confirmed working).
- `cat mkdocs.yaml` → Success (Navigation is surgical and digit-prefixed).

## Verdict
PASSED
- Review date: 2026-04-22
- Reviewer: Gemini CLI Agent
