# Spec: Pātimokkha English translation export

**GitHub issue:** sasanarakkha/dpd-db-sbs#54 — "extract Pātimokkha English" (sub-issue of sasanarakkha/study-tools#24)

## Overview
Make an English-only version of the Bhikkhu Pātimokkha from `data/patimokkha_word_by_word.tsv`. Each block becomes its own paragraph. Only numbered rules start with a label (`PA 1. Whichever monk, …`). Each section starts with a heading (Pārājika, Saṅghādisesa …). Section introductions and closings have no label. The script writes Markdown first and converts it to `.docx`.

The issue says to download `temp/patimokkha.xlsx` with `scripts/download_patimokkha.sh`. That script no longer exists, and `kamma/tech.md` says the Google Sheet is frozen and the TSV is now the source. The owner confirmed the TSV is the source.

## Current behaviour (verified)
- The TSV has 6,767 logical data rows and 21 columns (6,918 physical lines; some cells contain newlines). The `abbrev` and `source` columns are sparse, so `load_data()` forward-fills them.
- `scripts/generate_patimokkha.py`:
  - `load_data()` strips `<b>` tags and calls `assign_orphan_sentences()`. That function assigns rows to runs.
  - `get_pages()` returns 236 runs in recitation order:
    - 9 section-opening runs. `abbrev` has no number: NI, PA, SA, AN, NP, PC, PD, SE, AS.
    - 220 numbered rule runs: PA 1–4, SA 1–13, AN 1–2, NP 1–30, PC 01–92, PD 1–4, SE 1–75.
    - 7 closing runs (`run_of_rule == 1`), for PA, SA, AN, NP, PC, PD and SE.
  - The AS run holds all seven settlements. They have no numbers in the TSV.
  - `generate_rule_page()` treats rows with empty `pos` and a non-empty sentence as translations. It runs them through `normalize_cell()` and `strip_anki_number()`, and writes each one as a `**bold**` line on the website page.
- A scratch prototype that used this selection got non-empty English for all 236 runs.
- `pypandoc` and `python-docx` are already dependencies, and pandoc is installed. `output/docs/` is gitignored.

## What it should do
- New script `scripts/extract_patimokkha_english.py`. It imports `load_data`, `get_pages`, `normalize_cell` and `strip_anki_number` from `scripts.generate_patimokkha`.
- It walks the pages in order:
  - **Section-opening run** (no number, `run_of_rule == 0`):
    - Write a `##` heading from a fixed map: NI → Nidāna, PA → Pārājika, SA → Saṅghādisesa, AN → Aniyata, NP → Nissaggiya Pācittiya, PC → Pācittiya, PD → Pāṭidesanīya, SE → Sekhiya, AS → Adhikaraṇasamatha.
    - Then write the run's English as a paragraph with no label.
  - **Numbered rule run:** `<abbrev>. <text>`, with the abbrev exactly as in the TSV (`PA 1`, `PC 01`).
  - **Closing run:** the text alone, with no label and no heading.
  - **Text** for every run: the run's translation rows, chosen exactly as `generate_rule_page()` chooses them, joined with a single space.
  - The script stops with an error if a section abbrev is missing from the map.
- Output:
  - `output/docs/patimokkha_english.md`: a title `# Bhikkhu Pātimokkha — English Translation`, then the headings and paragraphs above.
  - `output/docs/patimokkha_english.docx`: the same Markdown converted with `pypandoc`.
- `--output-dir` option. Default: `output/docs`.
- Register the script in the root `README.md`.

## Assumptions & uncertainties
- Heading spellings and the NI → Nidāna heading were confirmed by the owner.
- Assumption: the text is reproduced verbatim. Missing full stops (SA 1), `/` alternatives (PA 2) and chapter-closing sentences attached to rules (e.g. SE 75 "The chapter about shoes is seventh") are all kept.
- AS appears as a heading followed by one unlabelled paragraph that holds all seven settlements, because they aren't numbered in the TSV.
- Not verified: whether any translation contains `*`, `_` or a leading `#`, which pandoc would change. The plan includes a check.

## Constraints
- Read-only on the TSV and `docs/`. The website generator's behaviour does not change.
- Project Python rules apply: `tools.printer`, ruff/pyright/pyrefly clean, and a one-sentence purpose line at the top of the file.

## How we'll know it's done
- The `.md` has 9 `##` headings, 236 paragraphs and exactly 220 labelled paragraphs. Each label is `<TSV abbrev>. `.
- A test checks that each paragraph's text matches the joined bold lines on the matching website page.
- The `.docx` exists, and the owner opens it and confirms it looks right.

## Not included
- Custom Word styling or a table of contents.
- Publishing on the website.
- Editing the TSV text.
