# Spec: clean Markdown sources and share common scripts with dpd-pali-courses

**GitHub issue:** [#27 Add testing scripts from pali course](https://github.com/sasanarakkha/study-tools/issues/27). Keep the number in the commit message and the finalize comment; close it at finalize.

This thread replaces `kamma/draft/clean-markdown.md`. The sibling repo dpd-pali-courses is at `../../dpd-pali-courses` from this repo's root.

## Overview

The issue asks for two things: adapt the courses' helper scripts, and keep `docs/` free of HTML. Your comment adds a third: symlink the common core. Most of the pipeline is already here. The main gap is `<br>` in table cells, which the courses write as a spaced slash (`A / B`) and turn into a line break at build time.

## Owner decisions (approved 2026-12-24)

1. **Scope of the ` / ` rule:** all of `docs/6-pali-class/` except `bhikkhu-patimokkha/`. Those pages are generated from the TSV, which thread #31 will edit and the dpd-db Anki deck reads. `5-anki/` has no `<br>` in tables.
2. **`draft-advanced-pali-course.md`:** convert it too. It holds 930 of the 1,021 table `<br>`.
3. **Five existing ` / ` separators in scope** would become line breaks. Tighten four: `of/when …` (three rows in `apc-key-to-exercises-40-50.md`) and `with/by the Tathāgata` (`per-54-ratana-sutta.md`). Leave `then, also, and so, after that / but, rather, even`, which reads well on two lines.
4. **`pubbakicca-analysis.md` bold paragraph:** put `(or)` inline and drop the two `<br>`. All words stay.
5. **`Fix it here` link** in `reading-common-pali-phrases.md`: its `href` is empty. Use the feedback form this page already links two lines above: `Spot a mistake? [Fix it here](https://docs.google.com/forms/d/1Z8Jjt0-E0HNX7ygABIzAcrChG23M3IOyoZGQ-EDRzXY/viewform?)`.
6. **`&amp;` in three form URLs:** write a plain `&`. **Two HTML comments** in `1-pali-class-adv.md`: keep them, because they hold hidden content.
7. **Sharing:** symlink `clean_markup.py`. `grammar_check.py` and `rewrite_english.py` are already shared, with the real files in this repo, so they are not touched (corrected 2026-12-24). Reasons are in `plan.md` under Architecture decisions.
8. **Two more courses checks apply here:** adopt `verify_roots.py` (root meanings against DPD) and `verify_pdf_content.py` (source words missing from the PDF). This thread makes the tools work and reports the findings. Correcting the Pātimokkha root meanings is a separate thread after #31, because both edit the same TSV.

## What it should do

- In scoped pages, a spaced ` / ` in a table row renders as a line break on the web, in PDF and in DOCX.
- No `<br>` remains in the `docs/` sources outside code blocks.
- Each shared script has one real file, and the other repo links to it.
- `AGENTS.md` in dpd-pali-courses lists the near-duplicate scripts and tells agents to suggest matching changes here after a serious change there (owner request, 2026-12-24).

## Verified facts (2026-12-24)

- `docs/` has 1,021 `<br>` in table rows and 2 in a paragraph, outside fenced and inline code. The HTML in `5-anki/templates` is Anki card source inside code blocks, so it is content.
- Already here: dead links, heading hierarchy, tables, indexes, mkdocs navigation, sutta link check, grammar check, English rewriting. `grammar_check.py` and `rewrite_english.py` in the courses repo are symlinks to the files here.
- **The draft missed this:** GitHub Actions checks out only this repo, so a symlink into `../dpd-pali-courses` is broken there. The site and PDF builds would fail on import.
- Both workflows already download `tools/printer.py` with `curl` before building. The same step can fetch `clean_markup.py`, which is on the courses' `main`.
- `generate_pdfs.py` and `generate_docx.py` do not handle ` / ` today. DOCX generation is switched off in CI, but the script still works locally.
- `scripts/verify_key.py` already treats `<br>` and ` / ` alike when it splits alternatives.
- Two cells have a stray `<br>` at the edge: one leading (draft course, `<br>sg`) and one trailing (`mn-107`). These are dropped, not turned into ` / `.

- Trial of `verify_roots.py`: `bhikkhu-patimokkha` has 649 findings, 616 of them wording (76 distinct pairs, e.g. `√sikkh` "train", DPD "learn, train"). `suttas` has 217 and `sbs-per-analysis` 27, nearly all because the script cannot read roots written with a middle dot (`√kar･7`).
- Trial of `verify_pdf_content.py`: no words missing in the existing `suttas` and `sbs-per-analysis` PDFs. It ignores words under 6 letters. Not run on the Pātimokkha PDF. Correction (2026-12-24, review): that result was void, see plan 4.5.
- The courses' `fixing_tables.py` adds nothing: on a copy of the three folders, the sampled changes were only spacing in empty cells, and `fix_pali_tables.py` has the same functions and more.

## Assumptions and uncertainties

- Tried on scratch copies (2026-12-24): the conversion, the SBS check and `verify_key.py` on converted text, a sample table through the PDF and DOCX paths, and the `verify_roots.py` middle-dot fix. Results are in `plan.md`.
- Not tried: the full site build with the new hook, and how whole PDF and DOCX files look.
- Confidence: 9/10.

## Constraints

- No words are lost from `docs/`. Sources stay free of HTML. No line numbers in kept documents.
- You confirm the look before the thread is archived. Pushing is yours, and a push that touches `docs/` deploys the site.

## Done when

- The scan finds no `<br>` in `docs/` outside code blocks, and the text comparison shows only the approved changes.
- The site builds, the verifiers give unchanged findings, and you have approved the look on web, PDF and DOCX.

## Not included

- `check_renumber`, `renumber_footnotes`, `rewrite_sutta_links`, `update_css`, `fixing_tables`, and the DOCX and numbering verifiers. They serve course exercises, footnotes and course outputs, or are already covered here. Only one page here has footnote definitions, and only one still has a `find.dhamma.gift` link.
- Correcting the root meanings that `verify_roots.py` reports.
- The right-aligned `— ` attribution rule, since no page here uses it.
- Merging the scripts that differ between the repos (PDF, DOCX, indexes, navigation).
