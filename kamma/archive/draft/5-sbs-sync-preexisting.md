# Handoff 5: one-time SBS sync for chants and suttas

**Created:** 2026-11-26 · **Revised:** 2026-11-27 (renumbered; reuse the courses one-off script's design; import, don't load by path) · **Run with:** kamma thread (`/kamma:1-plan`; Pro tier for the verdict stage) · **Order:** after handoffs 3 and 4
**Model to copy:** `../../dpd-pali-courses/kamma/archive/20261126_sbs_sync_preexisting/` (spec, plan, handoff, review), commit `e44bf98d`, and its one-off script `../../dpd-pali-courses/kamma/audit/scratch/sbs_preexisting.py` (gitignored there, so local only; it exists on this machine)
**Background:** `kamma/draft/0-overview.md`

## Goal

Bring `sbs_1`/`sbs_2` and `discourses` in dpd-db into step with this repo's text, as it stands after handoff 3's approved verdicts. Not `pat`: the SBS `pat_*` columns are not this repo's data, and the Pātimokkha TSV is the single source for its pages and for Anki (owner, 2026-11-27). Never write `pat_*` here. This covers everything that drifted before any SBS rule existed here, including the four audit-apply commits of 2026-11-25/26.

## Inputs

- The baseline counts of handoff 4's `scripts/sbs_check.py` over all per pages and sutta pages. Re-run it at Stage 1 and quote whatever it reports then.
  - Baseline of 2026-11-27 (thread `20261127_sbs_check`; lower bounds; sutta ORPHAN mostly spelling convention, see the thread): `uv run python scripts/sbs_check.py docs/6-pali-class/sbs-per-analysis` (76 of 77 pages checked; the anumodana page is not in `sbs_index.csv`) and `uv run python scripts/sbs_check.py docs/6-pali-class/suttas` (55 of 58 pages; 3 index pages have no citation).

    | group | PALI | POS | ORPHAN | NO-SBS | META | total |
    | --- | --- | --- | --- | --- | --- | --- |
    | per | 170 | 214 | 200 | 119 | 37 (chapter 2, title 5, citation 30) | 740 |
    | sutta | 25 | 39 | 274 | 79 | 77 (page source without rows 1, DB source cited by no page 76) | 494 |
  - **Fresh counts after the epub alignment (2026-11-28, thread `20261127_epub_alignment`, which came first; same commands, 76 of 77 and 55 of 58 pages):**

    | group | PALI | POS | ORPHAN | NO-SBS | META | total |
    | --- | --- | --- | --- | --- | --- | --- |
    | per | 90 | 226 | 148 | 103 | 30 (chapter 2, title 2, citation 26) | 597 |
    | sutta | 25 | 39 | 274 | 79 | 77 | 494 |

    The per row is after round 2 of the epub alignment (apply 2026-11-28, citation and `'ti` fixes; first-round values were PALI 93, META 34 (citation 30), total 604). The sutta row was not re-run: round 2 touched no sutta page.

    The epub alignment changed per Pāli text, headword rows and line counts (per-24 −78, per-26 −16, per-27 −13, per-18 −7, per-16/40 −1, per-70 +1), so line numbers in older notes and the audit moved; the sbs-per-audit's line references were shifted by the apply. Sutta pages and `discourses_*` columns were not touched.
- Handoff 3's list of applied rows that changed a Pāli text, a POS or a headword: `kamma/audit/scratch/dpd-example-applied-for-sbs.json` (confirm the path when handoff 3 finishes).
- The open audits (`sbs-per-audit`, `sutta-audit`; `pat-audit` has no SBS side). A finding on a spot that an open audit row still wants changed must not be synced blindly (see Stage 2).
- Sutta stub rows (POS, Grammar and English all empty; see `0-overview.md`) are analysis still to do. Never sync their empty cells into SBS, and never treat them as `text→SBS` edits.

## The one-off script (reuse rule)

The courses thread wrote `sbs_preexisting.py` with `gather` / `render` / `apply` / `final`. Most of it is tied to course keys: `class_*` columns, TRANS rules and key-audit parsing. The rest is generic: the RULE/JUDGE record shape, the guarded backup, applying stored commands with an old-value re-check, and the final re-check.

- **Import, don't copy, anything that lives in `sbs_sync`.** The courses script loads `sbs_sync` with `importlib.util.spec_from_file_location`. Here, use `from kamma.edits.scripts import sbs_sync` (through the folder link; handoff 2 removed the redundant `scripts/sbs_sync.py` file link). Use `scripts/sbs_check.py` (handoff 4) for gathering, not a second pairing.
- If handoff 2's optional `sbs_sync.py backup` exists, use it for the backup.
- The study-tools-specific gather (RULE kinds below, audit cross-check for the two audits) is new code. Since the script is one-time, adapting the courses design is acceptable. Head it with: `Adapted from ../../dpd-pali-courses/kamma/audit/scratch/sbs_preexisting.py (one-time; not kept in sync)`.
- **Placement (decide in the plan):**
  - `kamma/audit/scratch/` (gitignored, as the courses did; then the script and tests are not committed);
  - or `scripts/sbs_sync_preexisting.py` during the work, moved to `scripts/archive/` at finalize (the project rule for one-time scripts; committed).

  Recommendation: the second. This repo's `tests/` is tracked, so the tests can be kept too.

## Stages (as in the courses thread: one Pro switch, one owner gate)

1. **Gather (Fast).** Run `scripts/sbs_check.py` and sort every finding into RULE or JUDGE.
   - Write `kamma/audit/scratch/sbs-sync-study-proposals.json` (the source of truth) and a rendered `.md` for the owner.
   - Each item stores the exact `sbs_sync.py` command (`set` / `replace` / `move` / `clear` with `--group`), already run as a dry run, with its output.
   - **RULE candidates** (confirm in the plan against real data):
     - `META`, where the page title differs from SBS only in diacritics, punctuation or case, and the page has the fuller form;
     - `PALI`, where the only difference is punctuation, apostrophe sandhi marks or `ṁ`/`ṃ`, and the text is the corrected one, i.e. the line was changed by an audit-apply commit;
     - `POS` "no conflict" pairs, as in the courses: DPD `pp`/`ptp`/`prp` vs text `adj`, a text POS that has `sandhi`, text `ind adv` vs DPD `adj`.

       If `pos_ok` in `sbs_sync` should accept these, change it there (owner gate), so both repos use one list. Don't keep a second list here.
   - **Everything else is JUDGE:** ORPHAN, NO-SBS, POS with the DPD-example flag, and PALI with real word differences.
   - **Audit cross-check:** a would-be RULE item on a spot that has an open audit row becomes JUDGE. Locate rows by their `Current` excerpt, not by line number: the lines are stale.
   - **Evidence for JUDGE:** location, SBS ids, both texts, the closest text sentence for ORPHAN, and `dpd_lookup.py <word> --sentence "<sentence>"` output for POS.
2. **Decide (Pro, once).** Verdicts for JUDGE items only:
   - `SBS→text`;
   - `text→SBS` (a `docs/` edit);
   - `move` / `clear`;
   - `leave` (with a reason);
   - `gap` (NO-SBS, report only).

   Rules for the verdicts:
   - Default: the text is right, because the audits corrected it and SBS was copied from an older text.
   - The owner rule wins: a DPD example that quotes the sentence keeps that headword's reading unless there is a real grammatical error.
   - For a spot with an open audit row there are three choices: adopt the audit's target text; `leave` it pending; or sync to the current text with a reason that names the audit row and says to re-sync once that row is resolved. The courses thread used the third.
3. **Owner approval.** The owner reviews the whole `.md` (RULE batches plus Pro verdicts). Batch approvals are allowed. This is the only stop.
4. **Apply (Fast), approved rows only.**
   1. **Backup.** Back up every column of every touched `sbs` row to JSON, guarded so it never overwrites. Use `sbs_sync.py backup` if it exists; otherwise `test -e <file> && echo "BACKUP EXISTS" || sqlite3 -json "$DPD_DB" "select * from sbs where id in (…)" > <file>`.
      - The backup goes to `kamma/edits/backups/` (gitignored by handoff 1).
      - Include the target id of each `move`.
   2. **Run the commands.** Run the stored commands with `--apply` from the one-off script, which logs each command. Do a dry run first. The courses lesson: "a refuse-to-overwrite backup of every touched id, and a post-write re-check of old values".
   3. **Text edits.** Make the `text→SBS` edits in the per/sutta pages. Then run `uv run python scripts/verify_key.py` (exit 0) and remove the audit rows those edits resolve.
   4. **Leftover sweep.** For every touched source, `sbs_sync.py find "<old text>" --group <g> --source <src>` must list nothing. `<b>`-split rows and spelling variants are not grouped: in the courses' AN10.48 case, 5 of 9 rows were fixed.
   5. **Final check.** Re-run `scripts/sbs_check.py` and record the final counts per kind. Every remaining issue must have a record (`leave`, `gap`, owner `no`, or a named check limitation).

## Constraints

- Write only `dpd.db`, only the approved rows, and only after the owner's approval. Never touch dpd-db's own uncommitted files.
- Pro analyses and decides only: no `--apply` and no `docs/` edits by Pro.
- Never remove data from `docs/`. The Pātimokkha TSV and pages are out of scope.
- A needed change in shared code (e.g. `pos_ok` in `sbs_sync.py`) is made in dpd-pali-courses only after the owner's yes, with that repo's outputs re-proved (handoff 2 → section C). The one-off sync script itself stays local to this repo.
- Python gate on the one-off script and its tests: ruff check --fix, ruff format, pyright, pyrefly `--min-severity warn`, targeted pytest by path.
- No commits by the agent; draft a commit message.
- Run `git status --short docs/` before reporting.

## How we'll know it's done

- Every finding is applied, owner `no`, `leave` with a reason, or `gap`.
- The backup exists, the leftover sweep is empty, and the final check has no issue without a record.
- If the text changed: `verify_key.py` exits 0, `check_sutta_links.py` passes, and the resolved audit rows are removed.
- Review checks a sample of applied rows against the DB with read-only queries. The courses review cross-checked all `set` targets against the JSON and found 0 mismatches.

## Out of scope

- DPD headword changes (a list only).
- Creating SBS rows for `gap` items (report only).
- `class_*` (course key) rows and `pat_*` rows (not this repo's data).
