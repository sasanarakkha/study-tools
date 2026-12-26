# Plan: Format & Integrate 6-pali-class Study Materials

## Thread Info
- Type: chore
- Baseline commit: `71c840b` ("original md sourses advanced pali")
- Directories in scope: `docs/6-pali-class/advanced/`, `docs/6-pali-class/suttas/`, `docs/6-pali-class/sbs-per-analysis/`

---

## Phases 0–2 Completed

Audit completed. Handoff written at `handoff.md`. `draft_future_plan.md` restored after execution model overwrote it.
Phases 3–7 below are the approved implementation plan based on audit findings.

---

## Phase 0: Create Kamma Thread

- [x] Create directory `kamma/threads/20260423_format_pali_class/`
- [x] Write `spec.md` and `plan.md` (this file) there
  → verify: both files exist

---

## Phase 1: Create and Validate Verification Script

- [x] Create `scripts/compare_pali_sources.py` (overwrite existing broken file)
- [x] Confirm correct invocation by checking `scripts/web_preprocessing.sh`
- [x] Run baseline check (using confirmed invocation)
- [x] Self-test
- [x] `chmod +x scripts/compare_pali_sources.py`
- [x] Add to root `README.md` script registry

---

## Phase 2: Complete Audit of All Three Directories

Read every file. Do not modify any content files.

### 2A — `docs/6-pali-class/advanced/` (3 files)
### 2B — `docs/6-pali-class/suttas/` (10 files)
### 2C — `docs/6-pali-class/sbs-per-analysis/` (74 files)
### 2D — Write Draft Future Plan and Handoff, Then STOP

- [x] Copy the "Draft Future Implementation Plan" section from this file into:
  `kamma/threads/20260423_format_pali_class/draft_future_plan.md`
- [x] Write audit findings to `kamma/threads/20260423_format_pali_class/handoff.md`
- [x] **FORCED STOP** — audit completed.

---

## Phase 3: Create Table Normalization Script

- [x] Create `scripts/fix_pali_tables.py`
- [x] `chmod +x scripts/fix_pali_tables.py`
- [x] Add to root `README.md` script registry

---

## Phase 4: Fix `sbs-per-analysis/` (77 files)

- [x] `uv run scripts/fix_pali_tables.py --dir docs/6-pali-class/sbs-per-analysis`
- [x] `uv run scripts/compare_pali_sources.py --commit 71c840b --dir docs/6-pali-class/sbs-per-analysis`
  → verify: reports "ok" (zero data loss)

---

## Phase 5: Fix `suttas/` (complete files only)

- [x] Fix all suttas (cell padding + `.s` → `.sg`):
  `uv run scripts/fix_pali_tables.py --dir docs/6-pali-class/suttas`
- [x] Fix MN 107 lead col (run after the general fix above, targeting that file specifically):
  `uv run scripts/fix_pali_tables.py --dir "docs/6-pali-class/suttas/MN 107 gaṇakamoggallānasuttaṃ.md" --remove-lead-col`
- [x] `uv run scripts/compare_pali_sources.py --commit 71c840b --dir docs/6-pali-class/suttas`
  → verify: reports "ok"; confirm the 5 incomplete files are byte-for-byte unchanged

---

## Phase 6: Fix `advanced/` (3 files)

- [x] Remove blank lead col from 30-39 only:
  `uv run scripts/fix_pali_tables.py --dir "docs/6-pali-class/advanced/APC Key to Exercises 30-39.md" --remove-lead-col`
- [x] Fix all three (`.s` → `.sg`, padding, blank headings, add headers):
  `uv run scripts/fix_pali_tables.py --dir docs/6-pali-class/advanced --add-headers`
- [x] `uv run scripts/compare_pali_sources.py --commit 71c840b --dir docs/6-pali-class/advanced`
  → verify: reports "ok"

---

## Phase 7: Final Verification

- [x] `uv run scripts/compare_pali_sources.py --commit 71c840b --dir docs/6-pali-class --verbose`
  → verify: zero data loss across all three directories
- [x] `bash scripts/web_preprocessing.sh && uv run mkdocs build`
  → verify: site builds without errors
- [x] Spot-check one file from each directory in built `site/` HTML — tables render correctly
