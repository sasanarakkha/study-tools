# Handoff — 20261127_dpd_example_rule

Written 2026-11-27, after Phase 7. All tasks are [x]; the thread waits for the owner's test, then `/kamma:3-review` (fresh session).

## State

- 6.1: 10 per/sutta lines in 8 files; 6.2: TSV 3913 + regenerated `099-pc-40.md`; 6.3: the three audits aligned; 6.4: SBS list written. Pre-apply revision `4a3514923b02b4c37e025dc042b554041792f63f`.
- **JSON for handoff 5:** `kamma/audit/scratch/dpd-example-applied-for-sbs.json` (6 records: b26, b33, b40, c1, c3 ×2). `kamma/draft/5-sbs-sync-preexisting.md` → Inputs already names this path.
- **Suggest DPD change (list only):** 7534 abhikaṅkhata (pp): its example `mahattam'abhikaṅkhatā` is a prp masc instr sg.
- **Stub-file note:** the five sutta stub files and mn-107's empty-POS rows are future analysis; when a stub row gets its analysis, the `ID` headword and its DPD example settle the POS and gloss (recorded in drafts 0, 4, 5, 6).
- `--dpd` now: per 113, sutta 81, pat 0, tsv 207 (208 was quoted at 6.1, before 6.2 fixed `adinnaṃ`; corrected at review). `amohayittha` is AMBIGUOUS (no longer a conflict).

## Validation

ruff, pyright, pyrefly clean; 106 targeted tests pass; `verify_key.py` exit 0; `check_sutta_links.py` ok; `git status` shows only this thread's files. Not run: bare full pytest (memory rule: memory explosion); the targeted files stand in.

## Files touched

Code: `scripts/verify_key.py`, `tests/test_verify_key.py`, `README.md`, `kamma/tech.md`. Data: `data/patimokkha_word_by_word.tsv`, `docs/6-pali-class/bhikkhu-patimokkha/099-pc-40.md`, per-16/19/22/63, sutta 22-12, 35-93, 35-241, 35-247. Audits: `kamma/audit/{sbs-per-audit,sutta-audit,pat-audit}/…`. Git-ignored: scratch script, `temp/*`, reeval file, JSON.

## Known issues / NOTICED — NOT TOUCHING

- `sn-22/22-33.md:134` `no | pron | 1st.dat.pl`: DPD example reads gen pl; dat of possession also valid.
- `sn-35/35-247.md:540` has the same wrong 4652 ID on the parallel paragraph; its sutta-audit row stays open (not in the approved set).
- Pre-existing audit overlaps (two rows on one cell): sutta audit mn-107:928, :489, :766, 35-232:113, 56-1:5, :94, 56-13:7, :56; per audit per-26:56, per-40:385, per-53:239, per-62:236, per-54:39, :56. None on a cell this thread changed.
- Section a of the re-evaluation is a lower bound (unpaired rows not evaluated). Parser gaps (`reflx`, slash genders, trailing `?`) deferred to a dpd-pali-courses thread.
- `AGENTS.md` and `kamma/draft/*` are not this thread's.

## Next decision

Owner: test and confirm (the pat page `099-pc-40.md` and TSV line 3913 are the only generated-output change). Then `/kamma:3-review`, and `/kamma:4-finalize` for the two commits drafted at the end of `plan.md`.
