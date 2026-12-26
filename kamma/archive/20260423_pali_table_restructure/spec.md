# Restructure Pāli Grammar Tables — Move Sentences and Translations Outside Tables

## Overview
Normalize the Markdown table structure across three Pāli class directories 
(`advanced/`, `suttas/`, `sbs-per-analysis/`) so that:
- Full Pāli sentences appear as **plain text** above each grammar table
- Full English sentence translations appear as **bold text** below each grammar table
- Grammar tables contain only word-by-word analysis with **uniform divider rows** (`| --- | --- | ... |`)

Target format is modeled on:
`/Users/deva/Documents/dpd-pali-courses/docs/bpc_key/1_class.md`

**89 files total** — 3 + 9 + 77. Data integrity is the primary constraint.
No manual edits. Script-only transformation.

---

## Current State Per Directory

### `docs/6-pali-class/advanced/` (3 files, 4-column tables)
```
| 1 DHP 118 | | | |         ← section label row
|  |  |  |  |               ← empty row
| Pāli sentence | | | |     ← sentence inside table
|  |  |  |  |               ← empty row
| word | POS | grammar | English |   ← analysis rows
...
| English translation | | | |   ← plain text (NOT bold) inside table
|  |  |  |  |               ← empty row
```

### `docs/6-pali-class/sbs-per-analysis/` (77 files, 4-column tables)
```
| Pāli sentence | | | |     ← sentence as first table header row
| word | POS | grammar | English |
...
| **English translation** | | | |   ← bold in table
```

### `docs/6-pali-class/suttas/` (9 files, 5-column tables)
```
Pāli text paragraphs (context — outside table)

| Pāli sentence | | | | |  ← also in table header
| word | POS | grammar | English | construction |
...
| **English translation** | | | | |  ← bold in table
```

---

## Target State (all directories)
```
Pāli sentence            ← plain text, no formatting

| word | POS | grammar | English |   (or +construction for suttas)
| --- | --- | --- | --- |
| word | pos | grammar | word-meaning |

**Full English translation**  ← bold text, outside table
```

**Table divider format must be uniform:** `| --- | --- | --- | ... |` (no variable-length dashes)

---

## What it Should Do

1. **Audit phase:** Script inspects all 89 files and produces a report cataloging:
   - Exact pattern found per file (consistent with directory type or anomaly)
   - Any edge cases (multi-sentence blocks, nested tables, unusual formatting)
   - Count of blocks to transform per file

2. **Transform phase:** Three separate Python scripts (one per directory), each with:
   - `--dry-run` mode: print proposed changes without writing
   - `--verify` mode: after transformation, confirm no content was lost
   - Actual transform mode: write changes in-place

3. **Verification phase:** Run automated check comparing pre/post:
   - Every Pāli word present before is present after
   - Every POS tag present before is present after
   - Every bold translation present before is present after (now outside table)

---

## Constraints
- **DATA PRESERVATION:** Never remove any Pāli word, POS tag, grammar label, or translation.
- Scripts must be idempotent (safe to re-run without duplicating content).
- No manual edits to any `.md` file in these directories.
- All scripts must be added to `README.md` per the Script Registry rule.
- Scripts live in `scripts/` and use `tools/printer.py` for output feedback.

---

## Assumptions & Uncertainties
1. **Within-directory consistency:** Files within each directory follow the same format — confirmed by sampling; full audit step will verify.
2. **Suttas: context paragraphs stay:** The plain-text Pāli paragraphs that appear *before* tables in suttas files are contextual and should be preserved as-is; only the in-table sentence header rows are removed.
3. **Section labels stay:** In `advanced/`, the reference label rows (e.g., `1 DHP 118`) become plain headings above the sentence.
4. **5-column preservation:** The `construction` column in suttas tables is kept — it's word-level analysis, not a sentence.
5. **Empty rows:** Empty spacer rows inside tables (`|  |  |  |  |`) are discarded during restructuring.

---

## How We'll Know It's Done
1. Audit script reports zero anomalies (or all anomalies are manually reviewed).
2. Dry-run shows correct before/after for 3 spot-checked files per directory.
3. Verification script confirms 0 content loss across all 89 files.
4. All scripts added to `README.md`.
5. User visually confirms 1 file per directory looks correct.

## What's Not Included
- Editing Pāli content, translations, or grammar labels.
- Restructuring file navigation, headings, or table-of-contents sections.
- Any files outside these three directories.
