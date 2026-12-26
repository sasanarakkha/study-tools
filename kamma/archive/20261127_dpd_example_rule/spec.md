# Spec: DPD example-sentence rule for the pali-class tables

Source: `kamma/draft/3-dpd-example-rule.md` (handoff 3; background `kamma/draft/0-overview.md`).
Model: `/Users/deva/Documents/dpd-pali-courses/kamma/archive/20261126_dpd_example_match/` (spec, plan, review; commit `ffa1b5a0`).
Order: after handoffs 1 and 2 (done: `acf0c7f9`, `dd4c0a66`); before handoff 5. Spec approved 2026-11-27.

## Overview

Owner rule: if a DPD headword quotes a table's sentence (or a near-identical one) in `example_1`/`example_2`, that is strong evidence for the table's reading of the word under that headword (POS, grammar, gloss). Change that reading only for a real grammatical error, not for a different valid interpretation; at most suggest a DPD change.

This repo's chants (`sbs-per-analysis/`), suttas (`suttas/`) and Pātimokkha are texts DPD takes its examples from. Four commits made before the rule existed changed several thousand table lines; three open audits still hold suggestions. This thread is **data work**: calibrate the shared matcher on this repo's data, re-evaluate applied fixes and pending suggestions against the rule, get owner verdicts, apply them, and bring the three audits in line. The tool came from handoff 2.

## Current state (verified 2026-11-27 by running and reading the source)

- **Tool works.** `uv run python scripts/verify_key.py --dpd` exits 0 and prints EXAMPLE-CONFLICT **per 121, sutta 548, pat 0, tsv 208** (report `temp/key_dpd_report.tsv`, columns `row_key source file line word pos grammar root check bucket dpd_readings dpd_roots`).
- **Shared core** (edit only in dpd-pali-courses at `/Users/deva/Documents/dpd-pali-courses`; linked here as `kamma/edits/scripts/`, imported as `kamma.edits.scripts.*`):
  - `sbs_sync.py`: `EXAMPLE_MIN_WORDS = 4`, `EXAMPLE_COVERAGE = 0.80`, `strip_item_marks`, `example_coverage(a, b)` (share of the shorter normalised side's words found in the longer side; 0.0 under 4 words), `example_matches`.
  - `dpd_check.py`: `DpdDb.example_headwords(word, sentence, extra_ids)` (the form's lookup headword ids plus the sutta `ID` cell id); `example_conflict(row, readings, example_hws, dialect)` returns None when the row agrees with any example headword: `pos_agrees(key_pos_tokens(row.pos), headword_key_pos(pos))` and (no parsed tag, or no grammar readings for the lemma, or some reading matches). `parse_tag(cell, dialect)`, dialects `tag` (per/sutta) and `dpd` (pat/tsv).
- **Rows** (`scripts/verify_key.py`):
  - per/sutta pages: `Row.sentence` = `block_above()`, all non-blank lines above the table up to a heading, `|` line, `---` or bold-only line. Per pages: the Pāli line; the bold translation sits **below** the table.
  - TSV: the `sentence` column (col 19). Gloss: `meaning` (col 7). Pages: gloss column `English`.
  - pat pages: no sentence (EXAMPLE-CONFLICT 0 by design; use the TSV).
  - Sutta tables: `| ID | Pāli | POS | Grammar | English | Construction |` (340 tables) or without `ID` (89).
- **Sutta stub files.** `nidana-samyutta-sn-12.md` (627 rows, 626 empty POS), `satipatthana-samyutta-sn-47.md` (303/302), `bojjhangasamyutta-samyutta-sn-46.md` (260/259), `maggasamyutta-samyutta-sn-45.md` (146/145), `asankhata-samyutta-sn-43.md` (60/59) hold the Pāli text plus `ID` + word lists; analysis is future work. `mn-107-ganakamoggallanasuttam.md` is partly analysed (118 of 1448 rows empty POS); `sn-22/22-94.md` has 1 and `sn-56/56-42.md` has 6 empty-POS rows.
- **Known noise.** EXAMPLE-CONFLICT rows with an empty POS cell: sutta 464 of 548, **all 464 in the five stub files**; per 7 of 121; tsv 0. Cause: `key_pos_tokens("")` is empty, so `pos_agrees` is always false. The 84 remaining sutta conflicts are in analysed pages (sn-22, sn-35, sn-56, mn-107). Label-only pairs (`comp`/`sandhi`, `adj`/`pp`, `ind`/`sandhi`) exist but are not yet counted.
- **Tag-parser gaps** in shared `parse_tag` (from the handoff-2 review): `tag` dialect keeps a trailing `?` in the number slot (3 study-tools rows land in IMPOSSIBLE); `dpd` dialect ignores `reflx` in `opt reflx 1st sg` and drops slash-joined genders (`masc/fem`).
- **The four commits** (all touched table cells):
  - `a5a64aef` (2026-11-25): per 51 files, suttas 30, pat pages 17, **and the TSV (28 lines)**;
  - `2b258083`: the TSV (1466+/1610−) + 209 regenerated pat pages;
  - `c3abb294`: per 75 files;
  - `082cd756`: suttas 54 files.
- **Open audits** (formats differ, so each needs its own row parser):
  - `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`: per-chant tables `| ID | Line | Word | Suggestion | Source | Re-check |`, file named in a backticked line above each table (`` `per-01-….md` — N suggestion(s) ``). Suggestion text is like ``POS `pron` → `prefix` ``, ``Gr `x` → `y` ``, ``Eng `a` → `b` ``.
  - `kamma/audit/pat-audit/pat-audit-tsv.md`: bullets `- TSV <line> [tag] … — **re-check: …**` under rule headings, plus a summary count table.
  - `kamma/audit/sutta-audit/sutta-audit.md`: tables `| Location | Row | Problem | Re-check |`, with locations like `` `22-94:54` `` and a `Row` excerpt.
  - Line numbers drifted; locate by word/excerpt. The model thread needed relocation (nearest matching line), not a strict ±2-line test.
- `temp/` and `kamma/audit/scratch/` are git-ignored. `kallaṃ` (SN22.59, id 20715 `ind`) is in `docs/6-pali-class/suttas/sn-22/22-59.md` (lines 9, 11, 172…) and already agrees with DPD.
- `bash scripts/pat_preprocessing.sh` runs `scripts/generate_patimokkha.py` then `scripts/fix_pali_tables.py --dir docs/6-pali-class/bhikkhu-patimokkha` (also the `patimokkha-regen` pre-commit hook).

## What it should do

1. **Calibration (report `temp/dpd-example-calibration.md`).** Over every eligible non-stub per/sutta/tsv row with a sentence:
   - matched-row counts at coverage 0.80 / 0.85 / 0.90 (min words 4) and at 0.80 with min words 3 / 5;
   - all matches with coverage in [0.80, 0.90); all matches whose shorter side has 4–5 words;
   - for sutta rows: how often the shorter side is the DPD example, and matches whose example falls in a different paragraph of the block than the row's word (sentence scope);
   - EXAMPLE-CONFLICT counts split into: stub (excluded), empty POS non-stub, label-only pair (pairs and counts), rest, before and after any proposed threshold;
   - the parser-gap rows.
   - **Pro review** labels the listed pairs and proposes: (i) the threshold (keep, or cross-repo change: option a, change the constant; b, an optional threshold argument to `example_matches`/the core); (ii) whether `example_conflict` should skip empty-POS rows; (iii) a local stub filter in `scripts/verify_key.py`, or leave; (iv) which label pairs count as agreement, `out of scope` notation, or real conflict; (v) whether to fix the parser gaps now.
   - **Owner gate.** An approved shared-core change is made in dpd-pali-courses and re-proved with handoff 2's section C (courses outputs byte-identical except the intended change; study-tools differences explained). An approved local stub filter goes in `scripts/verify_key.py` with a test. Otherwise record "kept the shared constants; no core change".
2. **Re-evaluation (read-only, `kamma/audit/scratch/dpd-example-reeval.md`).**
   - **a. Applied fixes.** For each of the four commits, pair table rows before/after. Pages: file + sentence + word + occurrence. TSV: the TSV at `a5a64aef` and `2b258083`, never the pat pages. Keep non-stub pairs whose POS, grammar or gloss changed and whose sentence a DPD headword quotes. Columns: location, old reading, new reading, DPD id/lemma/pos, matching example, coverage. Flag `moved away from DPD example` when the old reading agreed (as in `example_conflict`) and the new one does not. Count `filled, disagrees` separately (old POS empty, new disagrees). Unpairable rows: `unpaired`, counted per commit.
   - **b. Pending audit rows.** Rows in the three audits whose word/excerpt is still found (relocated if needed), whose suggestion changes a POS/grammar/gloss, in a sentence DPD quotes. Rule verdicts: `drop` (current agrees with the example, suggestion does not) / `keep` (suggestion agrees) / `owner`. Not found: `stale`. Not a POS/grammar/gloss change: `n/a`. Counts per audit.
   - Empty-POS non-stub rows and label-only pairs are treated per the step-1 owner decision.
3. **Verdict review (Pro, owner gate).** Every flagged (a) row and every `owner` (b) row gets one verdict: `revert` / `keep fix` / `drop suggestion` / `keep suggestion` / `suggest DPD change` (list only) / `out of scope` (notation, compound type, layout, translation wording: things the DPD example does not decide) / `partial`. Each rule-based `drop`/`keep` gets confirm or overturn. Give exact replacement cells; when a reading changes, the new bold translation line too (the "analysis and translation tell one story" rule). The review also lists the audit rows the same-cell sweep (step 4) would change. The owner marks each row `approved`/`rejected`.
4. **Apply approved verdicts.**
   - per/sutta: edit the pages. A revert restores the old cell text exactly from `git show <commit>^:<path>`.
   - pat: edit `data/patimokkha_word_by_word.tsv`, regenerate the pages (`bash scripts/pat_preprocessing.sh`), TSV and pages in one commit. dpd-db's `pat_for_anki.py` reads the TSV directly, so no sync is needed.
   - **Bring the three audits in line:**
     - remove applied (`keep suggestion`) and approved-`drop` rows; fix the counts and row references they carry;
     - same-cell sweep: for every cell changed, a remaining row in any audit that cites that cell gets its `Current` excerpt updated to the new text, or is marked `drop — conflicts with DPD-example verdict <id>` if it would undo an approved revert;
     - `partial` rows: cut the settled part, or add `(DPD example settles <word>: <id>)`;
     - `out of scope` rows: add `DPD example checked (<id>): does not decide this`;
     - no two remaining rows on one cell (CLAUDE.md overlap rule).
   - **No SBS writes.** Write every applied per/sutta row that changes a Pāli text, POS or headword to `kamma/audit/scratch/dpd-example-applied-for-sbs.json` for handoff 5. Pātimokkha (TSV) rows are not recorded: they have no SBS side. Put the path in this thread's handoff and confirm it in `kamma/draft/5-sbs-sync-preexisting.md` → Inputs (it already names this path).

## Assumptions & uncertainties

- **Stub rows** (POS, Grammar and English all empty) are analysis still to do. They are excluded from conflict counts, the re-evaluation and verdicts, and reported as one separate number. Future note (recorded in drafts 0, 4, 5, 6): when a stub row gets its analysis, the `ID` headword and its DPD example settle the POS and gloss.
- **Shared-core edits are gated, not assumed.** Without approval at step 1 the core stays as is, and the re-evaluation applies the decisions only in its own report (labelled).
- **The `moved away` flag is literal:** the old reading must agree. A fix that filled an empty POS with a disagreeing reading is not flagged; it is counted as `filled, disagrees` so the owner can see it.
- **Pairing** of page rows by file + sentence + word + occurrence: an edit to the word cell, or an added/removed row, ends up `unpaired`. The model thread had 258 unpaired of 552. Section a is therefore a lower bound.
- **Audit suggestion parsing** is heuristic (three formats). Unparsable suggestions become `owner`; rule verdicts are advisory, and Pro judges each row.
- **`a5a64aef`'s 28 TSV lines are included** although the handoff names only `2b258083` for pat.
- **Script location:** `kamma/audit/scratch/dpd_example_rule.py` and `tests/test_dpd_example_rule.py` (the script is a git-ignored one-off; the test sits in `tests/` by owner decision and imports it, so it is local-only). Not registered in README and not moved to `scripts/archive/`. They still pass the lint/type checks and their test.
- **Unknown in advance:** the number of changed rows with matching examples, flagged rows, pending matches and same-cell overlaps.
- **Unverified:** whether `check_sutta_links.py` can run (it needs the network).

## Constraints

- Never remove data from `docs/`. Reverts restore old cell text exactly from git.
- dpd-db read-only. No DPD headword writes (DPD changes are a list for the owner). No SBS writes (handoff 5).
- dpd-pali-courses edits only for an owner-approved step-1 shared-core change, re-proved there with section C.
- Any Python passes `uv run ruff check --fix`, `uv run ruff format`, `uv run pyright`, `uv run --with pyrefly pyrefly check --min-severity warn`, plus its targeted test by path (never bare `pytest`).
- Before any commit touching `docs/6-pali-class/` or the TSV: `uv run python scripts/verify_key.py` exits 0 and `uv run python scripts/check_sutta_links.py` passes.
- `git status --short docs/` before reporting; exporter changes are not this thread's.
- Owner gates: step-1 decisions; step-3 verdict table.
- Not this thread's: `AGENTS.md` (modified) and the untracked `kamma/draft/*.md` already in the working tree (except the stub notes the owner approved in drafts 0, 4, 5, 6 during planning).
- No commit before `/kamma:4-finalize`.

## How we'll know it's done

- `temp/dpd-example-calibration.md` exists with the counts, Pro labels and the recorded owner decisions (threshold, empty POS, stub filter, label pairs, parser gaps); the decisions are also recorded in `plan.md`.
- If a core change was approved: it is in dpd-pali-courses, the section-C proof passes, and the new `verify_key.py --dpd` counts are quoted.
- `kamma/audit/scratch/dpd-example-reeval.md` has sections a and b with counts; every flagged/`owner` row has a final owner-marked verdict.
- `git diff` touches only approved cells (and their translation lines), the regenerated pat pages for TSV changes, and the approved audit edits.
- `verify_key.py` exits 0; `check_sutta_links.py` passes (or is reported as not run).
- `kamma/audit/scratch/dpd-example-applied-for-sbs.json` exists (may be `[]`, stated); its path is in the handoff and in draft 5 → Inputs.

## What's not included

- SBS writes (handoff 5). DPD headword writes. General refresh of audit line numbers.
- New tool features (`EXAMPLE-CONFLICT`, `Row.sentence` and the shared core belong to handoff 2), except owner-approved step-1 changes.
- Analysing the sutta stub files.
- Moving the owner rule into `kamma/edits/common.md` (handoff 6).
