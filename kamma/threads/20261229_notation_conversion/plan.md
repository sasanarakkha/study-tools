# Plan: notation conversion

> **Not approved:** confirm with the user before you start. The order of the steps and the scripts for the other notation changes are not planned yet.

- [ ] 1. Anki adapter in dpd-db, then remove the TSV exception.
  → verify: on a copy of the TSV with hyphens, the note keys are the same as before; the exception is gone from `kamma/edits/guide.md`.
- [ ] 2. `scripts/fix_pali_tables.py` and the sample tables use `Pāḷi`.
  → verify: the script leaves a table with the header `Pāḷi` unchanged; affected tests pass.
- [ ] 3. Convert the notation (spec → Scope; parts as in `design.md`).
  → verify: not planned yet.
- [ ] 4. Remove the `\#` support after the conversion.
  → verify: no `\#` part row in `docs/6-pali-class/`; affected tests pass; the line in `improvements.md` is deleted.
