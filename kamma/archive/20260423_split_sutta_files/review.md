## Thread
- **ID:** 20260423_split_sutta_files
- **Objective:** Split three large sutta compilation files into individual sutta pages and convert originals to indices.

## Files Changed
- `docs/6-pali-class/suttas/khandha-samyutta-sn-22.md` — converted to index
- `docs/6-pali-class/suttas/sacca-samyutta-sn-56.md` — converted to index
- `docs/6-pali-class/suttas/salayatana-samyutta-sn-35.md` — converted to index
- `docs/6-pali-class/suttas/sn-22/*.md` — new individual sutta files
- `docs/6-pali-class/suttas/sn-35/*.md` — new individual sutta files
- `docs/6-pali-class/suttas/sn-56/*.md` — new individual sutta files
- `scripts/split_sutta_files.py` — script used for splitting (updated during review)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `docs/6-pali-class/suttas/*.md` | Instructions and example table were missing from index files. | Data loss. Spec required keeping them. | Fixed script logic to preserve preamble content after links. |
| 2 | minor | `docs/6-pali-class/suttas/sn-*/*.md` | Back link text format was slightly off (`Sn` vs `SN`). | Deviation from plan. | Added `get_samyutta_title` helper to the script. |
| 3 | enhancement| `docs/6-pali-class/suttas/sn-*/*.md` | Navigation links (Prev / Home / Feedback / Next) were missing. | User requested standard navigation at the bottom of pages. | Updated script to generate sequential navigation based on sutta order. |

## Fixes Applied
- Updated `scripts/split_sutta_files.py` to correctly preserve the entire preamble (including instructions and example tables) and use properly formatted samyutta titles for back links.
- Implemented sequential navigation links at the bottom of each sutta page.
- Restored original files from git and re-ran the fixed split script.

## Test Evidence
- `uv run mkdocs build` → SUCCESS
- Manual verification of index files → Instructions and links present.
- Manual verification of individual files → H1, back link, original H2, and navigation links present.

## Verdict
PASSED
- Review date: 2026-04-24
- Reviewer: Gemini CLI
