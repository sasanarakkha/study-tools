> **Not approved:** confirm with the user before you start.

# Spec: leftovers of the shared audit skill thread

All items come from `20261228_shared_audit_skill` (in `kamma/archive/`). Paths: "courses" = `../../dpd-pali-courses`.

1. **Anki adapter before the TSV gets hyphens.** `scripts/work_with_csv/pat_for_anki.py` in dpd-db does not turn `x-` / `-x` back into `- word`. The note key is the whole `pali` cell, so a changed cell deletes the note and its review history. Owner decided 2026-12-28: adapter first. Then remove the TSV exception in `kamma/edits/guide.md` → Notation on old pages. Sure: high.
2. **Old table header in a script.** `scripts/fix_pali_tables.py` writes and looks for `Pāli`, so it would undo the decided change to `Pāḷi`. Sample tables in `tests/` have the old header too. Fix before the notation script runs. Sure: high.
3. **New `--dpd` findings on hyphenated parts.** `scripts/verify_key.py --dpd` now looks up parts: per NOT-FOUND 33→46, IMPOSSIBLE 72→76. Not looked at. Sure: high that they exist, unknown whether any is a real error.
4. **`\#` support.** Remove it from `kamma/edits/scripts/sbs_sync.py` and both `verify_key.py` once no page has `\#`. The courses part is also in courses `kamma/drafts/remove-hash-part-support.md`. Also a line in `kamma/edits/improvements.md`. Sure: high.
5. **Apply modes and "Audit all" never run here.** Check them at first use. Also a line in `improvements.md`. Sure: high.
6. **`kamma/audit/units/per-52.md` is not applied.** 27 rows; their content was not judged in review. Rows 11, 12, 14 and 15 wait for the owner's answer. Sure: high.
7. **Old audit rows without a checkable location.** About 800 per and 246 sutta rows; `verify_rows.py` cannot check them, so the re-audit matches them by the quoted text. Sure: medium (counts from 2026-12-28).
