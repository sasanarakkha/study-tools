> **STATUS: COMPLETE (2026-11-27).** Done in thread `20261127_dpd_example_rule` (archived at `kamma/archive/20261127_dpd_example_rule/`); review PASSED. Commit: not recorded yet. The owner commits; message `fix: apply the DPD example-sentence rule to per, sutta and pat tables`. Fill in the hash here after committing.

# Handoff 3: DPD example-sentence rule for the pali-class tables

**Created:** 2026-11-26 · **Revised:** 2026-11-27 (tooling moved to handoff 2's shared core; this thread is the data work) · **Run with:** kamma thread (`/kamma:1-plan`) · **Order:** after handoffs 1 and 2; can run in parallel with handoff 4; before handoff 5
**Model to copy:** `../../dpd-pali-courses/kamma/archive/20261126_dpd_example_match/` (spec, plan, review), commit `ffa1b5a0`
**Background:** `kamma/draft/0-overview.md`

## Owner rule (today in the shared `kamma/audit/audit-guide.md` → Process step 2; handoff 6 moves it to `kamma/edits/common.md`)

> If a DPD headword quotes the sentence (or a near-identical one) in `example_1`/`example_2`, that is strong evidence for the text's reading of the word under that headword (POS, grammar, gloss). Change that reading only for a real grammatical error, not for a different but valid interpretation; at most suggest a change to DPD.

The rule matters **more** here than in the courses. This repo's chants (`sbs-per-analysis/`), suttas (`suttas/`: MN107 and the SN saṃyuttas) and Pātimokkha are the very texts DPD takes its examples from.

The case that set the rule, `kallaṃ` in SN22.59, is in `docs/6-pali-class/suttas/sn-22/22-59.md` too. There it is `ind | +inf` with DPD id 20715, which agrees with DPD. But no check here would have caught a change away from it.

## Current state (verified 2026-11-26/27)

- **The tool comes from handoff 2.** After it, `scripts/verify_key.py --dpd` has the `EXAMPLE-CONFLICT` bucket from the shared `kamma/edits/scripts/dpd_check.py` (through the folder link to dpd-pali-courses, imported as `kamma.edits.scripts.dpd_check`), with the matcher imported from `kamma.edits.scripts.sbs_sync`. The Pātimokkha is checked on the TSV only (the generated pages get no sentence). `Row` carries the Pāli sentence. Check this before starting: `uv run python scripts/verify_key.py --dpd` prints an EXAMPLE-CONFLICT count per source. If it does not, stop: handoff 2 is not done.
- **Where the sentence is:**
  - per pages: the plain Pāli line(s) above each table, after the optional `[sn 2.8](…)` link line;
  - sutta pages: the Pāli paragraph above each table. The table has an extra `ID` column holding the DPD headword id; use it when filled;
  - TSV: the `sentence` column (bold as `<b>…</b>`);
  - pat pages: generated from the TSV, so use the TSV.
- **Commits made before this rule existed:** `a5a64aef` (verifier fixes), `2b258083` (pat TSV + regenerated pages), `c3abb294` (sbs-per) and `082cd756` (suttas). Together they changed several thousand table lines.
- **Open audits with rows still to apply:**
  - `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md`
  - `kamma/audit/pat-audit/pat-audit-tsv.md`
  - `kamma/audit/sutta-audit/sutta-audit.md`

  Their line numbers drifted after those commits. Locate rows by their `Current` excerpt.

## Findings from handoff 2 (implemented 2026-11-27, thread `20261127_shared_dpd_core`)

First `verify_key.py --dpd` counts: **EXAMPLE-CONFLICT per 121, sutta 548, tsv 208, pat 0**. Spot-check of 5 rows (mechanism only, no verdicts): all showed an EXAMPLE headword whose POS differs from the row. Precision is this thread's job, and two noise sources are already known:

- **Empty POS cell.** 464 of the 548 sutta conflicts and 7 of the 121 per conflicts come from rows with an **empty POS cell** (many reach the headword only through the sutta `ID` cell, e.g. `udāharissati`, id 15034, `pr`). A blank POS cannot disagree with a headword. Owner question: should `example_conflict` skip rows with an empty POS? The function is in the shared `dpd_check.py`, and the courses' POS vocabulary also allows `""`/`-`, so the change alters the courses' output too and must be re-proved there (cross-repo decision, like the threshold in step 1).
- **POS-label mismatch.** Several tsv rows are `comp` against a DPD headword with pos `sandhi` (e.g. `panāyasmanto`, `ahampāyasmante`), and per/sutta rows differ only in label (`adj` vs `pp`, `ind` vs `sandhi`). Decide whether such label pairs count as a conflict, or are `out of scope` notation.
- **Sentence scope.** A sutta row's `sentence` is all text above its table up to a heading, `---`, a table line or a bold-only line (mean 2.6 lines, max 25). A DPD example can match a different paragraph than the row's. Check this in the calibration.
- **Tag-parser gaps (from the handoff-2 review, deferred here).** These are in the shared `dpd_check.parse_tag` and were already in study-tools' old parser. Fixing them changes study-tools' output, so re-prove both repos.
  - `tag` dialect: a trailing `?` stays in the number slot (`masc.nom.sg?` → `sg?`), so a matching reading fails and the row lands in IMPOSSIBLE. This affects 3 study-tools rows and none in the courses. Either strip the `?` before reading the slots, or return None (SKIPPED).
  - `dpd` dialect: `opt reflx 1st sg of …` never sets the reflexive flag, and `masc/fem nom sg` drops the `masc/fem` slot (any gender then matches). Read the modifier tokens, and split slash-joined gender tokens into one slot.
- **Raw data:** `temp/shared_core/after_dpd.tsv` in this repo (git-ignored; re-create with `uv run python scripts/verify_key.py --dpd --report temp/…`).


## What it should do

1. **Calibration (short).** The courses calibrated 0.80 / 4 on BPC+IPC key rows. Verse and chant lines here are shorter, and sutta paragraphs are much longer than a key sentence. Check the threshold on this repo's data:
   - match counts at 0.80 / 0.85 / 0.90 and min words 3 / 4 / 5;
   - all matches in [0.80, 0.90), and all with a 4–5-word shorter side.

   - Also count the conflicts with an empty POS cell and the label-only pairs listed in "Findings from handoff 2", before and after any threshold change.

   With paragraph-length sutta text against a one-line DPD example, "the shorter side" is the DPD example. Say whether that is acceptable.

   Write the report to `temp/`. The constants are shared (in `sbs_sync.py`, dpd-pali-courses), so a different threshold is a cross-repo decision for the **owner gate**:
   - (a) change it there for both repos;
   - (b) add an optional threshold argument to `example_matches` / the core there.

   Either way, the change is made in dpd-pali-courses and re-proved with handoff 2's section C outputs. Otherwise record "kept the shared constants".
2. **Re-evaluation (read-only).** Write the report in `kamma/audit/scratch/` (gitignored).
   - **a. Applied fixes.** Every table row whose POS, grammar or gloss `a5a64aef`, `2b258083`, `c3abb294` or `082cd756` changed, where a DPD headword quotes that sentence.
     - Columns: old reading, new reading, DPD id/lemma/pos with the matching example, coverage.
     - Flag `moved away from DPD example` when the old reading agreed with the example headword and the new one does not.
     - Rows that cannot be paired: `unpaired`.
     - For pat: pair on the TSV diff (`2b258083`), not on the regenerated pages.
   - **b. Pending audit rows.** Rows still in the three open audits whose `Current` excerpt is still found, and whose suggestion changes a POS/grammar/gloss in a sentence DPD quotes.
     - Rule verdicts: `drop` (current agrees with the example, the suggestion does not) / `keep` / `owner`.
     - Excerpts not found: `stale`.
3. **Verdict review (Pro tier, owner gate).** For every flagged row in (a) and every `owner` row in (b), give one verdict:
   - `revert` / `keep fix` / `drop suggestion` / `keep suggestion`;
   - `suggest DPD change` (list only);
   - `out of scope`: notation, compound type, layout, translation wording, i.e. things the DPD example does not decide;
   - `partial`.

   Give the exact replacement cells. When a reading changes, also give the new bold translation line (the courses' "analysis and translation tell one story" rule).
4. **Apply approved verdicts.**
   - per/sutta: edit the pages.
   - pat: edit `data/patimokkha_word_by_word.tsv`, then regenerate the pages (`bash scripts/pat_preprocessing.sh`, or let the `patimokkha-regen` pre-commit hook do it; read the script first), and commit both together. dpd-db's `pat_for_anki.py` reads the TSV directly, so the Anki pat deck follows with no sync.
   - Remove the resolved and approved-`drop` audit rows (AGENTS.md: audits list only work still to do).
   - **No SBS writes in this thread.** Record every applied per/sutta row that changes a Pāli text, a POS or a headword in `kamma/audit/scratch/dpd-example-applied-for-sbs.json` for handoff 5. Pātimokkha (TSV) rows are not recorded: they have no SBS side.

## Constraints

- Never remove data from `docs/`. A revert restores the old cell text exactly from git (`git show <commit>^:<path>`); it does not rewrite it.
- dpd-db is read-only here. No DPD headword writes (DPD changes are a list for the owner).
- Edits in dpd-pali-courses only for an owner-approved threshold change (step 1), re-proved there. Any other need in the shared core is a proposal for the owner.
- Any Python written (e.g. the re-evaluation script, in `kamma/audit/scratch/` or `scripts/` then `scripts/archive/`) passes ruff check --fix, ruff format, pyright, pyrefly `--min-severity warn`, plus its targeted test by path.
- `uv run python scripts/verify_key.py` exits 0 and `uv run python scripts/check_sutta_links.py` passes before any commit that touches `docs/6-pali-class/` or the TSV.
- Check `git status --short docs/` before reporting. Exporter changes are not this thread's.

## How we'll know it's done

- The calibration report exists in `temp/`, and the threshold decision is recorded.
- The re-evaluation report has sections a and b with counts. Every flagged row has an owner-marked verdict. `git diff` touches only approved cells.
- The list for handoff 5 exists, and its path is in the thread's handoff and in `kamma/draft/5-sbs-sync-preexisting.md` → Inputs.

## Out of scope

- SBS writes (handoff 5). Writing DPD headwords. Refreshing audit line numbers in general.
- Tool changes: `EXAMPLE-CONFLICT`, `Row.sentence` and the shared core are handoff 2.
