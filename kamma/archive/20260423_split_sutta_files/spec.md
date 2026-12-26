# Spec: Split Sutta Files into Individual Pages

## Overview

Three large sutta compilation files in `docs/6-pali-class/suttas/` are too long for comfortable reading. Each contains 15–18 individual sutta analyses as H2 sections, totaling 2,600–4,800 lines each. The task is to split each file into individual sutta pages and convert the originals into lightweight index files.

## Affected Files

| Source file | Suttas | Lines |
|---|---|---|
| `docs/6-pali-class/suttas/khandha-samyutta-sn-22.md` | 17 | 4471 |
| `docs/6-pali-class/suttas/sacca-samyutta-sn-56.md` | 18 | 2676 |
| `docs/6-pali-class/suttas/salayatana-samyutta-sn-35.md` | 15 | 4807 |

Referenced from: `docs/6-pali-class/1-pali-class-adv.md` (these links must remain valid).
NOT listed in `mkdocs.yaml` nav — accessed only via direct links.

## What it should do

### For each of the 3 source files:

1. Create a subfolder named by samyutta number (e.g., `sn-22/`, `sn-56/`, `sn-35/`)
2. Extract each H2 section into its own `.md` file in the subfolder
3. Rewrite the original file as a lightweight index:
   - Keep H1 title
   - Keep instructions text
   - Replace old anchor links with links to individual files in the subfolder

### Individual sutta files:
- Named by sutta number only: e.g., `sn-22-12.md`, `sn-56-1.md`, `sn-35-24.md`
- Content: H1 (sutta name from heading), back link to index, then the original H2 heading + sutta content
- No instructions text (instructions stay in index only)

### Index file structure after split:
- H1 title (kept)
- Instructions text (kept, index only)
- Links list: each link now points to `subfolder/sutta-number.md` instead of `#anchor`
- No H2 sections

## Assumptions & Uncertainties

- Original file URLs must be preserved (per tech.md constraint: "Must preserve existing .html URLs"). This is why source files stay at the same path and become index pages.
- Individual sutta files will be accessed via direct links only (not mkdocs.yaml nav entries).
- The instructions block ("Please make line by line translation...") stays in the index only — not repeated in individual files.

## Constraints

- CRITICAL (from CLAUDE.md): No data loss — all sutta content must be preserved in individual files.
- Original file paths must remain unchanged (become index pages).
- Clean Markdown Sources: no HTML, no special symbols in .md files.
- Use `uv run` for all Python execution.
- Automation First: use a Python script, not manual edits.

## How we'll know it's done

- All 3 index files exist at original paths, contain only title + instructions + links to subfolder files
- All individual sutta files exist with complete content (no data loss)
- Links in index files use relative paths to subfolder files (not `#anchor` style)
- Back links in individual files point correctly to `../[samyutta-file].md`
- `docs/6-pali-class/1-pali-class-adv.md` links still work (same file paths unchanged)
- `uv run mkdocs build` completes without errors

## What's not included

- No changes to mkdocs.yaml navigation
- No changes to the other sutta files (nidana, bojjhanga, satipatthana, etc.)
- No prev/next navigation beyond a simple back link
- No README registration (script is a one-time operation, not a regularly-run tool)
