# Audit of the website English and site structure (Issue #19)

Date: 2026-11-12. Scope: English grammar, spelling, punctuation and clarity, plus site defects (links, nav, headings, raw HTML, stray files), in the 90 in-scope `.md` files under `docs/`. Review only; no file in `docs/`, `mkdocs.yaml` or `scripts/` was edited.

**Excluded** (comment on issue #19 and owner decision): `docs/6-pali-class/bhikkhu-patimokkha/`, `docs/6-pali-class/sbs-per-analysis/`, `docs/6-pali-class/suttas/` (already audited in `kamma/audit/*-audit/`), `docs/6-pali-class/advanced/` (unpublished draft), and `docs/6-pali-class/draft-advanced-pali-course.md` (still being edited).

**Evidence** (git-ignored, in `temp/site-audit/`): `files.txt` (the 90 files), `languagetool.tsv` (689 rows), `build.log` (build succeeds, 0 warnings), `find_unseparated_lists.py` and `check_links.py` (the scripts behind findings 70 and 71, both applied 2026-11-26), `suspect-urls-status.txt` (HTTP status of 55 release-download and DPD links), `triage.tsv` (a disposition for every LanguageTool row).

## How to use this report

- **Status 2026-11-26.** All high- and medium-confidence findings that still held at 8+ were applied and removed (numbers kept, so gaps are expected). The rows left need owner judgement: low confidence, owner input, URL rename, content deletion, or a medium row that scored below 8 on re-check.
- **Delete every finding you reject.** Every finding left in this file counts as approved and will be applied. You can edit the **Proposed** text of a finding you keep; the edited text is what gets applied.
- Findings marked **⚠ data/URL** delete content, rename a published page, or change a URL. Approve them only on purpose.
- Findings marked **Pāḷi** change the spelling of a Pāḷi word. Everything else leaves Pāḷi text unchanged.
- **Generated files.** `docs/index.md`, `docs/4-dictionaries/index.md`, `docs/5-anki/index.md` and `docs/6-pali-class/index.md` are rebuilt from the `.header.md` file in the same folder by `scripts/generate_indexes.py`, and the `mkdocs.yaml` nav is rebuilt from first headings by `scripts/generate_mkdocs_yaml.py` (both run in `scripts/web_preprocessing.sh`). Findings name the source file (`.header.md` or the page's first heading); the generated copies change when preprocessing runs.
- **Home page layout (added 2026-11-16, website restyle thread).** `tools/home_hook.py` builds the home page's hero and section cards from the rendered `docs/index.md`. It needs the `.header.md` text to keep one `#` heading, the `---` rule and the list of section links as the last list. If any of these is missing, the hook leaves the page unstyled (it removes no content). Finding 3 only changes a word, so it is safe.
- **Screenshots (added 2026-11-16).** `tools/dark_image_hook.py` shows a `name-d.png` twin in dark mode when one sits next to the image. A finding that renames or moves an image must move its `-d` twin as well. No finding here does.
- Line numbers are from the files as of commit `519a7ca` plus this thread's uncommitted changes (none in `docs/`).

## Coverage

All 90 files were read. "Full" means every line was read; "prose only" means the page is a code listing (an Anki template or field list) and only the text outside the code block was checked.

| Folder | Files | Read |
|---|---|---|
| `docs/` (top level: `.header.md`, `index.md`, `1-pre-pali-study.md`, `2-sbs-book.md`, `3-patimokkha.md`, `7-notebook-lm.md`) | 6 | Full |
| `docs/4-dictionaries/` (`.header.md`, `index.md`, `1-sbs-pali-dictionary.md`, `2-ru-pali-dictionary.md`, `3-ta-pali-dictionary copy.md`) | 5 | Full |
| `docs/5-anki/` pages (`.header.md`, `index.md`, `3-patimokkha-learning.md`, `9-native.md`, `1-sbs/` ×2, `10-dps/` ×2, `2-patimokkha/` ×2, `4-vibhanga/` ×1, `5-dhp/` ×2, `6-suttas/` ×1, `7-daily_chants/` ×2, `8-parittas/` ×1, `general/` ×3, `other/` ×3) | 23 | Full (Russian pages: checked for site defects; their language is out of scope, see Follow-ups) |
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

### Top level

3. `docs/.header.md:11` (generates `docs/index.md:11`) — capital letter mid-sentence.
   - Current: `We would greatly appreciate your [Feedback]`
   - Proposed: `We would greatly appreciate your [feedback]`
   - Category: Prose / capitalisation. Confidence: medium.

7. `docs/1-pre-pali-study.md:27` — missing full stop (the line above has one).
   - Current: `A more comprehensive index [can be found here](https://index.readingfaithfully.org)`
   - Proposed: `A more comprehensive index [can be found here](https://index.readingfaithfully.org).`
   - Category: Prose / punctuation. Confidence: low.

### Anki

35. `docs/5-anki/5-dhp/1-dhp-vocab.md:7` and `docs/5-anki/5-dhp/study-ways.md:3` — missing full stops.
    - Current (`1-dhp-vocab.md:7`): `[Dhammapada grammatical analysis](https://buddhism.lib.ntu.edu.tw/DLMBS/en/lesson/pali/lesson_pali3.jsp)`
    - Proposed: add `.` at the end of the line.
    - Current (`study-ways.md:3`): `in the Pāḷi and in [the analysis](https://buddhism.lib.ntu.edu.tw/DLMBS/en/lesson/pali/lesson_pali3.jsp)`
    - Proposed: add `.` at the end of the line.
    - Category: Prose / punctuation. Confidence: low.

40. `docs/5-anki/9-native.md:5` — wordy and hedged twice ("may potentially").
    - Current: `We are delighted to provide additional data for Russian at the moment, and we may potentially expand our language support to include other languages in the future.`
    - Proposed: `At the moment we provide additional data for Russian, and we may add other languages in the future.`
    - Category: Prose / clarity. Confidence: medium.

41. `docs/5-anki/9-native.md:12`, `:13` — the deck labels look swapped: the *common roots* CSV is labelled "Grammar Deck" and the *grammar* CSV "Common Roots Deck". Owner to confirm.
    - Current (`:12`): `[ru-common-roots.csv](https://github.com/sasanarakkha/study-tools/releases/latest/download/ru-common-roots.csv) (Grammar Deck; Grammar Note Type)`
    - Proposed (`:12`): `[ru-common-roots.csv](https://github.com/sasanarakkha/study-tools/releases/latest/download/ru-common-roots.csv) (Common Roots Deck)`
    - Current (`:13`): `[ru-grammar-pali-class-gramm.csv](https://github.com/sasanarakkha/study-tools/releases/latest/download/ru-grammar-pali-class-gramm.csv) (Common Roots Deck)`
    - Proposed (`:13`): `[ru-grammar-pali-class-gramm.csv](https://github.com/sasanarakkha/study-tools/releases/latest/download/ru-grammar-pali-class-gramm.csv) (Grammar Deck; Grammar Note Type)`
    - Category: Prose / accuracy. Confidence: medium.

46. `docs/5-anki/general/updating.md:19` — "up-to-date" is hyphenated only before a noun.
    - Current: `to stay up-to-date.`
    - Proposed: `to stay up to date.`
    - Category: Prose / punctuation. Confidence: low.

### Pāli classes

53. `docs/6-pali-class/1-pali-class-adv.md:11` — "do analysis of the book" is unclear.
    - Current: `It is recommended to do analysis of the SBS Pāḷi-English Recitations book together with the Anki deck.`
    - Proposed: `It is recommended to study the analysis of the SBS Pāḷi-English Recitations book together with the Anki deck.`
    - Category: Prose / clarity. Confidence: medium.

56. `docs/6-pali-class/1-pali-class-adv.md:37`, `:39`, `:41`, `:43`, `:53` — double spaces.
    - Current: `Compilation from  ` (two spaces)
    - Proposed: `Compilation from ` (one space)
    - Category: Prose / whitespace. Confidence: low (no visible effect; the browser collapses spaces).

63. `docs/6-pali-class/sbs-per-analysis.md:32`, `:36` and `docs/6-pali-class/sbs-per-ex.md:33`, `:37` — title case is inconsistent within the list.
    - Current: `[A single Excellent Night]` and `[Setting in Motion The Wheel of Dhamma]`
    - Proposed: `[A Single Excellent Night]` and `[Setting in Motion the Wheel of Dhamma]`
    - Category: Prose / capitalisation. Confidence: low (the SBS book's own capitalisation was not checked).

64. `docs/6-pali-class/sbs-per-analysis.md:114` and `docs/6-pali-class/sbs-per-ex.md:113` — missing comma and full stop; on `sbs-per-ex` the article doesn't fit a plural.
    - Current (`sbs-per-analysis.md:114`): `In addition there is an analysis of [Post Pātimokkha recitations](sbs-per-analysis/post-patimokkha.md)`
    - Proposed: `In addition, there is an analysis of [Post Pātimokkha recitations](sbs-per-analysis/post-patimokkha.md).`
    - Current (`sbs-per-ex.md:113`): `In addition there is a [Post Pātimokkha recitations]()`
    - Proposed: `In addition, there are [Post Pātimokkha recitations]().`
    - Category: Prose / punctuation. Confidence: low.

66. `docs/6-pali-class/atth-hoti.md:3` — says "suttas" twice in one sentence.
    - Current: `Based on the suttas, there is a distinction between **atthi** and **hoti** in the Pāḷi suttas.`
    - Proposed: `The Pāḷi suttas show a distinction between **atthi** and **hoti**.`
    - Category: Prose / clarity. Confidence: low.

68. `docs/6-pali-class/atth-hoti.md:63`, `:85` — "the provided sources" reads like text left over from an AI research tool; the reader was given no sources.
    - Current (`:63`): `The provided sources **do not support**`
    - Proposed (`:63`): `The suttas **do not support**`
    - Current (`:85`): `The sources clearly show`
    - Proposed (`:85`): `The suttas clearly show`
    - Category: Prose / clarity. Confidence: medium.

## Findings — Site

73. **Dead BPS link (HTTP 404)** in `docs/3-patimokkha.md:7` and `docs/5-anki/2-patimokkha/1-patimokkha-word-by-word.md:5`: `https://www.bps.lk/olib/bp/bp626s_Nyanatusita_Analysis-of-Bhikkhu-Patimokkha.pdf`. No replacement URL was found. **Needs input:** if the owner supplies a new URL, write it into the Proposed line below before approving; otherwise leave unticked.
    - Current: `https://www.bps.lk/olib/bp/bp626s_Nyanatusita_Analysis-of-Bhikkhu-Patimokkha.pdf`
    - Proposed: *(owner to supply)*
    - Category: Site / dead link. Confidence: high (that the link is dead).

74. **⚠ data/URL — the Tamil page's file name ends in " copy".** `docs/4-dictionaries/3-ta-pali-dictionary copy.md` is **not** a duplicate: it is the only Tamil page, and its text, images (`dict-grammar-ta.png`, `dict-ta-pali.png`) and downloads (`dpd+ta-*.zip`) differ from the Russian page. The space gives the published URL `4-dictionaries/3-ta-pali-dictionary%20copy/`. Nothing else in `docs/` links to it by name; the index and nav are generated from the file name.
    - Current: `docs/4-dictionaries/3-ta-pali-dictionary copy.md`
    - Proposed: `git mv "docs/4-dictionaries/3-ta-pali-dictionary copy.md" docs/4-dictionaries/3-ta-pali-dictionary.md`; the old URL stops working (the new one is `4-dictionaries/3-ta-pali-dictionary/`).
    - Category: Site / stray file name. Confidence: high.

77. **⚠ data — empty headings.** A `## Maintenance` heading with nothing under it closes three pages.
    - Current: `## Maintenance` at `docs/5-anki/10-dps/ru-test.md:26`, `docs/5-anki/other/reading-common-pali-phrases.md:53`, `docs/5-anki/other/sbs-anumodana.md:14`
    - Proposed: delete those three lines.
    - Category: Site / heading. Confidence: medium.

78. **Raw HTML with an empty link** in `docs/5-anki/other/reading-common-pali-phrases.md:22` (raw HTML is against the project's clean-Markdown rule, and `href=""` goes nowhere).
    - Current: `Spot a mistake? <a class="link" href="">Fix it here</a>`
    - Proposed: `Spot a mistake? [Fix it here](https://docs.google.com/forms/d/1Z8Jjt0-E0HNX7ygABIzAcrChG23M3IOyoZGQ-EDRzXY/viewform?)` (the feedback form already linked on line 20)
    - Category: Site / raw HTML, dead link. Confidence: medium.

79. **HTML entity in source URLs.** `&amp;` inside a Markdown URL. It renders the same as `&` (checked in the built HTML), but entities in sources break the clean-Markdown rule.
    - Current: `usp=pp_url&amp;entry.1433863141=` at `docs/5-anki/4-vibhanga/1-vibhanga.md:5`, `docs/5-anki/5-dhp/1-dhp-vocab.md:5`, `docs/5-anki/8-parittas/1-parittas.md:5`
    - Proposed: `usp=pp_url&entry.1433863141=`
    - Category: Site / raw HTML. Confidence: low.

80. **Template pages missing from the templates index.** `paritta-front.md`, `paritta-back.md`, `dps-front.md`, `dps-back.md` are published but nothing links to them. `field-lists/index.md:24` already lists Paritta.
    - Current (`docs/5-anki/templates/index.md:31`): `- Advanced Suttas: [Front](suttas-front.md)|[Back](suttas-back.md)`
    - Proposed: keep that line and add two lines after it:
      `- Paritta: [Front](paritta-front.md)|[Back](paritta-back.md)`
      `- Pāli (Russian deck): [Front](dps-front.md)|[Back](dps-back.md)`
    - Category: Site / orphan page. Confidence: medium (the label for the `dps` templates is a guess: their heading is just "Pāli", and `field-list-dps.md` has `ru_meaning` fields).

### Anki field-list and template pages

81. **Template page titles are lower case**, unlike `templates/index.md`, which names the same note types in title case.
    - Current → Proposed (heading line 1 only):
      - `class-back.md`, `class-front.md`: `pali class Vocab` → `Pāli Class Vocab`
      - `common-roots-back.md`, `common-roots-front.md`: `common roots` → `Common Roots`
      - `grammar-abbrev-back.md`, `grammar-abbrev-front.md`: `pali class abbrev` → `Pāli Class Abbrev`
      - `grammar-gramm-back-back.md`, `grammar-gramm-back-front.md`, `grammar-gramm-forth-back.md`, `grammar-gramm-forth-front.md`: `pali class Grammar` → `Pāli Class Grammar`
      - `grammar-sandhi-back-back.md`, `grammar-sandhi-back-front.md`, `grammar-sandhi-forth-back.md`, `grammar-sandhi-forth-front.md`: `pali class Sandhi` → `Pāli Class Sandhi`
    - Category: Site / heading. Confidence: low.

85. `docs/5-anki/7-daily_chants/sbs-daily-chanting-text.md:1` — the title names the deck "SBS Daily Chanting Sentences", but the deck page it links to is titled "SBS Daily Chanting - Anki Deck"; the title also ends in a full stop.
    - Current: `# Text for Anki deck [SBS Daily Chanting Sentences](1-sbs-daily-chanting.md).`
    - Proposed: `# Text for the Anki deck [SBS Daily Chanting](1-sbs-daily-chanting.md)`
    - Category: Site / heading. Confidence: low.

### Site checks with nothing to fix

- **Build warnings:** none. `temp/site-audit/build.log` has 0 `WARNING` lines; the coloured banner at the top is an upstream Material for MkDocs notice about MkDocs 2.0, not a warning about this site.
- **Nav vs files:** every nav entry in `mkdocs.yaml` points at an existing file (the nav is generated from digit-prefixed files). In-scope pages not in the nav are reached by links, except the orphans in Follow-ups.
- **Internal links and anchors:** `temp/site-audit/check_links.py` found no link to a missing file and no bad anchor. The only internal anchor link, `csv-update.md:41` → `updating.md#removing-outdated-words`, resolves. The script's only other output is the 75 empty links `[…]()` in `sbs-per-ex.md` (see Follow-ups).
- **Release downloads:** 49 of the 55 release-download and DPD links return 200. The 404s are in finding 72 (applied 2026-11-26), finding 73 and in Follow-ups (the four `other/` downloads).

## Follow-ups (not to be fixed here)

- **Orphaned pages.** These are built and published but have no nav entry and no inbound link: `docs/5-anki/other/test.md` (an older copy of `general/updating.md#removing-outdated-words`, with one extra section, "If it is not regular update"), `docs/5-anki/other/reading-common-pali-phrases.md` and `docs/5-anki/other/sbs-anumodana.md` (their `.apkg`, `.csv` and `.ods` release downloads all return 404), `docs/6-pali-class/sbs-per-ex.md` (linked only from an HTML comment in `1-pali-class-adv.md:13`; its 75 chapter links are all empty `()`), and `docs/6-pali-class/atth-hoti.md` (added 2026-05/06, no link to it). Whether to link, exclude from the build (`exclude_docs`), or leave them is an owner decision; deleting them would lose content, so none is proposed here.
- **HTML comments in `docs/6-pali-class/1-pali-class-adv.md:13` and `:65–79`.** Raw HTML (against the clean-Markdown rule). Comments are copied into the published page source, so the internal server path `\\FILESRV1\…` on line 69 is public in the HTML (it is also shown openly on `2-patimokkha-class.md`). Removing them would lose the draft links, so this needs an owner decision.
- **Chant translations to check against the SBS Recitations book** (`docs/5-anki/7-daily_chants/sbs-daily-chanting-text.md`), not changed here because the text quotes the book: `:184` "inspired by the Noble Ones Straightened - their offering" (capital mid-line), `:300` "Either equanimity or disgust become settled" (verb agreement), `:323` "I use the robe, Only to ward off cold" (capital after a comma), `:113` "Tripitaka". Also `docs/6-pali-class/sbs-per-analysis.md:56–57` call the chapters "…for Frequent Reflection" while their file names and `sbs-per-ex.md:57–58` say "Recollection".
- **`docs/5-anki/field-lists/index.md:15`** links "Phonetic Class" to `field-list-roots-class.md`. There is no phonetic field list. If the two note types share fields, this is correct; the owner should confirm.
- **`docs/6-pali-class/2-patimokkha-class.md:20`** says "there are two Anki decks available" but links only one deck page, and doesn't name the decks.
- **Russian pages** (`docs/5-anki/10-dps/1-ru-pali-vocab.md`, `ru-test.md`) are outside this English audit. Obvious typos seen: `1-ru-pali-vocab.md:5` "Удобрый интрумент" (→ "Удобный инструмент"); `ru-test.md:3` "Следовательно,устареашие" (→ "Следовательно, устаревшие"); `1-ru-pali-vocab.md:32` tells the user to pick the `.apkg` in the CSV import steps (the same error as finding 50, applied 2026-11-26 on the English page only). `ru-test.md` also has no H1 (it starts at `##`).
- **Pāḷi page names in `docs/7-notebook-lm.md:7`, `:15`, `:27`:** "Sutta Tipiṭaka" and "Vinaya Tipiṭaka" for what is usually called the Sutta Piṭaka and Vinaya Piṭaka. Left unchanged because it is a naming choice used consistently on that page.
- **Visual/CSS:** none found (as of 2026-11-12; the site was restyled afterwards in thread `20261116_website_restyle`, Issue #25).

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
| Dropped: non-English text (Russian; see Follow-ups) | 18 |
| Dropped: style suggestion, not an error | 12 |
| **Total** | 689 |

## Implementation check

*(Filled in by Phase 3.)*
