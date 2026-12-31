# Spec: root marks on two pages

From the draft `kamma/drafts/root-marks-old-pages.md` (thread 20261231_root_meanings, 2026-12-31). No GitHub issue.

## Overview
Two pages write the root group with DPD's marks (`√gam･1 a`, `√khi×1 a`). Change them to `√gam 1 a` and write the rule down.

## Request lines
- R1: "kamma/drafts/root-marks-old-pages.md"
- R2: "we do not keep simbols `･` or `×` - isnt it part of the common.md?"
- R3: "or desisions"

## What it should do
1. Replace every root mark with a space in `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md` and `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md`.
2. Correct the `ummaggaṃ` row of MN 107: `ud√magg･8 \*e` to `ud√magg 1 a` (DPD `ummagga 1.1`: √magg, group 1, sign a).
3. Add the rule to `kamma/edits/common.md` (a link into dpd-pali-courses). `kamma/audit/decisions.md` needs no new row: its header says that decisions for "all courses" hold in study-tools too, so the row of 2026-11-29 already covered these pages, and a rule in `common.md` is not repeated there.
4. Remove the `･` to `·` replacement in `scripts/generate_pdfs.py`, its test and its note in `kamma/tech.md`: its only input disappears.
5. Old audits: remove the two rows about `×`, update marks quoted in other rows.

## Verified facts
- 249 marks: 224 in MN 107 (222 `･`, 2 `×`), 25 in pubbakicca. All have the shape root, mark, one digit, space. No other page or data file has one beside a root.
- The marks are DPD's `root_has_verb` (`･` has verbs, `×` has none). The pages lose this, as the courses did.
- The SBS table has no marks: no sync.

## Assumptions & uncertainties
- No script outside this repo reads the marks from these pages (none found in dpd-db).

## Constraints
- Apart from the `ummaggaṃ` row only the marks change. Two repos, two commits.

## How we'll know it's done
- No mark beside a root in `docs/` or `data/`; `verify_roots.py` has no NO-ROOT; `verify_key.py` exits 0; affected tests pass; the PDF shows `√gam 1 a`.

## What's not included
- Rewriting MN 107 in the short style of the SN pages (open audit question). Changes to the checkers.
