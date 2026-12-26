## Thread
- **ID:** 20261113_audit_recheck
- **Objective:** Re-check the three Pāḷi audits (pat, sutta, sbs-per): give every old finding a status, add a fresh line-by-line read merged as a `## Fresh look` section.

## Files Changed
- `kamma/audit/pat-audit/pat-audit-tsv.md` — 206 bullet suffixes `re-check:` + Fresh look section (783 rows)
- `kamma/audit/sutta-audit/sutta-audit.md` — 205 statuses (132 bullets + 73 `Re-check` cells, 5 table headers/separators) + Fresh look (869 rows)
- `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md` — 1,137 `Re-check` cells (77 headers/separators; Source legend untouched) + Fresh look (1,446 rows) + one review fix to the How-to-use agent rules
- `kamma/audit/owner-decisions.md` — deleted (task 1.0, owner decision)
- `temp/recheck/*.py` — 11 one-time scripts (gitignored), incl. `apply_status.py`

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `sbs-per…md:9` (How to use) | Agent rules list ✗/⚑/⚔ exclusions but never mention the new `Re-check` dispositions | An implementing agent following the rules could apply `drop` rows or the original suggestion of `adjust` rows | Added rule: `Re-check` cell overrides the original suggestion; Fresh look rows follow the same rules |
| 2 | minor | `sutta-audit.md:249` vs `:318` | Two `adjust` statuses touch 35-230:203; line 249 anchors on "bait of death," which line 318 renames, so applying 318 first breaks 249's anchor | Order-dependent edits fail the agent's grep-before-edit rule | Rewrote 249's anchor to cover both pre- and post-318 states |
| 3 | minor | `sbs-per…md` fresh row per-70:157 | Fresh row offered `opt.refl.1.sg` (if A5.3), contradicting the re-checked known row 70-20 (DPD: opt, no reflx) | Two rows on one cell with conflicting outputs | Aligned the row to `opt.1.sg`, matching the 70-20 re-check |

(CodeRabbit's 4th finding — "dates should be Nov 15" — rejected: Phases 9–10 ran 2026-11-16 per STATE.md, plan.md and file mtimes.)

## Fixes Applied
- All three findings above fixed in this review; counts and verifies re-run after the fixes (below).

## Test Evidence
- `uv run python kamma/audit/scripts/verify_rows.py <root> scratch/<name>-fresh.md` (whole merged output, all 3 audits) → pat OK 813 FAIL 0; sutta OK 905 FAIL 0; sbs OK 1485 FAIL 0
- Same verify on the in-file `## Fresh look` sections extracted from the three final files → identical OK counts, FAIL 0
- Status counts re-counted independently: pat 206 = 206 bullets (80/97/19/2/8); sutta 132 bullets + 73 cells = 205 (64/88/21/0/32); sbs 775/59/58/0/245 = 1,137 — all match STATE.md
- Fresh-row counts in file: 783 / 869 / 1,446 — match plan.md and summary tables
- Diff structure: every modified line is a prefix of its replacement (0 fails across all three files) — diff adds only markers, `Re-check` columns, the new sections, plus the review fixes
- `git status --short docs data` → empty (sources untouched)
- `ruff check` / `ruff format --check` / `pyright` (0 errors) / `pyrefly` (0 diagnostics) on `temp/recheck/apply_status.py` → pass
- `pytest tests/test_patimokkha_generation.py` → 30 passed (the spec's "2 failures" assumption is stale: docs were regenerated with commit 6017d75; unrelated to this thread)
- CodeRabbit (`review --agent --base main --type uncommitted`) → 4 findings, 3 valid, all fixed, 1 rejected (wrong date)
- DPD spot-checks against claims in the files: `mānasa`, `pacchāmukha`, `daḷha`, `bhave` → all match

## Not Verified
- The Pāḷi judgements themselves (3,098 fresh rows, 1,548 statuses) are subagent (Opus/Fable) work; this review sampled DPD claims and verified every excerpt mechanically, but did not re-read the 135 source files line by line. Residual risk is inherent to the thread's design.
- The 15 sbs mechanical `gone` rows (judges said mostly false) were not individually re-checked.
- `apply_status.py`'s refusal paths were not re-run against its original smoke fixture.

## Verdict
PASSED
- Review date: 2026-11-16
- Reviewer: fresh review session (DeepSeek V4 Pro) + CodeRabbit

---

## Re-review (pass 2) — 2026-11-16

Second full review pass at the owner's request (fresh session). All pass-1 invariants re-verified mechanically with `temp/recheck/review_pass2.py`; pass-1 fixes confirmed in place.

### New Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 4 | major | `sutta-audit.md:45` | Stub-header suggestion said to insert the header "above the `| --- |` line" — but the first vocabulary row sits *above* that line, so the header would land between the row and the separator | An implementing agent would strand the first vocabulary row of every stub table (SN 43/45/46/47/12) outside its table | Rewrote: header + separator above the FIRST vocabulary row (e.g. `sn-45.md:35`), old separator deleted |
| 5 | major | `sbs…chant.md:596–597` (rows 21-13/21-14) | The `parivīmaṃsaṃ-` corrections say "B11.3 does not apply", but the Source tag is `B-11.3`; the agent rule "implement nothing from a policy whose line was deleted" can read as skipping the whole row | If the owner rejects policy 11.3, two valid `fem.acc.sg` corrections would be silently lost | Appended "applies regardless of the B-11.3 policy decision (Source tag = provenance)" to both re-checks |
| 6 | minor | `sbs…chant.md:846–847` (rows 34-06/34-07) | `keep` 34-07 (word `abyāpajjena` → `abyāpajjhena`) and `adjust` 34-06 (full rebuild of the same cell, already containing that spelling) both edit per-34:59 | Whichever runs second fails its grep-before-edit check and stops the agent mid-run | 34-07 → `drop: superseded by 34-06`, with fallback note if 34-06 is rejected |
| 7 | minor | `sbs…chant.md:178–179` (rows 06-16/06-17) | Same pattern: both `keep` rows fix Grammar `masc.instr.sg.` → `masc.ins.sg` on per-06:178; 06-17 additionally fixes POS and gloss | Second edit fails the grep and stops the agent | 06-16 → `drop: superseded by 06-17`, with fallback note |
| 8 | minor | `sutta-audit.md:63 / :229 / :406` | `nibbindatI` fix specified three times on overlapping 22-59 lines (Stray-characters :395/397/399; † typo item :391/395/397/399; fresh row :391/393/395 — all five source lines carry the typo) | Overlapping greps stop the agent on the second row; :393 coverage was ambiguous | Stray-characters cross-references the † item; fresh row narrowed to `:393` — all five lines covered exactly once |
| 9 | minor | scratch evidence files | Pass-1 review fixes (sutta:249, sbs fresh:2068) and pass-2 fixes exist only in the delivered files; `sutta-status-2.md`, `sbs-fresh.md` etc. still hold the pre-fix text | Scratch is the historical record of what the judges/merges produced; `apply_status.py` refuses to run on already-marked files, so no silent-regression path exists — but a re-run from scratch would need the fixes re-applied | Documented here; no scratch edits made (deliberate) |

CodeRabbit's 3 findings = #4, #5, #6 above; each was validated against the sources before acceptance. #7–#8 from this session's own same-cell overlap scan; #9 from the mechanical divergence check.

### Fixes Applied (pass 2)
- All findings fixed except #9 (documented, deliberate).
- New sbs status counts: keep 773, adjust 59, drop 60, gone 0, undecided 245 = 1,137 (was 775/59/58/0/245).
- Recorded in `scratch/STATE.md`.

### Test Evidence (pass 2)
- `uv run python temp/recheck/review_pass2.py` (all three delivered files vs scratch status files and pre-apply backups: status equality, finding counts, vocabulary, fresh-row integrity, summary tables, append-only diff) → ALL CHECKS PASS; only divergences are the 7 listed review fixes
- `verify_rows.py` on the re-extracted in-file Fresh look sections (scope: all 3,098 fresh rows, pat+sutta+sbs) → OK 813 / OK 905 / OK 1485, FAIL 0
- `ruff check` + `ruff format`, `pyright` (0 errors), `pyrefly` (0 diagnostics) on `review_pass2.py` → pass
- `git status --short docs data` → empty
- `pytest tests/test_patimokkha_generation.py` → 30 passed
- CodeRabbit (`review --agent --base main --type uncommitted`) → completed in foreground, 3 findings, all valid, all fixed

### Not Verified (pass 2)
- Same residual as pass 1: the Pāḷi judgements themselves (statuses and fresh rows) are subagent work; this pass verified every status, count, excerpt and structural invariant mechanically and re-checked the specific cells behind each new finding against the sources, but did not re-read the 135 source files line by line.

### Verdict (pass 2)
PASSED
- Review date: 2026-11-16
- Reviewer: fresh review session (GLM-5.3) + CodeRabbit
