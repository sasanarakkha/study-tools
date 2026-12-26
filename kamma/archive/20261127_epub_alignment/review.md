## Thread
- **ID:** 20261127_epub_alignment
- **Objective:** align the per pages, the SBS rows in dpd-db and `sbs_index.csv` with the source epub (read-only checker, owner-gated apply, re-check, upstream typo report).

## Files Changed
- `scripts/epub_check.py`: new permanent read-only checker (6 kinds, proposals, corpus lookup).
- `scripts/epub_apply.py`: one-time apply (validates everything before writing, backup, DB → index → docs → audit). Moves to `scripts/archive/` at finalize.
- `tests/test_epub_check.py`, `tests/test_epub_apply.py`: 49 + 13 tests (untracked: `tests/` is gitignored by project choice).
- `docs/6-pali-class/sbs-per-analysis/*.md` (39 pages): epub-approved text, citation and name fixes; net −120 lines (per-24 −78 and the other drops are owner-approved).
- `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`: closed rows removed, line references shifted, rows requoted.
- `README.md`, `kamma/tech.md`, `kamma/draft/5-sbs-sync-preexisting.md`: registry entry, tech bullet, fresh counts.
- Outside the repo: `dpd.db` (1198 + 34 rows), `sbs_index.csv` (11 edits). The owner commits there.

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | audit `:1421`, `:1616`, row 08-05 | 3 audit rows were stale after the apply and the 2.3 cross-check missed them: the per-18:3 title row (title replaced by the epub's `Turning the Wheel of Dhamma`), per-19:848 `cankamena` (now `caṅkamena`; its siblings 834/885 were removed, 848 was not), and 08-05 still quoted `atha-api` (now `atho-api`) | an audit must list only open work, quoting current text | **fixed**: 2 rows removed; 08-05 requoted to `atho-api` / `DPD athopi: sandhi` (DPD: athopi sandhi, atho + api) |
| 2 | minor | `per-70-sharing-and-aspirations.md:170` | `sallekho \| adj \| masc.nom.sg \| austere…` no longer fits the E0076 re-parse (`cittaṃ`, `paññā`, `viriyaṃ` nouns; translation "austerity"). DPD has `sallekha` as a masc noun only | table row contradicts its sentence's new analysis | **fixed** (owner approved 2026-11-28): `sallekho \| noun \| masc.nom.sg \| austerity, austere living` |
| 3 | minor | `tests/test_epub_apply.py:10` | imports `scripts.epub_apply`, which finalize moves to `scripts/archive/` | the test breaks after the move | at finalize: change the import to `scripts.archive.epub_apply` and re-run it |
| 4 | nit | `scripts/epub_check.py:70-71` | `PALI_P`, `CITE_DIV` were never used (`TOKEN` replaced them) | dead code | **fixed**: removed; output byte-identical before/after |
| 5 | nit | `plan.md` 8.1 | box `[ ]` although marked done | plan state | **fixed** |
| 6 | nit | `epub_check.py:36,62`, `.gitignore` | default inputs `sources/*.epub` are untracked, and the dirty `.gitignore` adds `sources/` (the handoff calls `.gitignore` unrelated) | the permanent checker runs only where the epubs are present (like its dpd-db paths) | owner: confirm the `.gitignore` change is intended; README could say the epubs are local |

CodeRabbit (3 "major": data removed from per-16, per-18, per-24): **no change needed**. They are owner-approved drops (E0011, E0014 (already in per-06), E0026–E0028; plan 4.1 round 2 and 4.4). The per-24 Vibhaṅga twofold-`bhava` analysis is now only in git history.

## Fixes Applied
- Findings 1, 2, 4, 5 above (2 after the owner's approval).

## Test Evidence
- `ruff check`, `ruff format --check`, `pyright`, `pyrefly --min-severity warn` (scope: the 4 thread Python files) → clean, 0 diagnostics.
- `uv run pytest tests/test_epub_check.py tests/test_epub_apply.py` (scope: both thread test files) → 62 passed, before and after the fix.
- `epub_check.py --proposals temp/review_epub_recheck.json` (scope: full real data, 77 chants, DB, index) → 274 items; I matched each one independently to `temp/epub-proposals-round2.json` by (kind, chant, location, old): 274 of 274 are `leave`. The re-run after finding 4 is identical.
- `verify_key.py --folder per` → exit 0. `sbs_check.py` per (76 of 77 pages) → PALI 90 · POS 226 · ORPHAN 148 · NO-SBS 103 · META 30 = 597, matching plan 7.5. `mkdocs build` → exit 0.
- `git diff --numstat docs`: the per-page line deltas equal the plan's (per-16/17/31/40/53/55 −1, 18 −7, 24 −78, 26 −16, 27 −13, 70 +1).
- Audit line-reference check (scratch script; all 353 Fresh-look rows and 561 chant-table rows, HEAD vs worktree): after the finding-1 fix, no row is newly stale. The pre-existing stale rows (41 + 62, noted in the handoff) are unchanged.
- `coderabbit review --agent --type uncommitted` → completed, 3 findings (above).

## Not Verified
- DB and `sbs_index.csv` writes: I relied on plan 5.2/7.4's check scripts and did not re-diff the 1232 rows against the backups.
- `compare_pali_sources.py` output (387 lines) and the full docs diff were not read line by line; I spot-read per-16, 17, 31, 48, 53 and 70. The owner's skim of `git diff docs` is still pending (handoff).
- `epub_apply.py` internals were reviewed only for import and archive impact; it already ran, validated by its 13 tests and the 5.2/7.4 checks.
- verify_key `--dpd` was not re-run. I relied on 7.5's run (no new gating finding); this review's only `docs/` change is the per-70:169 POS/meaning cell (finding 2), and `verify_key.py --folder per` still exits 0 after it.

## Verdict
PASSED
- Review date: 2026-11-28
- Reviewer: Claude Opus 5.5 (fresh session, independent of the implementation sessions)
