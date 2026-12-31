# Spec: bring root meanings in line with DPD

## Overview

The owner rule (`kamma/edits/common.md` → Root meanings): a root's meaning is the `root_meaning` of `dpd_roots` in dpd-db, character for character. The Pātimokkha table and one sutta page do not follow it yet.
Source: draft `kamma/drafts/patimokkha-root-meanings.md` (2026-12-24, thread #27), deleted at the end of this thread. It listed the pairs root / current / DPD with counts; the checker prints a fresh list at any time.

## Request lines

- R1: "/kamma [repo]/kamma/drafts/patimokkha-root-meanings.md"
- R2: "So please run it as a sub-agent, you're an orchestra - I expect you to complete the whole thing, with the help of subagent" (reply to the plan and its summary, 2026-12-31; taken as approval of the plan with its recommendations)
- R3: "No, I mean fix all I mean I agree with you something drop something fix I agree with your" (2026-12-31, on the leftovers list: fix 1 to 3, drop 4, save 5 as a draft)

## What it should do

1. Correct 651 `root` cells in `data/patimokkha_word_by_word.tsv`; regenerate the pages.
2. Correct 10 root meanings in `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md`.
3. After R3: correct 5 `√ikkh` cells and SA 2 `aṅgassa` (root and construction); make `verify_roots.py` compare the meaning "see"; save the root marks as a draft.

## Verified facts (2026-12-31)

- Checker rerun: Pātimokkha 652 findings (draft: 649), suttas 13, sbs-per-analysis 2.
- All 2,424 filled `root` cells have the form `√x (meaning)`.
- The 652 findings form 83 pairs of root + current meaning. In 79 of them every finding has one target. For these the finding count equals the TSV row count, except `√dus (hate, dislike)` (2 of 3 rows) and `√kapp (be fit, be suitable)` (1 of 16).
- These pairs need the word to decide: `√dhar (hold)` 81 rows, `√car (walk, behave)` 18, `√bhās (shine, speak)` 14, `√dhar (hold, carry)` 8, `√dus (hate, dislike)` 3.
- Python's `csv.writer` does not reproduce the TSV byte for byte.
- False alarms, no change: `√kar (r > m)`, `√uj×1`, `√khi×1` in mn-107; `√dis (aya)` twice in per-54; `kappiyaṃ-` in NP 10.
- `sbs_sync.py find` lists no SBS row (group discourses) with the 7 old mn-107 meanings.
- `scripts/verify_key.py` exits 0 before the work.
- dpd-db `pat_for_anki.py` reads the `root` column, so the Anki deck gets the new meanings at its next build.

## Owner decisions (approved 2026-12-31 as recommended)

- The work goes before #31, although the draft said to wait: #31 pairs its comments with the TSV frozen in `8bbc16bb`.
- `samudācareyya` PA 4, `-cāriṃ` SA 4, `-cariyā` SA 8: √car 2 (act, behave).
- `cara-` PC 70, `-nicchārakaṃ` SE 49, `cārittaṃ` PC 46: √car 1 (move, walk).
- `obhāseyya` SA 3, `bhāseyya` SA 4, `bhāsati` SA 11: √bhās 1 (speak).
- `-dharaṃ` PC 71: √dhar 1 (hold, carry, endure).
- `doso` SA 8, SA 9: √dus 1 (be angry, be corrupt).
- `kappiyaṃ-` NP 10: no change.
- The draft `old-page-leftovers.md` is left alone.

## Assumptions & uncertainties

- For the 262 findings chosen by word, the checker's DPD row is right. The homonyms among them are read through in task 1.2.

## Constraints

- Use the `edit-all` skill. Never edit the generated pages by hand.
- Only the text in brackets in the `root` column changes. Every other byte stays. Exception after R3: SA 2 `aṅgassa`, root sign and construction.
- DPD is read only.

## How we'll know it's done

- `verify_roots.py` reports only the false alarms listed above.
- A cell comparison of the old and new TSV shows 651 changes, all in `root`; after R3, 656 in `root` and 1 in `construction`.
- `verify_key.py` exits 0 and the Pātimokkha tests pass.

## Not included

- Changes to dpd-db or to the Anki deck.
- Audit #24, the sheet comments #31, the draft `old-page-leftovers.md`.
