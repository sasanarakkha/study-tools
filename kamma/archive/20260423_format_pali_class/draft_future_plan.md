# Draft Future Implementation Plan

> **DRAFT ONLY — do not execute.**
> Written by planning agent. Must be reviewed and revised in the next planning session
> using findings from `handoff.md` before any implementation begins.

---

## Draft Phase 3: Create Table Normalization Script

Create `scripts/fix_pali_tables.py`, adapted from:
`/Users/deva/Documents/dpd-pali-courses/scripts/fixing_tables.py`

### Functions to keep unchanged (copy directly)
- `normalize_cell_padding(line)` — strip excessive whitespace, single-space padding
- `normalize_separator_row(line)` — normalize `|---|` to `| --- |`
- `strip_bold_footnote_defs(line)` — strip bold from `**[^N]: ...**`
- `process_file(filepath)` — apply all transforms, write if changed

See `plan.md` Phase 3 for the exact function signatures and `process_file()` / `main()` implementations. This draft section is superseded by that detail.

---

## Draft Phase 4: Fix `sbs-per-analysis/` (77 files)

Audit findings:
- 3554 `.s` occurrences across 77 files — all need `.sg`
- 173 `.sg` already correct — don't double-apply
- 4 columns in most files, `Pubbakicca Analysis.md` has 5 cols
- Headers present in most files — verify all have them
- Google Docs "next chant" links at end of every file — remove (these are editing artefacts, not content)

Steps:
```
uv run scripts/fix_pali_tables.py --dir docs/6-pali-class/sbs-per-analysis
uv run scripts/compare_pali_sources.py --commit 71c840b --dir docs/6-pali-class/sbs-per-analysis
```
→ verify: compare reports "ok"

Google Docs links removal: add a separate step in `fix_pali_tables.py` or a small inline script to strip lines matching `[Next chant](https://docs.google.com/...)` patterns.

---

## Draft Phase 5: Fix `suttas/` (complete files only)

Audit findings:
- **Complete** (fix): `Khandha SN 22`, `MN 107`, `Sacca SN 56`, `Saḷāyatana SN 35`
- **Incomplete** (skip): `SN 43`, `SN 46`, `SN 45`, `SN 12`, `SN 47` — empty tables, no analysis data yet
- Complete files already use `.sg` heavily (correct) — MN 107 has 1 `.s` and a blank lead col
- All complete files have 5–6 columns with headers

Steps:
```
uv run scripts/fix_pali_tables.py --dir docs/6-pali-class/suttas
```
For MN 107 specifically (blank lead col):
```
uv run scripts/fix_pali_tables.py --dir "docs/6-pali-class/suttas/MN 107 gaṇakamoggallānasuttaṃ.md" --remove-lead-col
```
```
uv run scripts/compare_pali_sources.py --commit 71c840b --dir docs/6-pali-class/suttas
```
→ verify: compare reports "ok"; incomplete sutta files untouched

---

## Draft Phase 6: Fix `advanced/` (3 files)

Audit findings:
- `APC Key 30-39.md`: standalone per-exercise tables, HAS blank lead col (5-col → becomes 4-col after removal), 1211 `.s`, 10 `.sg`
- `APC Key 40-50.md`: standalone, no blank lead col, 4-col, 1417 `.s`, blank `## ` headings present
- `APC key to idioms.md`: standalone, no blank lead col, 4-col, 459 `.s`
- All three: missing `| Pāli | POS | Grammar | English |` column headers

Steps:
```
# 30-39 only: remove blank lead col
uv run scripts/fix_pali_tables.py --dir "docs/6-pali-class/advanced/APC Key to Exercises 30-39.md" --remove-lead-col

# All three: fix .s → .sg and cell padding
uv run scripts/fix_pali_tables.py --dir docs/6-pali-class/advanced
```

Blank `## ` headings in 40-50: add a `remove_blank_headings(line)` function to `fix_pali_tables.py`.

Missing headers: determine whether all exercises are missing them, then add via script — do not add manually.

```
uv run scripts/compare_pali_sources.py --commit 71c840b --dir docs/6-pali-class/advanced
```
→ verify: compare reports "ok"

---

## Draft Phase 7: Final Verification

```
uv run scripts/compare_pali_sources.py --commit 71c840b --dir docs/6-pali-class --verbose
bash scripts/web_preprocessing.sh && uv run mkdocs build
```

→ verify: zero data loss across all three directories
→ verify: site builds without errors

Spot-check one file from each directory in built `site/` HTML — confirm tables render correctly.
