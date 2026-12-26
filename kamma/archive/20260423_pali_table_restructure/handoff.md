# Handoff: Pāḷi Table Restructure + SBS Navigation — Session 2

## Session Summary

Completed Phase 6 (add missing table headers) + bonus work on SBS per-analysis navigation links.

## Phase 6: Add Missing Table Headers — COMPLETE ✓

### What Was Done
- Created `scripts/add_table_headers.py` to add column headers to all grammar tables
- Applied across 83 files in three directories
- **1801 headers inserted** (plus 300 header corrections)
- All transformations idempotent (re-run produces no changes)

### Key Discovery: 6-Column Sutta Tables
During initial header insertion, found that 4 sutta files had **mismatched headers**:
- Headers: 5 columns (`| Pāli | POS | Grammar | English | Construction |`)
- Dividers & data: 6 columns (includes DPD ID column: `| ID | Pāli | POS | Grammar | English | Construction |`)

**Files affected:**
- `khandha-samyutta-sn-22.md` (118 wrong headers)
- `nidana-samyutta-sn-12.md` (25 wrong headers)
- `sacca-samyutta-sn-56.md` (71 wrong headers)
- `salayatana-samyutta-sn-35.md` (86 wrong headers)

**Solution:** Updated `add_table_headers.py` to:
1. Detect 6-column dividers
2. Add `HEADER_6 = "| ID | Pāli | POS | Grammar | English | Construction |"`
3. Detect and replace wrong-column headers (prev header exists but has incorrect column count)

Re-ran script on all 4 files → all 300 wrong headers corrected.

### Other Excluded Tables
- 4 sutta files with data-then-divider pattern (incomplete tables with ID-only rows) — correctly skipped, as per original spec

### Table Header Coverage
- **4-column tables** (advanced/): `| Pāli | POS | Grammar | English |`
- **5-column tables** (most suttas): `| Pāli | POS | Grammar | English | Construction |`
- **6-column tables** (khandha, nidana, sacca, salayatana): `| ID | Pāli | POS | Grammar | English | Construction |`

---

## Bonus Work: SBS Per-Analysis Navigation

### What Was Done
User requested: update all 75 files in `docs/6-pali-class/sbs-per-analysis/` to replace outdated external links with internal navigation.

- Created `scripts/update_sbs_navigation.py`
- Replaced all footer navigation (Google Docs links) with internal prev/index/feedback/next bar
- Format: `[← previous chant](file.md) | [index](../sbs-per-analysis.md) | [Feedback](URL) | [next chant →](file.md)`
- **Consistent with patimokkha navigation** (per user request)
- Applied to all 75 files in sequence: per-01 → per-74 → post-patimokkha
- First file: no previous link; last file: no next link; all have feedback link
- Idempotent (re-run produces no changes)

### Scope Notes
- `word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md` — not sequential, left untouched
- `pubbakicca-analysis.md` — not in index, no navigation changes
- `asankhata-samyutta-sn-43.md` and related (6-col ID-first format) — already excluded from transforms

---

## Staged Changes (Not Yet Committed)

### Scripts Updated/Created
- `scripts/add_table_headers.py` (updated to fix 6-col header detection)
- `scripts/update_sbs_navigation.py` (new)
- `README.md` (updated twice with new script entries)

### Files Modified
- **Advanced:** 3 files (from Phase 6 — originally in this thread)
- **SBS per-analysis:** 75 files (navigation update)
- **Suttas:** 5 files with corrected 6-column headers (khandha, nidana, sacca, salayatana + mn-107 unchanged)

### Ready-to-Commit Changes

**Commit 1:** (from earlier — still staged)
```
#pali-tables: add column header rows to all grammar tables
```
Changes: Headers added to advanced + sbs-per-analysis files, initially + sutta fixes

**Commit 2:** (SBS navigation)
```
#sbs-per-analysis: replace external nav links with internal prev/index/feedback/next
```
Changes: 75 files with new footer navigation format

**Commit 3:** (supp — if needed)
```
#pali-tables: fix 6-column sutta table headers to include ID column
```
Changes: 4 sutta files (khandha, nidana, sacca, salayatana) — headers corrected from 5-col to 6-col

---

## What's Next

1. **Commit staged changes** (3 commits above, or combine as needed)
2. **Testing:** User should visually verify:
   - 1 file per directory for table headers (check header row matches divider & data column counts)
   - 1 sbs file (check navigation bar renders correctly with arrows)
3. **Move to finalization:** Once user confirms all looks good, proceed with `/kamma:3-review` for review phase

---

## Known Quirks / Edge Cases

1. **Incomplete sutta tables** (ID-first format, missing analysis) — left untouched per spec
   - Files: asankhata-samyutta-sn-43.md, bojjhangasamyutta-samyutta-sn-46.md, maggasamyutta-samyutta-sn-45.md, satipatthana-samyutta-sn-47.md
   - These have data-then-divider pattern (example style), not real tables
   
2. **Feedback URL** in SBS navigation is project-specific, from index page: `https://docs.google.com/forms/d/1Z8Jjt0-E0HNX7ygABIzAcrChG23M3IOyoZGQ-EDRzXY/viewform?`

3. **Example sections** in sutta files (lines 39-40 of khandha-samyutta etc.) — correctly skipped by nav script (data-then-divider pattern triggers skip)

---

## Code Quality

All new scripts follow project standards:
- One-sentence purpose docstring
- Use `tools/printer.py` for output
- Support `--dry-run` flag
- Idempotent (safe to re-run)
- No sys.path hacks (imports work via Hatch package setup)
- Registered in README.md

Scripts added:
- `scripts/add_table_headers.py`
- `scripts/update_sbs_navigation.py`
