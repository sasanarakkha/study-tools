# Audit of the website English and site structure (Issue #19)

Date: 2026-11-12. Scope: English grammar, spelling, punctuation and clarity, plus site defects (links, nav, headings, raw HTML, stray files), in the 90 in-scope `.md` files under `docs/`. Review only; no file in `docs/`, `mkdocs.yaml` or `scripts/` was edited.

**Excluded** (comment on issue #19 and owner decision): `docs/6-pali-class/bhikkhu-patimokkha/`, `docs/6-pali-class/sbs-per-analysis/`, `docs/6-pali-class/suttas/` (already audited in `kamma/audit/*-audit/`), `docs/6-pali-class/advanced/` (unpublished draft), and `docs/6-pali-class/draft-advanced-pali-course.md` (still being edited).

**Evidence** (git-ignored, in `temp/site-audit/`): `files.txt` (the 90 files), `languagetool.tsv` (689 rows), `build.log` (build succeeds, 0 warnings), `find_unseparated_lists.py` and `check_links.py` (the scripts behind findings 70 and 71, both applied 2026-11-26), `suspect-urls-status.txt` (HTTP status of 55 release-download and DPD links), `triage.tsv` (a disposition for every LanguageTool row).

## Status: closed 2026-12-30

Nothing is open. Most findings were applied on 2026-11-26. On 2026-12-30 the owner approved the ones scored 8/10 or higher and dropped the rest, including the follow-ups; the full text of the removed findings is in git history.

## Coverage

All 90 files were read. "Full" means every line was read; "prose only" means the page is a code listing (an Anki template or field list) and only the text outside the code block was checked.

| Folder | Files | Read |
|---|---|---|
| `docs/` (top level: `.header.md`, `index.md`, `1-pre-pali-study.md`, `2-sbs-book.md`, `3-patimokkha.md`, `7-notebook-lm.md`) | 6 | Full |
| `docs/4-dictionaries/` (`.header.md`, `index.md`, `1-sbs-pali-dictionary.md`, `2-ru-pali-dictionary.md`, `3-ta-pali-dictionary copy.md`) | 5 | Full |
| `docs/5-anki/` pages (`.header.md`, `index.md`, `3-patimokkha-learning.md`, `9-native.md`, `1-sbs/` ×2, `10-dps/` ×2, `2-patimokkha/` ×2, `4-vibhanga/` ×1, `5-dhp/` ×2, `6-suttas/` ×1, `7-daily_chants/` ×2, `8-parittas/` ×1, `general/` ×3, `other/` ×3) | 23 | Full (Russian pages: checked for site defects; their language is out of scope) |
| `docs/5-anki/field-lists/` (`index.md` full; 13 `field-list-*.md` prose only) | 14 | Full / prose only |
| `docs/5-anki/templates/` (`index.md` full; 34 template pages prose only) | 35 | Full / prose only |
| `docs/6-pali-class/` (`.header.md`, `index.md`, `1-pali-class-adv.md`, `2-patimokkha-class.md`, `atth-hoti.md`, `sbs-per-analysis.md`, `sbs-per-ex.md`) | 7 | Full |
| **Total** | **90** | |

**Not reviewed:** the English inside the Anki template code (field labels such as `Constr.:`; they must match the live Anki note types), and external links other than the 55 release-download and DPD links plus a handful that looked suspect (no full crawl, per the spec).

## Findings — Prose

### Decisions

1. **Spelling variety: American English.** Counted in the in-scope prose: American forms 26 (`memorization` 11, `memorizing` 4, `synchronize` 2, `specialized` 2, `labeled` 2, `realizing`/`realization` 2, `organized`, `generalized`, `analyzed`); British forms 6 (`honour` 5, `analysed` 1). All five `honour` are inside chant translations or SBS Recitations chapter titles, which quote the book and stay as they are. The only British form to change is `analysed`, in finding 47 (applied 2026-11-26). LanguageTool already runs in `en-US`.
   - Category: Prose / consistency. Confidence: high.
   - Proposed: adopt American English for site prose; leave quoted book text alone.

2. **Pāli / Pāḷi and Pātimokkha / Pāṭimokkha: no blanket change.** In-scope prose has `Pāli` 69, `Pāḷi` 38, `Pali` 15 (most of these inside Anki deck names or search strings, which must stay), `Pātimokkha` 22, `Pāṭimokkha` 10, `Patimokkha` 3. `Pāḷi` is fixed inside proper names (*SBS Pāḷi-English Recitations*, *Digital Pāḷi Dictionary*), and the `Pātimokkha`/`Pāṭimokkha` split follows the source each page cites. Unifying them would touch 100+ lines, nav titles and generated pages, for no gain in clarity.
   - Category: Prose / consistency. Confidence: medium.
   - Proposed: no change. Only the unaccented `Pali` in English prose is fixed (findings 18 and 38, applied 2026-11-26).

### Site checks with nothing to fix

- **Build warnings:** none. `temp/site-audit/build.log` has 0 `WARNING` lines; the coloured banner at the top is an upstream Material for MkDocs notice about MkDocs 2.0, not a warning about this site.
- **Nav vs files:** every nav entry in `mkdocs.yaml` points at an existing file (the nav is generated from digit-prefixed files). In-scope pages not in the nav are reached by links, except a few orphan pages.
- **Internal links and anchors:** `temp/site-audit/check_links.py` found no link to a missing file and no bad anchor. The only internal anchor link, `csv-update.md:41` → `updating.md#removing-outdated-words`, resolves. The script's only other output is the 75 empty links `[…]()` in `sbs-per-ex.md`.
- **Release downloads:** 49 of the 55 release-download and DPD links return 200. The 404s are in finding 72 (applied 2026-11-26), finding 73 and the four `other/` downloads.

## Triage summary (LanguageTool)

`temp/site-audit/languagetool.tsv` has **689** data rows. Every row has a disposition in `temp/site-audit/triage.tsv` (columns: TSV row number, file, line, rule, matched text, disposition).

| Disposition | Rows |
|---|---|
| **Accepted** (merged into findings 8, 11, 15, 16, 20, 21, 27, 29, 31, 37, 43, 45, 47, 48, 51, 54–56, 58, 60–62, 64, 67; all applied 2026-11-26 except 56 and 64) | 38 |
| Dropped: Pāḷi word or Pāḷi compound | 299 |
| Dropped: proper name or product name (Anki, AnkiWeb, MDict, GoldenDict, SuttaCentral, Ajahn, Bhante, …) | 131 |
| Dropped: Buddhist English loanword (suttas, devas, kamma, almsfood, uposatha, …) | 43 |
| Dropped: file name, extension, URL or code (`apkg`, `csv`, `sbs-per-analysis`, `href`, …) | 103 |
| Dropped: duplicate in a generated `index.md` (counted on its `.header.md`) | 13 |
| Dropped: whitespace with no visible effect (list indentation, line-break spaces, `nl2br`) | 25 |
| Dropped: quoted SBS book text (chant translations, chapter titles) | 4 |
| Dropped: inside an HTML comment (not rendered) | 3 |
| Dropped: non-English text (Russian) | 18 |
| Dropped: style suggestion, not an error | 12 |
| **Total** | 689 |

## Implementation check

Applied 2026-12-30:

- 40, 41: `9-native.md`, shorter sentence and swapped deck labels (checked against the CSV contents).
- 53: `1-pali-class-adv.md`, wording.
- 68: `atth-hoti.md` removed instead of edited. The owner moved the topic to dpd-pali-courses, `docs/bpc/class_4/13_atthi_hoti.md`, which is a new version without the faulty wording.
- 73: dead BPS link replaced with the Internet Archive copy on both pages.
- 74: Tamil page renamed to `3-ta-pali-dictionary.md`; its URL changed.
- 80: Paritta and Russian deck templates added to the templates index.
- 85: title of `sbs-daily-chanting-text.md`.
- Follow-up: typos in `1-ru-pali-vocab.md` and `ru-test.md`, and `.csv` instead of `.apkg` in the CSV import steps.

78 and 79 were already fixed. Dropped: 3, 7, 35, 46, 56, 63, 64, 66, 77, 81.

## How to repeat this audit

1. **List the pages:** `find docs -name '*.md' | grep -v -E '/bhikkhu-patimokkha/|/sbs-per-analysis/|/6-pali-class/suttas/|/6-pali-class/advanced/|draft-advanced-pali-course' | sort > temp/site-audit/files.txt` (the excluded folders have their own audits or are drafts).
2. **Collect evidence:** `tr '\n' '\0' < temp/site-audit/files.txt | xargs -0 uv run scripts/grammar_check.py --report temp/site-audit/languagetool.tsv`, then `uv run mkdocs build`.
3. **Read every page.** LanguageTool finds little: 38 of its 689 rows were real errors here, the rest mostly Pāḷi words and names. Most real problems were grammar and wording it does not catch.
4. **Check by script or by hand what LanguageTool cannot see:** a list without a blank line before it (shown as plain text), links that open the wrong page (`../../index.md` from a sub-sub-folder is the home page), download links that return 404, and file names that dpd-db also uses (`AGENTS.md` → Files Used by dpd-db).
5. **Score each finding from 1 to 10.** Show the owner one short table with only the 8+ ones and drop the rest. A list of 80 findings does not get read.
6. **Apply only the approved ones**, check that no Pāḷi word changed, regenerate the index pages and nav, and build.
