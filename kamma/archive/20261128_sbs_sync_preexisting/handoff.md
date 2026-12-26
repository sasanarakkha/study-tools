# Handoff 2026-11-28: all plan tasks done; waiting for owner test, then `/kamma:3-review`

## State

- Plan 1.1–4.5 are all `[x]`. Owner approved all 1,498 records ("ok all"). Nothing is committed.
- **DB:** 828 commands written to `dpd.db`. Backup `kamma/edits/backups/2026-11-28-sbs-sync-preexisting.json` (798 rows; the 15 created ids and move target 77097 had no sbs row, so restoring them means deleting those rows / clearing 77097's `sbs_1` group). Log: `kamma/audit/scratch/sbs-sync-study-apply.log`. Re-check mismatches 0. Sweep: 4 hits, all explained (plan 4.2).
- **Pages (uncommitted):** per-42 (H1), SN43 (shape A), 22-59 (conclusion added), plus the owner fixes SN47, 22-26, 22-28, 56-38, 56-5. `verify_key.py` exit 0, `check_sutta_links.py` ok.
- **Audit:** `sutta-audit.md` only, two cited line numbers shifted (22-59). No row resolved; 0 re-sync notes (no `audit_note` records).
- **dpd-db:** `tools/sbs_table_functions.py` +3 −1 (SN45.56, SN45.103, SN43.14-43 → SN43.13-43), uncommitted; the owner commits it there.
- **final:** 908 issues remain, 0 unmapped; `check_discourses_source_full` = 0 (baseline 466). Counts are at the end of `kamma/audit/scratch/sbs-sync-study-proposals.md`.

## Do not

- Re-run the decide script `kamma/audit/scratch/sbs-sync-study-decide.py` or `gather`: it rebuilds the JSON and drops the blanket `ok`; the DB is already written. `render`, `final` and `apply` (a second `--apply` would be rejected by the backup guard) are safe.

## Next

1. Owner tests/confirms (page edits, DB).
2. `/kamma:3-review` in a fresh session. Review should cross-check every `set` target in the JSON against the DB read-only (spec "How we'll know it's done").
3. `/kamma:4-finalize`: move `scripts/sbs_sync_preexisting.py` to `scripts/archive/`; remove the consumed `kamma/draft/5-sbs-sync-preexisting.md`; owner commits, in this repo and in dpd-db.

## Known issues

- Mapping rules in `final` go beyond the plan (fresh RULE issues, gap with moved line, re-sourced ORPHANs #918/#953, MN107:676 spacing-only residual); listed in plan 4.4.
- #53 (`abhikaṅkhatā`): owner ruled it should be `pp`; per-08 line 58 changed `prp` → `pp` after the apply (9 pages now modified in `docs/`; the 8 listed above plus per-08). Record #53 in the JSON still says `leave`; `final` will now not report that POS issue.
