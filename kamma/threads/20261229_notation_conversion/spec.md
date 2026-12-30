> **Not approved:** confirm with the user before you start.

# Spec: notation conversion on the pali-class pages and the Pātimokkha TSV

Step 1 of `kamma/audit/units/index.md` → Order of the work: by script, for all units. The method for the parts of sandhi and compounds is in `design.md`. "courses" = `../../dpd-pali-courses`.

**Scope:** `\#` parts to hyphens, `ins` to `instr`, persons (`pr.3.sg` to `pr.3rd.sg`), `lit:` to `lit.`, curly quotation marks and apostrophes to straight ones, table header `Pāli` to `Pāḷi`.

1. **Anki adapter before the TSV gets hyphens.** `scripts/work_with_csv/pat_for_anki.py` in dpd-db does not turn `x-` / `-x` back into `- word`. The note key is the whole `pali` cell, so a changed cell deletes the note and its review history. Owner decided 2026-12-28: adapter first. Then remove the TSV exception in `kamma/edits/guide.md` → Notation on old pages.
2. **Old table header in a script.** `scripts/fix_pali_tables.py` writes and looks for `Pāli` in the header. Sample tables in `tests/` have the old header too. Change them before the header is converted.
3. **`\#` support.** After the conversion, remove it from `kamma/edits/scripts/sbs_sync.py` and both `verify_key.py`. The courses part is also in courses `kamma/drafts/remove-hash-part-support.md`, and there is a line in `kamma/edits/improvements.md`.
