# Pali-class audit, unit by unit: overview

The re-audit of all pali-class material (#22 per pages, #23 suttas, #24 Pātimokkha) runs with the `audit` skill. The old audits in `kamma/audit/sbs-per-audit/` and `sutta-audit/` hold the open rows until their unit is audited here (`kamma/audit/guide.md` → Old audits).

## How to use it

1. Read the decisions below first. An answer there holds for all units.
2. Open one unit file. It has everything for that unit.
3. Approve by number, e.g. "apply per-03-01 to per-03-10, not per-03-04". The fixes follow `kamma/edits/guide.md`.
4. A row that is applied leaves the unit file. Numbers of the other rows stay the same.

Row format: `No. + category | Location | Current | Problem | Suggested | Conf.` Categories: A Pāḷi and grammar, B tables, C translation and gloss, D English, E Markdown, F one form in all places, G links, H check again, I other. `Conf.` is 1 to 10; below 8, check first. D rows have `—`: they are sure and need no approval; sure E, F and G rows need none either (`kamma/audit/audit-guide.md`).

## Order of the work

1. **Notation, by script, for all units:** `\#` parts to hyphens, `ins` to `instr`, persons (`pr.3.sg` to `pr.3rd.sg`), `lit:` to `lit.`. Method for the parts: `kamma/threads/20261229_notation_conversion/design.md`. Curly quotation marks and apostrophes to straight ones. Table header `Pāli` to `Pāḷi`; first change the scripts and tests that look for `Pāli` in the header. Before the parts in the Pātimokkha TSV are converted, `pat_for_anki.py` in dpd-db is changed (the draft, Design 3). After these scripts, the audits no longer list these places one by one.
2. Suttas (#23).
3. Per pages (#22). Also look at the `verify_key.py --dpd` findings on hyphenated parts (2026-12-29: per NOT-FOUND 33→46, IMPOSSIBLE 72→76): each new one is a row in a unit file or has a reason why not.
4. Pātimokkha (#24), only after #31 is closed. The audit itself ran early, on 2026-12-30, on the owner's word; its fixes still wait for #31 and for the scripts of step 1.

Start no new audit before the last one is finished. The website audit (#19) is the shortest open one; it is another kind of audit and runs outside this skill.

## Decisions for the owner

A new question that concerns many units gets the next free number, 11. An answered question goes to `kamma/audit/decisions.md` → Many classes and leaves this table.

| No. | Question | Recommendation |
| --- | --- | --- |
| 9 | Do the newer rules on part rows and sandhis also hold for the Pātimokkha TSV? There the `pali` cell is the key of the Anki note: a changed cell makes a new note and loses its review history. It concerns apostrophes in the word cells (none of the 404 sandhi rows has one), parts in their own form (`- etad` → `- etaṃ`), no part row for `na`, part rows for a sandhi that comes again (230 rows have none), and pos `comp` + `sandhi, …` (404 rows) where the other pages have pos `sandhi` and an empty grammar cell. | Leave the `pali` cells and the part rows as they are, and do not split a repeated sandhi again. Change only pos and grammar (`comp` → `sandhi`, grammar empty): they are not part of the key. Rows: the H rows of `patimokkha.md` that name question 9. |
| 10 | Does the TSV keep its own notation: `masc nom sg of x` (other pages `masc.nom.sg`), English type names such as `genitive tappurisa` (265 rows; the other pages mostly `chaṭṭhī tappurisa`), and the verb after a participle (`, ptp of <verb>`: 83 rows have it, 133 not)? | Keep the format and the English names: the Anki deck is built from these cells, and they are the same through the whole file. Add `, ptp of <verb>` in all rows, as the other participles have it. |

Both can wait until the audit of the Pātimokkha is applied, but answer them before the first fix, 10 first: most suggested grammar texts there are written in the present format of the TSV.

Questions 1 to 8 were answered on 2026-12-28; the answers are the rows of that date in `kamma/audit/decisions.md` → Many classes.

## Policies of the old per audit

The 27 policies of `kamma/audit/sbs-per-audit/sbs-per-analysis-review-by-chant.md` → Policies were all `undecided`. Compared on 2026-12-28 with `kamma/edits/common.md`, the general decisions, the IPC keys and the abbreviation list of the courses. A policy that goes against a rule is settled by the rule.

### Settled

"Decision" is a row in `kamma/audit/decisions.md` → Many classes; the other sources are rules in `kamma/edits/common.md`.

| Policy | Rule or decision | Resulting form |
| --- | --- | --- |
| A5.1 | Grammar abbreviations (`1st` in the list); IPC keys | against the policy: `pr.1st.sg`, `pr.3rd.sg`; not `pr.1.sg` |
| A5.2 | Grammar abbreviations (names `instr`) | against the policy: `instr`; not `ins`, `inst` |
| A5.3 | Grammar abbreviations (`reflx` in the list); decision 2026-12-02, verb tags | `reflx` after tense or mood: `imp.reflx.1st.pl`; not `refl` |
| A5.4 | Grammar abbreviations; decision 2026-12-27, small words | `emph` |
| A5.5 | Grammar abbreviations | `pr` |
| A5.6 | Grammar abbreviations | full tags with dots: `masc.nom.sg`, `nt.instr.sg` |
| A5.7 | Form of the parts (gender without a full stop) | `masc`, not `masc.` |
| A5.8 | decision 2026-12-27, passive and causative (POS `verb`, the rest in the grammar cell) | `verb`, `imp.reflx.2nd.sg` |
| A5.9 | decision 2026-12-27, passive and causative | `verb`, `pr.pass.3rd.sg`; participles `prp pass`, `prp caus` |
| A5.10 | decisions 2026-12-02, `na`; 2026-12-27, small words, indeclinable used as an adverb, numerals | POS `ind`, the word in the grammar cell; a numeral is `card` |
| A5.11 | decision 2026-12-27, indeclinable used as an adverb | `ind`, `adv`; the origin may follow: `adv (loc.sg)`, `adv (ger)` |
| A5.12 | Form of the parts | `fem.nom.pl`, with dots |
| D3 | AGENTS.md → Project Principles, Reserved ` / ` | no `<br>`; alternatives ` / or / `. No `<br>` is left in the pages. |
| D4 | decision 2026-12-27, POS of participles used as noun or adjective; Parts of sandhi and compounds (for `v + pn`) | `noun` or `adj` if DPD has that headword, otherwise `pp (as noun)`, `pp (as adj)`; two words in one: `sandhi` with part rows |
| B11.2 | Grammar abbreviations; decision 2026-12-02, verb tags | against the policy: the reflexive tag stays, as `reflx` |
| B11.3 | Form of the parts | against the policy: a first part in dictionary form keeps its gender (`masc`); a declined part has its full tag; only `pp` and `adj` have none |
| B11.4 | decision 2026-12-27, passive and causative (`verb`, `abs (caus)`); IPC keys | against the policy: POS `verb`, grammar `abs` or `ger`; which of the two: decision 2026-12-25, pubbakiriyā forms |
| BP1 | decision 2026-12-27, indeclinable used as an adverb | `ind`, `adv` |
| BP2 | decision 2026-12-27, small words | `ca`, `vā`, `pana`: `ind`, `conj` |
| BP3 | decision 2026-12-27, small words | `eva`, `kho`, `hi`: `ind`, `emph`; `api` by its meaning |
| BP6 | decision 2026-12-26, label `interr` (indeclinable question words) | `ind`, `interr`: `kacci`, `nu kho`, `kiṃ` "why" |
| BP8 | decision 2026-12-27, numerals | `card`; `eka` "a certain", "alone", "same" is `adj` |
| D5 | decision 2026-12-28, bold Pāḷi lines | Pāḷi chant lines plain; titles stay bold |
| D8 | decision 2026-12-28, quotation marks and apostrophes | straight, `"…"`, `'…'` only inside another quotation; a missing or unbalanced mark is an English fix |
| BP4 | decision 2026-12-28, exclamations | `handa`, `namo`: `ind`, `excl`; `vata`, `addhā`: `emph` or `excl` by the gloss |
| BP5 | decision 2026-12-28, prepositions | `ind`, `prep`; `yāva` without a case `adv` |
| BP7 | decision 2026-12-28, fused words | `sandhi` with an apostrophe and part rows, also `y'eva` |

### Open

None.

## Units

A unit gets its file, and a link here, at its first audit. Open rows per unit: `grep -cE '^\| [a-z0-9.-]+-[0-9]+ [A-I]' kamma/audit/units/*.md`.

### Suttas

| Unit | Source | Last audit (date, model, commit; old rows: taken over + dropped = deleted) | Last applied |
| --- | --- | --- | --- |
| mn107 | [mn-107-ganakamoggallanasuttam.md](../../../docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md) | — | — |
| sn12 | [nidana-samyutta-sn-12.md](../../../docs/6-pali-class/suttas/nidana-samyutta-sn-12.md) | — | — |
| sn22.12 | [22-12.md](../../../docs/6-pali-class/suttas/sn-22/22-12.md) | — | — |
| sn22.18 | [22-18.md](../../../docs/6-pali-class/suttas/sn-22/22-18.md) | — | — |
| sn22.23 | [22-23.md](../../../docs/6-pali-class/suttas/sn-22/22-23.md) | — | — |
| sn22.24 | [22-24.md](../../../docs/6-pali-class/suttas/sn-22/22-24.md) | — | — |
| sn22.26 | [22-26.md](../../../docs/6-pali-class/suttas/sn-22/22-26.md) | — | — |
| sn22.28 | [22-28.md](../../../docs/6-pali-class/suttas/sn-22/22-28.md) | — | — |
| sn22.33 | [22-33.md](../../../docs/6-pali-class/suttas/sn-22/22-33.md) | — | — |
| sn22.58 | [22-58.md](../../../docs/6-pali-class/suttas/sn-22/22-58.md) | — | — |
| sn22.59 | [22-59.md](../../../docs/6-pali-class/suttas/sn-22/22-59.md) | — | — |
| sn22.63 | [22-63.md](../../../docs/6-pali-class/suttas/sn-22/22-63.md) | — | — |
| sn22.71 | [22-71.md](../../../docs/6-pali-class/suttas/sn-22/22-71.md) | — | — |
| sn22.78 | [22-78.md](../../../docs/6-pali-class/suttas/sn-22/22-78.md) | — | — |
| sn22.82 | [22-82.md](../../../docs/6-pali-class/suttas/sn-22/22-82.md) | — | — |
| sn22.94 | [22-94.md](../../../docs/6-pali-class/suttas/sn-22/22-94.md) | — | — |
| sn22.95 | [22-95.md](../../../docs/6-pali-class/suttas/sn-22/22-95.md) | — | — |
| sn22.102 | [22-102.md](../../../docs/6-pali-class/suttas/sn-22/22-102.md) | — | — |
| sn35.24 | [35-24.md](../../../docs/6-pali-class/suttas/sn-35/35-24.md) | — | — |
| sn35.28 | [35-28.md](../../../docs/6-pali-class/suttas/sn-35/35-28.md) | — | — |
| sn35.53 | [35-53.md](../../../docs/6-pali-class/suttas/sn-35/35-53.md) | — | — |
| sn35.60 | [35-60.md](../../../docs/6-pali-class/suttas/sn-35/35-60.md) | — | — |
| sn35.70 | [35-70.md](../../../docs/6-pali-class/suttas/sn-35/35-70.md) | — | — |
| sn35.85 | [35-85.md](../../../docs/6-pali-class/suttas/sn-35/35-85.md) | — | — |
| sn35.93 | [35-93.md](../../../docs/6-pali-class/suttas/sn-35/35-93.md) | — | — |
| sn35.118 | [35-118.md](../../../docs/6-pali-class/suttas/sn-35/35-118.md) | — | — |
| sn35.136 | [35-136.md](../../../docs/6-pali-class/suttas/sn-35/35-136.md) | — | — |
| sn35.228 | [35-228.md](../../../docs/6-pali-class/suttas/sn-35/35-228.md) | — | — |
| sn35.230 | [35-230.md](../../../docs/6-pali-class/suttas/sn-35/35-230.md) | — | — |
| sn35.232 | [35-232.md](../../../docs/6-pali-class/suttas/sn-35/35-232.md) | — | — |
| sn35.241 | [35-241.md](../../../docs/6-pali-class/suttas/sn-35/35-241.md) | — | — |
| sn35.246 | [35-246.md](../../../docs/6-pali-class/suttas/sn-35/35-246.md) | — | — |
| sn35.247 | [35-247.md](../../../docs/6-pali-class/suttas/sn-35/35-247.md) | — | — |
| sn43 | [asankhata-samyutta-sn-43.md](../../../docs/6-pali-class/suttas/asankhata-samyutta-sn-43.md) | — | — |
| sn45 | [maggasamyutta-samyutta-sn-45.md](../../../docs/6-pali-class/suttas/maggasamyutta-samyutta-sn-45.md) | — | — |
| sn46 | [bojjhangasamyutta-samyutta-sn-46.md](../../../docs/6-pali-class/suttas/bojjhangasamyutta-samyutta-sn-46.md) | — | — |
| sn47 | [satipatthana-samyutta-sn-47.md](../../../docs/6-pali-class/suttas/satipatthana-samyutta-sn-47.md) | — | — |
| sn56.1 | [56-1.md](../../../docs/6-pali-class/suttas/sn-56/56-1.md) | — | — |
| sn56.5 | [56-5.md](../../../docs/6-pali-class/suttas/sn-56/56-5.md) | — | — |
| sn56.7 | [56-7.md](../../../docs/6-pali-class/suttas/sn-56/56-7.md) | — | — |
| sn56.13 | [56-13.md](../../../docs/6-pali-class/suttas/sn-56/56-13.md) | — | — |
| sn56.21 | [56-21.md](../../../docs/6-pali-class/suttas/sn-56/56-21.md) | — | — |
| sn56.25 | [56-25.md](../../../docs/6-pali-class/suttas/sn-56/56-25.md) | — | — |
| sn56.27 | [56-27.md](../../../docs/6-pali-class/suttas/sn-56/56-27.md) | — | — |
| sn56.28 | [56-28.md](../../../docs/6-pali-class/suttas/sn-56/56-28.md) | — | — |
| sn56.29 | [56-29.md](../../../docs/6-pali-class/suttas/sn-56/56-29.md) | — | — |
| sn56.31 | [56-31.md](../../../docs/6-pali-class/suttas/sn-56/56-31.md) | — | — |
| sn56.33 | [56-33.md](../../../docs/6-pali-class/suttas/sn-56/56-33.md) | — | — |
| sn56.34 | [56-34.md](../../../docs/6-pali-class/suttas/sn-56/56-34.md) | — | — |
| sn56.37 | [56-37.md](../../../docs/6-pali-class/suttas/sn-56/56-37.md) | — | — |
| sn56.38 | [56-38.md](../../../docs/6-pali-class/suttas/sn-56/56-38.md) | — | — |
| sn56.42 | [56-42.md](../../../docs/6-pali-class/suttas/sn-56/56-42.md) | — | — |
| sn56.44 | [56-44.md](../../../docs/6-pali-class/suttas/sn-56/56-44.md) | — | — |
| sn56.47 | [56-47.md](../../../docs/6-pali-class/suttas/sn-56/56-47.md) | — | — |
| sn56.49 | [56-49.md](../../../docs/6-pali-class/suttas/sn-56/56-49.md) | — | — |

### Per pages

| Unit | Source | Last audit (date, model, commit; old rows: taken over + dropped = deleted) | Last applied |
| --- | --- | --- | --- |
| anumodana | [word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md](../../../docs/6-pali-class/sbs-per-analysis/word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md) | — | — |
| per-01 | [per-01-dedication-of-offerings.md](../../../docs/6-pali-class/sbs-per-analysis/per-01-dedication-of-offerings.md) | — | — |
| per-02 | [per-02-preliminary-homage.md](../../../docs/6-pali-class/sbs-per-analysis/per-02-preliminary-homage.md) | — | — |
| per-03 | [per-03-homage-to-the-buddha.md](../../../docs/6-pali-class/sbs-per-analysis/per-03-homage-to-the-buddha.md) | — | — |
| per-04 | [per-04-homage-to-the-dhamma.md](../../../docs/6-pali-class/sbs-per-analysis/per-04-homage-to-the-dhamma.md) | — | — |
| per-05 | [per-05-homage-to-the-sangha.md](../../../docs/6-pali-class/sbs-per-analysis/per-05-homage-to-the-sangha.md) | — | — |
| per-06 | [per-06-salutation-to-the-triple-gem.md](../../../docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md) | — | — |
| per-07 | [per-07-the-buddhas-first-exclamation.md](../../../docs/6-pali-class/sbs-per-analysis/per-07-the-buddhas-first-exclamation.md) | — | — |
| per-08 | [per-08-respect-for-the-dhamma.md](../../../docs/6-pali-class/sbs-per-analysis/per-08-respect-for-the-dhamma.md) | — | — |
| per-09 | [per-09-going-to-true-and-false-refuges.md](../../../docs/6-pali-class/sbs-per-analysis/per-09-going-to-true-and-false-refuges.md) | — | — |
| per-10 | [per-10-the-patimokkha-exhortation.md](../../../docs/6-pali-class/sbs-per-analysis/per-10-the-patimokkha-exhortation.md) | — | — |
| per-11 | [per-11-the-three-characteristics.md](../../../docs/6-pali-class/sbs-per-analysis/per-11-the-three-characteristics.md) | — | — |
| per-12 | [per-12-the-burdens.md](../../../docs/6-pali-class/sbs-per-analysis/per-12-the-burdens.md) | — | — |
| per-13 | [per-13-from-the-elder-ratthapala.md](../../../docs/6-pali-class/sbs-per-analysis/per-13-from-the-elder-ratthapala.md) | — | — |
| per-14 | [per-14-from-the-elder-parapariya.md](../../../docs/6-pali-class/sbs-per-analysis/per-14-from-the-elder-parapariya.md) | — | — |
| per-15 | [per-15-on-protection.md](../../../docs/6-pali-class/sbs-per-analysis/per-15-on-protection.md) | — | — |
| per-16 | [per-16-miscellaneous-verses.md](../../../docs/6-pali-class/sbs-per-analysis/per-16-miscellaneous-verses.md) | — | — |
| per-17 | [per-17-a-single-excellent-night.md](../../../docs/6-pali-class/sbs-per-analysis/per-17-a-single-excellent-night.md) | — | — |
| per-18 | [per-18-setting-in-motion-the-wheel-of-dhamma.md](../../../docs/6-pali-class/sbs-per-analysis/per-18-setting-in-motion-the-wheel-of-dhamma.md) | — | — |
| per-19 | [per-19-anupubba-sikkha.md](../../../docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md) | — | — |
| per-20 | [per-20-requisites-for-awakening.md](../../../docs/6-pali-class/sbs-per-analysis/per-20-requisites-for-awakening.md) | — | — |
| per-21 | [per-21-the-seven-factors-of-awakening.md](../../../docs/6-pali-class/sbs-per-analysis/per-21-the-seven-factors-of-awakening.md) | — | — |
| per-22 | [per-22-the-noble-eightfold-path.md](../../../docs/6-pali-class/sbs-per-analysis/per-22-the-noble-eightfold-path.md) | — | — |
| per-23 | [per-23-mindfulness-of-breathing.md](../../../docs/6-pali-class/sbs-per-analysis/per-23-mindfulness-of-breathing.md) | — | — |
| per-24 | [per-24-dependent-origination.md](../../../docs/6-pali-class/sbs-per-analysis/per-24-dependent-origination.md) | — | — |
| per-25 | [per-25-the-dhamma-in-brief.md](../../../docs/6-pali-class/sbs-per-analysis/per-25-the-dhamma-in-brief.md) | — | — |
| per-26 | [per-26-the-four-great-references.md](../../../docs/6-pali-class/sbs-per-analysis/per-26-the-four-great-references.md) | — | — |
| per-27 | [per-27-principles-of-cordiality.md](../../../docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md) | — | — |
| per-28 | [per-28-principles-of-non-decline.md](../../../docs/6-pali-class/sbs-per-analysis/per-28-principles-of-non-decline.md) | — | — |
| per-29 | [per-29-striving-according-to-the-dhamma.md](../../../docs/6-pali-class/sbs-per-analysis/per-29-striving-according-to-the-dhamma.md) | — | — |
| per-30 | [per-30-the-buddhas-final-instruction.md](../../../docs/6-pali-class/sbs-per-analysis/per-30-the-buddhas-final-instruction.md) | — | — |
| per-31 | [per-31-the-four-requisites.md](../../../docs/6-pali-class/sbs-per-analysis/per-31-the-four-requisites.md) | — | — |
| per-32 | [per-32-the-repulsiveness-of-food.md](../../../docs/6-pali-class/sbs-per-analysis/per-32-the-repulsiveness-of-food.md) | — | — |
| per-33 | [per-33-universal-well-being.md](../../../docs/6-pali-class/sbs-per-analysis/per-33-universal-well-being.md) | — | — |
| per-34 | [per-34-the-divine-abidings.md](../../../docs/6-pali-class/sbs-per-analysis/per-34-the-divine-abidings.md) | — | — |
| per-35 | [per-35-five-subjects-for-frequent-recollection.md](../../../docs/6-pali-class/sbs-per-analysis/per-35-five-subjects-for-frequent-recollection.md) | — | — |
| per-36 | [per-36-ten-subjects-for-frequent-recollection-by-one-who-has-gone-forth.md](../../../docs/6-pali-class/sbs-per-analysis/per-36-ten-subjects-for-frequent-recollection-by-one-who-has-gone-forth.md) | — | — |
| per-37 | [per-37-the-thirty-two-parts.md](../../../docs/6-pali-class/sbs-per-analysis/per-37-the-thirty-two-parts.md) | — | — |
| per-38 | [per-38-recollection-of-impermanence.md](../../../docs/6-pali-class/sbs-per-analysis/per-38-recollection-of-impermanence.md) | — | — |
| per-39 | [per-39-dhammacakkappavattana-sutta.md](../../../docs/6-pali-class/sbs-per-analysis/per-39-dhammacakkappavattana-sutta.md) | — | — |
| per-40 | [per-40-anatta-lakkhana-sutta.md](../../../docs/6-pali-class/sbs-per-analysis/per-40-anatta-lakkhana-sutta.md) | — | — |
| per-41 | [per-41-aditta-pariyaya-sutta.md](../../../docs/6-pali-class/sbs-per-analysis/per-41-aditta-pariyaya-sutta.md) | — | — |
| per-42 | [per-42-yatha-vari-vaha.md](../../../docs/6-pali-class/sbs-per-analysis/per-42-yatha-vari-vaha.md) | — | — |
| per-43 | [per-43-ratanattayanubhavadi-gatha.md](../../../docs/6-pali-class/sbs-per-analysis/per-43-ratanattayanubhavadi-gatha.md) | — | — |
| per-44 | [per-44-bhojana-dananumodana.md](../../../docs/6-pali-class/sbs-per-analysis/per-44-bhojana-dananumodana.md) | — | — |
| per-45 | [per-45-culla-mangala-cakka-vala.md](../../../docs/6-pali-class/sbs-per-analysis/per-45-culla-mangala-cakka-vala.md) | — | — |
| per-46 | [per-46-aggappasada-sutta-gatha.md](../../../docs/6-pali-class/sbs-per-analysis/per-46-aggappasada-sutta-gatha.md) | — | — |
| per-47 | [per-47-kala-dana-sutta-gatha.md](../../../docs/6-pali-class/sbs-per-analysis/per-47-kala-dana-sutta-gatha.md) | — | — |
| per-48 | [per-48-so-attha-laddho.md](../../../docs/6-pali-class/sbs-per-analysis/per-48-so-attha-laddho.md) | — | — |
| per-49 | [per-49-deva-aradhanai.md](../../../docs/6-pali-class/sbs-per-analysis/per-49-deva-aradhanai.md) | — | — |
| per-50 | [per-50-sarana-gamana-patho.md](../../../docs/6-pali-class/sbs-per-analysis/per-50-sarana-gamana-patho.md) | — | — |
| per-51 | [per-51-nama-kara-siddhi-gatha.md](../../../docs/6-pali-class/sbs-per-analysis/per-51-nama-kara-siddhi-gatha.md) | — | — |
| [per-52](per-52.md) | [per-52-namo-kara-atthaka.md](../../../docs/6-pali-class/sbs-per-analysis/per-52-namo-kara-atthaka.md) | 2026-12-28, Opus 5.6, 62c51be8; 13 + 1 = 14 | — |
| per-53 | [per-53-mangala-sutta.md](../../../docs/6-pali-class/sbs-per-analysis/per-53-mangala-sutta.md) | — | — |
| per-54 | [per-54-ratana-sutta.md](../../../docs/6-pali-class/sbs-per-analysis/per-54-ratana-sutta.md) | — | — |
| per-55 | [per-55-karaniya-metta-sutta.md](../../../docs/6-pali-class/sbs-per-analysis/per-55-karaniya-metta-sutta.md) | — | — |
| per-56 | [per-56-khandha-parittam.md](../../../docs/6-pali-class/sbs-per-analysis/per-56-khandha-parittam.md) | — | — |
| per-57 | [per-57-buddha-dhamma-sangha-guna.md](../../../docs/6-pali-class/sbs-per-analysis/per-57-buddha-dhamma-sangha-guna.md) | — | — |
| per-58 | [per-58-yan-kinci-ratanam-loke.md](../../../docs/6-pali-class/sbs-per-analysis/per-58-yan-kinci-ratanam-loke.md) | — | — |
| per-59 | [per-59-bojjhanga-parittam.md](../../../docs/6-pali-class/sbs-per-analysis/per-59-bojjhanga-parittam.md) | — | — |
| per-60 | [per-60-abhaya-parittam.md](../../../docs/6-pali-class/sbs-per-analysis/per-60-abhaya-parittam.md) | — | — |
| per-61 | [per-61-devata-uyyojana-gatha.md](../../../docs/6-pali-class/sbs-per-analysis/per-61-devata-uyyojana-gatha.md) | — | — |
| per-62 | [per-62-jaya-mangala-attha-gatha.md](../../../docs/6-pali-class/sbs-per-analysis/per-62-jaya-mangala-attha-gatha.md) | — | — |
| per-63 | [per-63-jaya-parittam.md](../../../docs/6-pali-class/sbs-per-analysis/per-63-jaya-parittam.md) | — | — |
| per-64 | [per-64-bhavatu-sabba-mangalam.md](../../../docs/6-pali-class/sbs-per-analysis/per-64-bhavatu-sabba-mangalam.md) | — | — |
| per-65 | [per-65-dhamma-sangani-matika.md](../../../docs/6-pali-class/sbs-per-analysis/per-65-dhamma-sangani-matika.md) | — | — |
| per-66 | [per-66-vipassana-bhumi-patho.md](../../../docs/6-pali-class/sbs-per-analysis/per-66-vipassana-bhumi-patho.md) | — | — |
| per-67 | [per-67-patthana-matika-patho.md](../../../docs/6-pali-class/sbs-per-analysis/per-67-patthana-matika-patho.md) | — | — |
| per-68 | [per-68-adasi-me-adi-gatha.md](../../../docs/6-pali-class/sbs-per-analysis/per-68-adasi-me-adi-gatha.md) | — | — |
| per-69 | [per-69-pamsu-kula.md](../../../docs/6-pali-class/sbs-per-analysis/per-69-pamsu-kula.md) | — | — |
| per-70 | [per-70-sharing-and-aspirations.md](../../../docs/6-pali-class/sbs-per-analysis/per-70-sharing-and-aspirations.md) | — | — |
| per-71 | [per-71-sharing-of-all-merits.md](../../../docs/6-pali-class/sbs-per-analysis/per-71-sharing-of-all-merits.md) | — | — |
| per-72 | [per-72-sharing-of-merits-with-the-departed.md](../../../docs/6-pali-class/sbs-per-analysis/per-72-sharing-of-merits-with-the-departed.md) | — | — |
| per-73 | [per-73-sharing-of-merits-with-the-devas.md](../../../docs/6-pali-class/sbs-per-analysis/per-73-sharing-of-merits-with-the-devas.md) | — | — |
| per-74 | [per-74-the-highest-honour-and-aspirations.md](../../../docs/6-pali-class/sbs-per-analysis/per-74-the-highest-honour-and-aspirations.md) | — | — |
| post-patimokkha | [post-patimokkha.md](../../../docs/6-pali-class/sbs-per-analysis/post-patimokkha.md) | — | — |
| pubbakicca | [pubbakicca-analysis.md](../../../docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md) | — | — |

### Pātimokkha

| Unit | Source | Last audit (date, model, commit; old rows: taken over + dropped = deleted) | Last applied |
| --- | --- | --- | --- |
| [patimokkha](patimokkha.md) | [patimokkha_word_by_word.tsv](../../../data/patimokkha_word_by_word.tsv) | 2026-12-30, Opus 5.6, 18adc85a; 660 + 5 = 665 | — |

## What was checked, and what was not

- per-52: the Pāḷi was not compared with a printed edition; the English of the word `omāty'āraddhassa` rests on one published translation (Dhammatalks, *A Chanting Guide*); built site, PDF and DOCX not looked at. The audit ran before the notation scripts, so the unit file lists `ins`, persons and part rows itself.
- patimokkha: the Pāḷi was not compared with a printed edition; eight disputed readings were looked up in CST, the rest was not. The sentence, commentary and variant columns were checked only by script and for the old rows. The generated pages, the Anki deck, PDF and DOCX were not looked at. The audit ran before the notation scripts and while #31 was open, so its line numbers move when either changes the TSV.

When an audit has run, write here what it did not check (e.g. Pāḷi readings against an edition, the built site, PDF and DOCX).
