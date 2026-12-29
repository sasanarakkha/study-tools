# Plan: leftovers of the shared audit skill thread

> **Not approved:** confirm with the user before you start.

- [ ] 1. Anki adapter in dpd-db, then remove the TSV exception.
  → verify: on a copy of the TSV with hyphens, the note keys are the same as before; the exception is gone from `kamma/edits/guide.md`.
- [ ] 2. `scripts/fix_pali_tables.py` and the sample tables use `Pāḷi`.
  → verify: the script leaves a table with the header `Pāḷi` unchanged; affected tests pass.
- [ ] 3. Look at the new `--dpd` findings on hyphenated parts (with the per re-audit).
  → verify: each new finding is a row in a unit file or has a reason why not.
- [ ] 4. Remove the `\#` support after the conversion.
  → verify: no `\#` part row in `docs/6-pali-class/`; affected tests pass; the line in `improvements.md` is deleted.
- [ ] 5. Try the apply modes and "Audit all".
  → verify: both ran on unit files; the line in `improvements.md` is deleted.
- [ ] 6. Apply `per-52`, after the owner's answers on rows 11, 12, 14, 15.
  → verify: `verify_rows.py docs/6-pali-class kamma/audit/units/per-52.md` shows FAIL 0.
- [ ] 7. Match the old rows without a location by quoted text (with each re-audit).
  → verify: rows taken over + rows dropped = rows removed from the old file.
