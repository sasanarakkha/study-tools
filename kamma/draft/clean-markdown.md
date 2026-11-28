# Draft 7: clean Markdown in study-tools, with the reserved ` / ` line break in table cells

**Created:** 2026-11-28 · **Run with:** kamma thread in study-tools (`/kamma:1-plan`) · **Model to copy:** `../../dpd-pali-courses` → `AGENTS.md` → Project Principles (Reserved ` / `), `kamma/tech.md` → Clean markup conventions, `tools/clean_markup.py`, `tools/markup_hook.py`, `scripts/convert_br_markup.py`

## Problem

- **Both repos have the same rule.** AGENTS.md → Project Principles → Clean Markdown Sources says "NEVER use raw HTML" in `.md` sources.
- **The courses repo follows it.** Its six course folders hold no raw `<br>`. A line break in a table cell is written as a spaced slash `A / B`, and the build turns it into a line break for web, PDF and DOCX (`stack_table_cells`).
- **Study-tools does not follow it yet.** The sources still have raw HTML, almost all of it `<br>` in table cells.

## Survey (2026-11-28, `docs/`, outside fenced and inline code)

30 files, 1,028 HTML tags or entities:

| What | Count | Where |
| --- | --- | --- |
| `<br>` in a table row | 1,021 | 26 files; 930 of the tags are in `docs/6-pali-class/draft-advanced-pali-course.md` (7,540 lines, linked from `1-pali-class-adv.md`). Next: `suttas/mn-107-ganakamoggallanasuttam.md` (16), `suttas/sn-35/35-247.md` (9), `advanced/apc-key-to-idioms.md` (8). Typical cell: `kammadhāraya\><br>bahubbīhi` |
| `<br>` in a paragraph | 2 | `sbs-per-analysis/pubbakicca-analysis.md`, the bold "When the preliminary duty has been completed…" paragraph: `…Uposatha;<br>(or)<br>since today…` |
| `<a …>` | 1 link | `5-anki/other/reading-common-pali-phrases.md`: `Spot a mistake? <a class="link" href="">Fix it here</a>` (empty `href`) |
| `&amp;` | 3 | inside Google Form URLs (`viewform?usp=pp_url&amp;entry…`) in `5-anki/4-vibhanga/1-vibhanga.md`, `5-dhp/1-dhp-vocab.md`, `8-parittas/1-parittas.md` |

Out of scope:
- The HTML in `docs/5-anki/templates/*.md` is inside fenced code blocks: it shows the Anki card source and is content, not markup.
- The `copyright:` line in `mkdocs.yaml` is site config, not a source page.

**Conflicts with the new rule.** Six table rows already use a spaced ` / ` as an inline separator. Under the rule these would become line breaks, so each one needs a decision first:

- `bhikkhu-patimokkha/004-pa-2.md`: `√rāj + a + āno / rāja + āno`
- `advanced/apc-key-to-exercises-40-50.md`: `then, also, and so, after that / but, rather, even`; `of / when a certain, a single`; `of / when Solitary Buddha`; `of / when bathing, taking a bath`
- `sbs-per-analysis/per-54-ratana-sutta.md`: `with / by the Tathāgata, Thus-Gone One.`

The courses repo writes alternatives in a cell as ` / or / ` (`masc.nom.pl / or / masc.acc.pl`), which renders as three lines; a tight slash (`of/when`) stays inline.

## Design (follow the courses repo)

1. **Rule.** Add the reserved ` / ` principle to S `AGENTS.md` → Project Principles, worded like the courses one. Scope: the folders where it applies (decision below).
2. **Transform: link, don't copy.** `stack_table_cells` in `../../dpd-pali-courses/tools/clean_markup.py` is pure and has no imports. Link it into S as `tools/clean_markup.py` (relative symlink, as with `kamma/edits/scripts`). The file also holds `mark_attributions`; S just does not call it unless it adopts that rule too.
3. **Web.** Call `stack_table_cells(markdown, "<br>")` from an S MkDocs hook for pages in the scoped folders: a new local `tools/markup_hook.py` (the folder list differs from the courses one), or a few lines in an existing hook. Register it in `mkdocs.yaml` → `hooks`.
4. **PDF and DOCX.** `scripts/generate_pdfs.py` and `scripts/generate_docx.py` must stack the cells as well. PDF: `<br>`. DOCX: a real `<w:br/>` through an openxml snippet, as the courses' `generate_docx.aggregate_markdown` does. Check what each script does with `<br>` today: `generate_pdfs.py` already rewrites `<br>` runs before tables.
5. **Convert the sources.** `<br>` in a table row → ` / `. `../../dpd-pali-courses/scripts/convert_br_markup.py` does this for the courses, but its `FOLDERS` are hard-coded. Either reuse it with a folder argument (a change in the courses repo) or write a small S script. Resolve the six conflicts first, or the conversion and the old separators mix.
6. **Record.** S `kamma/tech.md`: a "Clean markup conventions" section, as in the courses repo. README: register the conversion script only if it is meant to be run again.

## Owner decisions needed

- **Scope folders:** all of `docs/6-pali-class/`, or only some subfolders? Should `5-anki/` pages count too (they have no table `<br>`)?
- **The six conflicts:** tight slash, ` / or / `, or another wording, case by case.
- **`pubbakicca-analysis.md` paragraph:** split it into separate lines, or rewrite "(or)" inline. Data preservation: the words stay.
- **Empty `<a class="link" href="">`:** check whether a hook or script fills the link. If nothing does, make it a Markdown link to a real target, or decide what to do with it.
- **`&amp;` in URLs:** keep as is (it works in a link), or write a plain `&`.
- **Right-aligned attribution `— `:** adopt it now as well? No S line starts with `— ` today, so there is nothing to convert.
- **`draft-advanced-pali-course.md`:** convert it with the rest, or leave it while it is a draft?

## Verification

- The survey scan (HTML outside fenced and inline code) reports 0, or only the items the owner chose to keep.
- Text check: after the conversion, each changed file equals its old version with `<br>` in table rows replaced by ` / `. No other character changes.
- Web: `mkdocs build` passes; spot-check a converted table (e.g. `suttas/sn-35/35-247.md`) shows the two lines in the cell.
- PDF and DOCX: regenerate one affected volume; the cell shows two lines.
- `scripts/verify_key.py` and `scripts/epub_check.py` give the same findings as before.
- Tests for the new hook and the conversion (data output), per S AGENTS.md → Pre-Completion Validation.
