# Spec: clean up older damage on the pali-class pages

From `kamma/drafts/old-page-leftovers.md` (2026-12-31, thread 20261229_notation_conversion). No GitHub issue.

## Overview

Old conversions left broken tables, garbled lines and wrong quotation marks on the pali-class pages. All of it is older than the notation conversion.

## Request lines

- R1: "/kamma kamma/drafts/old-page-leftovers.md". The draft's items:
  - "`docs/6-pali-class/advanced/apc-key-to-*.md`: about 180 word rows lost their table borders (`mayā pron 1st.instr.sg by me`). Restore the tables without losing text. One has a wrong person: `tumhe pron 1st.nom.pl you all`."
  - "`advanced/apc-key-to-idioms.md`: two garbled bold lines (`bahiddhā \#indexternally`, `kathaṃ nf.ac.\#stalk`)."
  - "`advanced/apc-key-to-exercises-40-50.md`: doubled mark in `bhavitabban""ti`; `apc-key-to-exercises-30-39.md`: gloss "they has said" (`āhaṃsu`)."
  - "Pages: about 170 single quotation marks stand where the rule wants `"…"` (single ones only inside double ones); many are never closed, so each place must be read."
  - "`sbs-per-analysis/pubbakicca-analysis.md`: the parts under `chand'āharaṇañ'ca` list `chand'ārahānaṃ`, which is another word of the sentence."
  - Answer (user, 2026-12-31): "agree with 1" (question 1: the Pāḷi quotation marks stay as they are; only English ones change)
- R2: "you run all - do, review, finalize and finihsh leftover if any"

## What it should do

1. Tables: the 180 borderless rows (`word pron 1st…`) of the three `advanced/apc-key-to-*.md` pages become table rows again. Table parts separated only by such rows are rejoined; elsewhere the row goes to the table of its own sentence.
2. Tags in those rows (13): `tumhe` 1st.nom.pl → 2nd.nom.pl (1), 2nd.nom.sg → 2nd.nom.pl (2); `te` "with you" 1st → 2nd.instr.sg (2); `te` "your" 1st → 2nd.gen.sg (1); `mayaṃ` "we" 1st.nom.sg → 1st.nom.pl (3); `mayaṃ` "(royal) we" noun → pron; `tvaṃ,` verb → pron; `tumhākañca.` 2nd.dat.sg → 2nd.dat.pl; `imassa` 2nd.dat.sg → masc.dat.sg.
3. Garbled idiom lines → `| bahiddhā | ind | | externally, outwardly |` and `| kathaṃ | noun | fem.acc.sg | talk, speech, conversation |`, in the table.
   Found while working: two more borderless rows of another shape (`sattavassiko.`, `-yojana-`), and one found by the review (`cāhaṃ`, `ind+pn`): 183 in all.
4. `""ti` → `"ti` wherever it occurs (9 places in 5 words; a gloss cell `""` for `iti` is correct and stays); "they has said" → "they have said".
5. `pubbakicca-analysis.md`: part row `chand'ārahānaṃ-` under `chand'āharaṇañ'ca` → `chanda-` and `-āharaṇaṃ-`; `-ca` stays. The old gloss is dropped (owner approved); its meaning is in the translation and in the word's own row.
6. English text: outer `'…'` → `"…"`, open ones closed; a mark inside another quotation stays single.
   Added after the review, under R2 (leftovers): English double marks that were opened and not closed, or the reverse (per-18, 22, 23, 26, 28, 30, 53, 68, pubbakicca, `apc-key-to-exercises-30-39.md`), and stray marks in glosses (per-27, 59, 65, idioms page) and in `draft-advanced-pali-course.md`.

## Assumptions & uncertainties

- About 135 English places come from a rough scan; the real number differs.
- No SBS change: these groups have no translation columns, `advanced` pages are not synced.

## Constraints

- No text lost, no HTML, no new spaced ` / ` in cells. `bhikkhu-patimokkha/` is generated: not touched.
- Decision 2026-12-27 (Many classes): old opening marks before a sentence in `X'ti` stay.

## How we'll know it's done

No borderless word rows; word sequence of the three pages unchanged apart from the listed corrections; `verify_key.py` and the site build pass.

## What's not included

Pāḷi quotation marks, other wrong tags in intact tables, English style.
