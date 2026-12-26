# Plan: Restructure Pāli Grammar Tables Across Three Directories

## Architecture Decisions

1. **Three separate scripts:** One script per directory (`advanced/`, `suttas/`, `sbs-per-analysis/`) to handle format differences safely. Easier to debug, verify, and maintain than one multipurpose script.
2. **Markdown parsing:** Use regex-based line-by-line parsing (not full AST), to preserve original formatting quirks and comments outside tables.
3. **Dry-run first:** All scripts support `--dry-run` flag to preview changes before committing.
4. **Data validation:** Post-transform verification script counts Pāli words, POS tags, and translations before/after to guarantee no loss.
5. **Table divider standardization:** Uniform dividers (`| --- | --- | ... |`) applied during transform, not as a separate pass.

---

## Phase 1: Audit & Script Architecture

### Task 1.1: Write audit script [x]
- **File:** `scripts/audit_pali_tables.py`
- → **verify:** Run `uv run scripts/audit_pali_tables.py` and confirm `audit_report.txt` exists.

### Task 1.2: Design table parser utility [x]
- **File:** `scripts/table_parser.py` (shared utility module)
- → **verify:** Unit test or manual inspection: `table_parser.extract_table_block()` correctly parses sample blocks.

---

## Phase 2: Write Directory-Specific Transform Scripts

### Task 2.1: Write `transform_advanced_tables.py` [x]
- **File:** `scripts/transform_advanced_tables.py`
- → **verify:** Run with `--dry-run` on all 3 files, inspect output.

### Task 2.2: Write `transform_sbs_tables.py` [x]
- **File:** `scripts/transform_sbs_tables.py`
- → **verify:** Run with `--dry-run` on per-01 through per-05 (5 files), inspect output.

### Task 2.3: Write `transform_sutta_tables.py` [x]
- **File:** `scripts/transform_sutta_tables.py`
- → **verify:** Run with `--dry-run` on nidana-samyutta-sn-12.md and mn-107-ganakamoggallanasuttam.md, inspect.

---

## Phase 3: Dry Run & Verification

### Task 3.1: Run all scripts in dry-run mode [x]
- → **verify:** All three commands succeed.

### Task 3.2: User spot-check of dry-run output [x]
- → **verify:** User signals approval or requests script adjustments.

### Task 3.3: Run verification mode on sample files [x]
- → **verify:** All three commands print success message using `tools/printer.py`.

---

## Phase 4: Apply Transformations

### Task 4.1: Transform advanced/ directory [x]
- Execute: `uv run scripts/transform_advanced_tables.py`
- → **verify:** All 3 files modified. Run `git diff` and spot-check.

### Task 4.2: Transform sbs-per-analysis/ directory [x]
- Execute: `uv run scripts/transform_sbs_tables.py`
- → **verify:** All 77 files (except `pubbakicca-analysis.md`) modified. Spot-check.

### Task 4.3: Transform suttas/ directory [x]
- Execute: `uv run scripts/transform_sutta_tables.py`
- → **verify:** All 9 files modified. Spot-check.

### Task 4.4: Run full verification across all 89 files [x]
- Write `scripts/verify_all_tables.py` and execute.
- → **verify:** Script completes with "✓ All 89 files verified. Zero content loss."

---

## Phase 5: Documentation & Cleanup

### Task 5.1: Add scripts to README.md [x]
- → **verify:** User reviews README entry.

### Task 5.2: Clean up temporary audit/test files [x]
- → **verify:** `git status` shows only transformed `.md` files and new scripts.

### Task 5.3: Prepare commit [x]
- → **verify:** User reviews commit message and confirms.

---

## Phase 6: Fix Missing Table Headers (post-review)

### Task 6.1: Add column header rows to all grammar tables [x]
- **Problem:** All tables were missing the `| Pāli | POS | Grammar | English |` header row after Phase 4 transforms.
- **File:** `scripts/add_table_headers.py`
- **Logic:** Inserts header before any `| --- |` divider whose preceding non-blank line does not start with `|`. Handles 4-col and 5-col tables. Idempotent.
- **Applied:** 1801 headers across 83 files.
- **Excluded correctly:** 4 suttas files with 6-column ID-first format (incomplete tables per handoff).
- **README:** Entry added at `scripts/add_table_headers.py`.
- → **verify:** Re-run `uv run scripts/add_table_headers.py` → "All tables already have headers — nothing to do."
