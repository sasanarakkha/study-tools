# Spec: notation conversion on the pali-class pages and the Pātimokkha TSV

## Overview

Step 1 of `kamma/audit/units/index.md` → Order of the work: convert the old notation by script, for all units, before the next audit. The method for the parts of sandhi and compounds is in `design.md`. "courses" = `../../dpd-pali-courses`.

## Request lines

- R1: "@kamma/threads/20261229_notation_conversion/"
- R2 (2026-12-31): "agree - And also write some suggestions for improvement in the skill right now you didn't it was not included in the plan the decision document which supposed to be included in every plan related to the docs/ change"

## What it should do

In `docs/6-pali-class/` and `data/patimokkha_word_by_word.tsv`:

| Change | Count on 2026-12-31 |
| --- | --- |
| `\#` and `\>` parts, and `x-` groups with an unmarked last part → hyphens | 2,570 `\#` marks, about 90 `\>` rows |
| TSV `- word`, `- - word` → hyphens | 1,116 rows |
| `ins` → `instr` | 423 |
| `3.sg` → `3rd.sg`, also `1.nom.sg` → `1st.nom.sg` | about 1,700 |
| `lit:` → `lit.` | 582 |
| curly quotation marks and apostrophes → straight | about 2,060 on pages, 67 in the TSV |
| table header `Pāli` → `Pāḷi` | 1,857 |

The typos `3.s` (3) and `3.spl` (1) become `3rd.sg` and `3rd.pl`.

The Anki notes and their review history stay: `pat_for_anki.py` in dpd-db turns the hyphens back into `- word`.

The `\#` support is then removed from `kamma/edits/scripts/sbs_sync.py` (shared, lives in courses), both `verify_key.py`, the courses draft `remove-hash-part-support.md` and the line in `kamma/edits/improvements.md`.

For R2: the rule that a plan has a task for the owner's decisions, the message that asks for a decision shows the rows, and the review checks both. In `kamma/workflow.md` of both repos and in `kamma/edits/common.md` → Record of decisions.

## Facts checked

- The Anki key is the `pali` cell. No key has a curly mark: the 67 curly marks are in translation rows, `meaning` and `meaning_lit`.
- No `pali` cell starts or ends with a hyphen now, so turning hyphens back into `- word` is unambiguous.
- `scripts/verify_key.py` already reads hyphens, `instr` and `3rd`. All its checks show 0 findings now.
- `scripts/generate_docx.py` already has `escape_part_hyphens`.
- `scripts/sbs_check.py` now reports 593 issues for the per pages and 314 for the sutta pages.
- dpd-db has `tests/scripts/work_with_csv/test_pat_for_anki.py`.

## Assumptions & uncertainties

- `scripts/generate_patimokkha.py` passes the `pali` cell through, so it needs no change. Checked by regenerating.
- The grouping of unmarked last parts can be doubtful. Doubtful groups stay unchanged and go to the owner; groups of 4+ parts are converted and listed.
- Pages outside `docs/6-pali-class/` keep their curly marks.
- DOCX and PDF tools may show straight quotes as curly again in the output. Not changed here.

## Constraints

- No data may be lost: each changed line must be identical to the old one once both are normalised.
- Generated pages in `bhikkhu-patimokkha/` are never edited, only regenerated.
- One commit per repo at the end (owner). The Anki update is not run before the dpd-db change is in place.

## How we'll know it's done

- The converter reports 0 old forms left, apart from the listed doubtful groups.
- `anki_patimokkha.csv` built before and after differs only in quote characters in `meaning` and `meaning_lit`, and in the key and feedback link of `theyya 2` (TSV line 280, see the plan).
- `sbs_check.py --since HEAD` reports no new issue; `verify_key.py` still shows 0 findings.

## What's not included

- The audits (#23, #22, #24), explaining footnotes, running the Anki update or publishing.
