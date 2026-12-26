## Thread
- **ID:** 20261128_sbs_sync_preexisting
- **Objective:** One-time sync of the SBS table (`sbs_1/2`, `discourses_*`) in dpd.db with the per and sutta pages: gather, Pro verdicts, owner gate, apply.

## Files Changed
- `scripts/sbs_sync_preexisting.py` (new, untracked) — one-off `gather`/`render`/`apply`/`final`; moves to `scripts/archive/` at finalize
- `tests/test_sbs_sync_preexisting.py` (gitignored) — 15 tests: RULE branches, audit linking, backup guard
- `docs/.../per-42-yatha-vari-vaha.md` — H1 `Recitation` → `Recitations` (#400)
- `docs/.../per-08-respect-for-the-dhamma.md` — `abhikaṅkhatā` POS `prp` → `pp` (owner follow-up, #53)
- `docs/.../asankhata-samyutta-sn-43.md` — shape A: SN 43.13 opening, heading/index link, 2 stub rows (#1066)
- `docs/.../sn-22/22-59.md` — Bodhi conclusion in the full text + 2 analysis blocks with stub rows (#822)
- `docs/.../sn-47.md`, `22-26.md`, `22-28.md`, `56-38.md`, `56-5.md` — owner page fixes for non-DPD IDs / garbled cells (plan 2.3)
- `kamma/audit/sutta-audit/sutta-audit.md` — two 22-59 line citations shifted +2
- `../../dpd-db/tools/sbs_table_functions.py` — `list_of_discourses` +SN45.56, +SN45.103, SN43.14-43 → SN43.13-43 (owner commits in dpd-db)
- dpd.db — 828 commands (524 set, 288 clear, 15 create, 1 move); backup `kamma/edits/backups/2026-11-28-sbs-sync-preexisting.json` (gitignored)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `kamma/audit/scratch/sbs-sync-study-proposals.json` #53 | Record still said `leave` with Pro's "prp is grammatical" reason after the owner changed per-08:58 to `pp` | The JSON is the thread's source of truth; it no longer matched `docs/` | Reason amended and `text_edit` added (JSON + md row); verdict stays `leave` (no DB change) |
| 2 | minor (owner) | `per-08-respect-for-the-dhamma.md:58` | CodeRabbit: `abhikaṅkhatā` here is instr. sg. of the present participle ("by one aspiring to greatness"; comm. `patthayamānena`), so `prp` fits; the row now reads `pp` with an active gloss "by one longing" | Label and gloss disagree. DPD files the verse under `abhikaṅkhata` (pp) and `abhikaṅkhatā` (fem) and has no prp headword, so `pp` follows the owner DPD-example rule | Not changed: owner ruling. Owner may reconsider; the DPD headword question is already listed in #53 |
| 3 | nit | `scripts/sbs_sync_preexisting.py:5` | Docstring listed only `gather`/`render` | Stale usage line | Fixed |
| 4 | nit | `scripts/sbs_sync_preexisting.py:819` | `splitlines()[-1]` would raise on empty `find` output | Script already ran once and is archived next | Not changed |

## Fixes Applied
- Findings 1 and 3. `render` was not re-run (it would drop the appended "Final counts" section); the #53 md row was patched in place.

## Test Evidence
- Read-only replay of all 828 approved commands on the backup + 15 creates + move target 77097, compared with live dpd.db (scope: all 814 touched rows × every sbs column, 30,932 cells; covers the spec's "every `set` target" plus clears/move/create) → 0 mismatches
- `ruff check`, `ruff format --check`, `pyright`, `pyrefly --min-severity warn` (scope: the script + its test) → 0 / 0 / 0 / 0
- `uv run pytest tests/test_sbs_sync_preexisting.py` (scope: that file, 15 tests) → pass
- `uv run python scripts/verify_key.py` (scope: whole project tables) → exit 0
- `uv run python scripts/check_sutta_links.py` (scope: 178 links, 41 pages) → ok
- `sbs_check.py` both folders (scope: 76/77 per, 55/58 sutta pages) → per 90/223/148/103/29, sutta 18/40/191/63/2 = handoff `final` counts, except per POS 224 → 223 (the #53 fix)
- dpd-db `check_discourses_source_full` → `discourses_source_full 0` (baseline 466)
- `git diff` dpd-db `tools/sbs_table_functions.py` → exactly +3 −1 as planned; other dirty dpd-db files predate the thread (spec)
- 22-59 audit shift: HEAD lines 36/397/399 hold the same content as the new 38/399/401
- Page-fix IDs 47249, 22055, 2844728448 are not in `dpd_headwords`; 28447, 47579, 48774 are correct headwords
- CodeRabbit (`--type uncommitted`, scope: the 10 tracked diffs, not the untracked script) → 1 finding (#2)

## Not Verified
- The linguistic correctness of the 1,498 verdicts: owner-approved in bulk ("ok all"); this review spot-checked only #53.
- `final` was not re-run (it rewrites the md section); its mapping was confirmed only by comparing the fresh sbs_check counts.
- `sbs_sync.py restore` from the backup was not exercised; the backup is gitignored (local only), and the 15 created rows + 77097 need manual deletion/clearing to roll back.
- CodeRabbit did not review `scripts/sbs_sync_preexisting.py` (untracked); covered by this agent review only.

## Verdict
PASSED
- Review date: 2026-11-28
- Reviewer: Claude Opus 5.5 (fresh session, Claude Code)
