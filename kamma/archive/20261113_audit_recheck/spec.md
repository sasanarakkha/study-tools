# Spec: Re-check the Pāḷi audits (pat, sutta, sbs-per)

**GitHub issues:** #24 (Pātimokkha audit), #23 (sutta audit). sbs-per has no issue.

## Overview

Three audits were written before `kamma/audit/audit-guide.md` existed:
- `kamma/audit/pat-audit/pat-audit-tsv.md`: 206 `- TSV …` bullet items against `data/patimokkha_word_by_word.tsv` (6,919 lines). It had 254 items. On 2026-11-13 the owner-approved items (corpus-wide section and rules NI to SA 11 line 1076) were applied to the TSV and removed from the list: 48 bullets. The TSV line count did not change, so the remaining `TSV n` citations still hold. The source audit `pat-audit.md` was deleted; `pat-audit-tsv.md` replaces it.
- `kamma/audit/sutta-audit/sutta-audit.md`: 205 findings (73 table rows and 132 leaf list items; counted 2026-11-14 by `temp/recheck/check_sutta.py`; the earlier "43 rows, 143 bullets" did not match the file) against `docs/6-pali-class/suttas/` (58 files, 16,594 lines, unchanged since 2026-06-27).
- `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`: 1,137 finding rows (1,110 chant rows and 27 Policies rows; counted 2026-11-14, not "about 1,300") against `docs/6-pali-class/sbs-per-analysis/` (77 files, 14,914 lines). This file merges the original audit with Reviewer B's review. The only source change since then (commit `0e16837`) shortened table separators.

The pat and sutta audits were written by Fable 5.1 (commits `bc77d6d`, `05df402`). None of the three was verified the way the guide requires: excerpt check, DPD lookup. This thread re-checks every existing finding and adds a fresh line-by-line read.

## What it should do

1. **Give every existing finding a status, in the old file.** Keep the file's format and delete nothing.
   - Bullets get a suffix: ` — **re-check: <status>**`.
   - Tables get a last `Re-check` column.
   - Status values:
     - `owner-reviewed`: present or gone only; not judged.
     - `gone`: the excerpt is not in the source.
     - `keep (n)`: n is a confidence from 1 to 10.
     - `adjust: <fix>`
     - `drop: <reason>`
     - `undecided`
2. **Do a fresh look.** Read each source line by line, in slices of about 800–1,000 lines. Report new problems in the guide's row format: `| Cat | Location | Current | Problem | Suggested | Conf. |`.
   - Check every Pāḷi item against DPD, and every excerpt with `verify_rows.py`.
   - Merge the rows with `merge_audit.py` and append them to the old file as `## Fresh look (<date>)`.
   - Leave out anything the old audit already has.
3. **Every finding needs a clear suggestion.** This is a general rule for all audits; it is also in `kamma/audit/audit-guide.md` (Row format).
   - A finding gives the exact replacement text or value, not only the problem. Bullets like `(?)`, `(??)`, "check this" or "unclear" cannot be approved or applied.
   - During the re-check, every old finding without a clear suggestion gets a concrete one (`adjust: <fix>`), or `drop: <reason>`. If no fix can be known from the sources and DPD, the status is `undecided` and the finding says what must be looked up or decided.
   - The 6 open `(?)` / `(??)` bullets in `pat-audit-tsv.md` are the first cases: the re-check must propose a fix for each.
   - Fresh rows follow the same rule. A row with no concrete `Suggested` goes under category H.
4. **Pat:** the approved items are already applied and gone from the file (see Overview), so the old `[here]` marker no longer exists. Now:
   - The 6 bullets above the `### SA 11` heading are the owner's open items (`(?)` / `(??)`: 5 in the corpus-wide section, 1 in SA 2). Their status is `undecided`.
   - Every other bullet (200, all after SA 11 line 1076) is judged like any other finding.
   - The owner's edits in the file stay as they are.
5. **Sutta:**
   - Mark the "178 non-present verbs `+ ti`" item and the absolutive-label item `drop: owner pattern`.
   - Mark the schema and convention items `undecided`, unless they show a plain error.
6. **sbs-per:**
   - Policy rows and ⚔ rows are `undecided`.
   - ✗ rows still get a status.
   - `sbs-per-analysis-audit.md` is not touched.

## Model split (owner rule)

- Every script run (`dpd_lookup.py`, `verify_rows.py`, `merge_audit.py`, `mech_checks.py`, `temp/recheck/` scripts) happens in a **Fast** phase. Fast means Sonnet.
- **Pro** phases only read and judge; they run no scripts. They run on Opus.
  - A Pro phase hands the reading to subagents one at a time. The main session saves each result in `kamma/audit/scratch/` before starting the next.
  - Subagent models:
    - **Fable** for the fresh read of pat (7 slices) and of MN 107 (3 slices).
    - **Opus** for every other fresh-read slice, for judging old findings and for finalising against DPD.
- Pat runs through its five phases first. Sutta and sbs-per follow together.

## Assumptions and uncertainties

- **Verified this session:**
  - the finding counts above
  - the TSV edits of 2026-11-13: 630 cell changes, line count still 6,919, `pytest tests/test_patimokkha_generation.py` has 2 failures only because `docs/` has not been regenerated from the TSV
  - the TSV column layout
  - the DPD database at `/Users/deva/Documents/dpd-db/dpd.db`
  - the sutta sources have not changed since the audit
- **Assumed:**
  - Most sbs-per line numbers still hold.
- **Size:** about 45 fresh-read slices plus about 15 judge chunks. This is the costliest part.

## Constraints

- Read-only on `docs/` and `data/`. No commits.
- Temporary scripts go in `temp/recheck/` and start with a one-line docstring.
- Working files go in `kamma/audit/scratch/` (gitignored). Update `STATE.md` after every slice.
- Run one agent at a time (guide limits).
- The number of findings in each old file must stay the same after the statuses are applied.

## How we'll know it's done

- Every existing finding in the three files has exactly one status. A script count matches the finding count.
- Each file ends with a Fresh look section, and `verify_rows.py` passes on the merged fresh rows.
- `git diff` on the old files adds only the status markers, the `Re-check` column and the new section.
- `docs/` and `data/` are unchanged.

## What's not included

- The site audit.
- Applying findings to `docs/` or `data/`.
- Converting the old files to the guide's format.
- Deleting `scratch/`. That waits for the owner's check.
