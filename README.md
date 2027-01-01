# SBS DhammaVinaya Learning Tools

This repository contains source materials, study tools, and documentation for the SBS Pāḷi-English study curriculum. It generates the [SBS DhammaVinaya Learning Tools](https://sasanarakkha.github.io/study-tools/) website.

## Main Sections

- **Foundation in Dhamma-Vinaya** — Pre-Pāli study materials.
- **SBS Pāḷi-English Recitations** — Companion for the SBS chanting book.
- **Pāṭimokkha Book** — Bhikkhu Pāṭimokkha study resources.
- **Dictionaries** — Hub for digital Pāḷi dictionaries, including the Digital Pāḷi Dictionary (DPD).
- **Anki Decks** — Comprehensive collection of Anki flashcard decks for vocabulary, grammar, and Pāṭimokkha.
- **Pāḷi Classes** — Materials for Advanced Pāḷi education and Pāṭimokkha word-by-word classes.

## Development

The site is built using [MkDocs](https://www.mkdocs.org/) with the [Material theme](https://squidfunk.github.io/mkdocs-material/).

### Local Setup

#### External Requirements
- **Java (JRE/JDK):** Required for `scripts/grammar_check.py`.
  - On macOS (Homebrew): `brew install openjdk && sudo ln -sfn $(brew --prefix openjdk)/libexec/openjdk.jdk /Library/Java/JavaVirtualMachines/openjdk.jdk`
- **OpenRouter API Key:** Required for `scripts/rewrite_english.py`.
  - Add `OPENROUTER_API_KEY=your_key_here` to a `.env` file in the project root.

#### Installation
If you once replaced the `tools/clean_markup.py` link with a file by hand, run `git checkout -- tools/clean_markup.py` before you pull.

1. Install dependencies using [uv](https://docs.astral.sh/uv/):
   ```bash
   uv sync
   ```
2. Pre-process the content (generate indexes and navigation):
   ```bash
   bash scripts/web_preprocessing.sh
   ```
3. Start the local development server:
   ```bash
   uv run mkdocs serve
   ```

### Building the Site

To generate the static site in the `site/` directory:
```bash
bash scripts/web_preprocessing.sh && uv run mkdocs build
```

### Script Registry

These scripts are used for content generation, maintenance, and data integrity:

- `scripts/web_preprocessing.sh`: Main entry point for site generation prep — runs heading normalization, table fixes, index and `mkdocs.yaml` generation, and image checks.
  - Usage: `bash scripts/web_preprocessing.sh`
- `scripts/sync_shared_files.py`: Keeps this repo's copies of the shared scripts equal to their home, dpd-pali-courses: `tools/clean_markup.py`, `tools/printer.py`, `scripts/fix_heading_hierarchy.py`, `scripts/verify_pdf_content.py`, `scripts/grammar_check.py`, `scripts/rewrite_english.py`. Edit them in dpd-pali-courses. The pre-commit hook runs it at every commit: it updates an old copy and stops the commit once, stops on an edit made only here, and does nothing without dpd-pali-courses.
  - Usage: `uv run python scripts/sync_shared_files.py`
- `scripts/verify_assets.py`: Verifies that all image references in documentation point to existing files.
  - Usage: `uv run python scripts/verify_assets.py`
- `scripts/compare_pali_sources.py`: Identifies data loss between current Markdown files and a past Git commit.
  - Usage: `uv run scripts/compare_pali_sources.py --commit <hash> --dir <path>`
- `scripts/generate_patimokkha.py`: Generates word-by-word Pāṭimokkha analysis pages from `data/patimokkha_word_by_word.tsv`.
  - Usage: `uv run scripts/generate_patimokkha.py`
- `scripts/extract_patimokkha_english.py`: Exports the English translation of the Bhikkhu Pātimokkha (section headings and numbered rule labels) from the same TSV as Markdown and DOCX.
  - Usage: `uv run python scripts/extract_patimokkha_english.py`
  - Output: `output/docs/patimokkha_english.md` and `output/docs/patimokkha_english.docx`
- `scripts/pat_preprocessing.sh`: Regenerates the Pātimokkha pages from the TSV and fixes tables (no git operations). The `patimokkha-regen` pre-commit hook runs it and stages the pages whenever the TSV is committed.
  - Usage: `bash scripts/pat_preprocessing.sh`
- `scripts/upload.sh`: Creates a new GitHub release and uploads assets from `temp-push/`. If a file listed in `tools/for_release.py` is missing, it names them all and creates nothing.
  - Usage: `bash scripts/upload.sh`
- `scripts/upload_asset.sh`: Uploads one file to the newest release, draft or published, and replaces a file of the same name. A bare file name is looked up in `temp-push/`. Without a file name it lists the files in `temp-push/`.
  - Usage: `bash scripts/upload_asset.sh <file>`
- `scripts/cl/sbs-build-website`: Regenerates the Pātimokkha pages, runs `web_preprocessing.sh` and serves the site at `http://127.0.0.1:8001/study-tools/`.
  - Usage: `scripts/cl/sbs-build-website`
- `scripts/resume_upload.sh`: Resumes an interrupted GitHub release upload.
  - Usage: `bash scripts/resume_upload.sh`
- `scripts/rewrite_english.py`: Interactive AI-assisted English rewriting for markdown files using OpenRouter, with Pāḷi awareness. Shared script: edit it in dpd-pali-courses.
  - Usage: `uv run scripts/rewrite_english.py [--test] <file_or_folder>`
- `scripts/grammar_check.py`: Grammar and spelling check for markdown files using LanguageTool (offline, no API key needed). Shared script: edit it in dpd-pali-courses.
  - Usage: `uv run scripts/grammar_check.py <file_or_folder>`
  - Report only, no prompts and no edits: `uv run scripts/grammar_check.py --report temp/<name>.tsv <file_or_folder>`
  - Pāḷi terms with diacritics are automatically ignored.
- `kamma/edits/scripts/dpd_lookup.py`: Looks up a Pāḷi lemma in DPD (optionally with `--sentence` to flag example matches). Symlinked from dpd-pali-courses; edit it there.
  - Usage: `uv run python kamma/edits/scripts/dpd_lookup.py <lemma> [--sentence "<text>"]`
- `kamma/edits/scripts/sbs_sync.py`: SBS sheet sync helper (`show`/`find`/`set`/…). Shared code (`sbs_sync`, `dpd_check`) is imported as `kamma.edits.scripts.<module>` through the folder link; edit it in dpd-pali-courses.
  - Usage: `uv run python kamma/edits/scripts/sbs_sync.py show <id> --group discourses`
- `kamma/edits/`: the `edit-all` skill for owner-requested changes to pali-class material: local `guide.md`; `common.md` and `improvements.md` are symlinked from dpd-pali-courses (edit them there). Audits live in `kamma/audit/`.
- `kamma/audit/`: the `audit` skill (`.claude/skills/audit/`) for read-only audits of pali-class material: local `guide.md` and one findings file per unit in `units/`. `audit-guide.md`, `scripts/`, `decisions.md` (the owner's decisions) and the agents `.claude/agents/audit-reader.md` and `audit-checker.md` are symlinked from dpd-pali-courses (edit them there).
- `kamma/edits/scripts/feedback.py`: Downloads the answers of the feedback forms into one local file for three repos, lists the open rows and marks them (shared from dpd-pali-courses; edit it there). The rows of this repo are `sbs`.
  - Usage: `uv run python kamma/edits/scripts/feedback.py update` · `… feedback.py list sbs [--count]` · `… feedback.py mark <id> yes|no|open [--note "…"]`
- `kamma/edits/scripts/decisions.py`: Searches and checks the owner's decisions in `kamma/audit/decisions.md`, one file for both repos (shared from dpd-pali-courses). `find` prints the decisions in which a word occurs, `check` reports broken or conflicting rows, `status` says when maintenance of the audit and edit skills is due.
  - Usage: `uv run python kamma/edits/scripts/decisions.py find <word> [<word> …]` · `… decisions.py check` · `… decisions.py status`
- `scripts/verify_key.py`: Verifies the word-by-word tables in `sbs-per-analysis/`, `suttas/`, `bhikkhu-patimokkha/` and the Pātimokkha TSV (table shape, POS/Grammar/root/compound vocabulary, empty/English word cells, stray characters). Exits 1 on any finding. Needs dpd-pali-courses at `../../dpd-pali-courses`. The `verify-key` pre-commit hook runs it when these files change, and the [Checks](.github/workflows/checks.yaml) workflow runs it on GitHub with ruff, pyright, the tests and the strict site build.
  - Usage: `uv run python scripts/verify_key.py` (all) or `--folder per|sutta|pat|tsv|all`; `--dpd` adds an advisory DPD check (buckets IMPOSSIBLE, AMBIGUOUS, NOT-FOUND, ROOT-MISMATCH and EXAMPLE-CONFLICT) from the shared `dpd_check.py`; stub rows (POS, Grammar and English all empty, analysis still to do) are skipped.
- `kamma/edits/scripts/verify_roots.py`: Compares the root meanings in the tables with DPD (shared from dpd-pali-courses; read-only).
  - Usage: `uv run python kamma/edits/scripts/verify_roots.py --folder docs/6-pali-class/<name> --report temp/<name>_roots.tsv`, with `<name>` one of `suttas`, `sbs-per-analysis`, `bhikkhu-patimokkha`. Always pass `--folder`: the default folders are the courses'.
- `scripts/verify_pdf_content.py`: Lists source words missing from a generated PDF (words under 6 letters and link URLs are ignored) and pages with text beyond the page edge; exits 1 if it finds either. For `sbs-per-analysis` it reports the words of `pubbakicca-analysis.md`, which the generator leaves out of that PDF. For `bhikkhu-patimokkha` it reports `closing` from the folder's `index.md`, which is also left out. Shared script: edit it in dpd-pali-courses.
  - Usage: `uv run python scripts/verify_pdf_content.py --pdf output/pdf/<name>.pdf --md docs/6-pali-class/<name>`
- `scripts/sbs_check.py`: Read-only check of the `sbs-per-analysis/` and `suttas/` pages against the SBS table in dpd-db (`sbs_1`/`sbs_2` for per, `discourses` for suttas). Reports `PALI`, `POS`, `ORPHAN`, `NO-SBS` and `META` (chapter/title/citation) issues; counts are lower bounds. It never writes to the DB. Needs dpd-pali-courses at `../../dpd-pali-courses`.
  - Usage: `uv run python scripts/sbs_check.py <page or folder> [--since <git rev>] [--only PALI POS META ORPHAN NO-SBS] [--index <sbs_index.csv>]`. Pairing is the shared `sbs_sync.compare` (edit it in dpd-pali-courses); the Pātimokkha data is refused.
- `scripts/epub_check.py`: Read-only check that the per pages, the SBS rows in dpd-db and `sbs_index.csv` agree with the source epub `sources/SBS_Pali-English_Recitations.epub` (the epub is the source of truth; chants 75–77 also use `sources/Nanatusita_Bhikkhupatimokkha.epub`). Kinds: `PAGE-PALI`, `SBS-PALI`, `WRONG-CHANT` (text found only in another chant), `NAME`, `PAGE-CITE`, `SBS-CITE`. Citations are looked up in the bilara corpus only when the page citation differs from the epub. It never writes to `docs/`, the DB, the index or the epub. Needs dpd-pali-courses at `../../dpd-pali-courses`.
  - Usage: `uv run python scripts/epub_check.py [--epub PATH] [--index PATH] [--corpus PATH] [--only PAGE-PALI SBS-PALI WRONG-CHANT NAME PAGE-CITE SBS-CITE] [--proposals FILE]`. `--proposals` also writes the RULE/JUDGE proposals (JSON and `.md`); give it a file under `temp/` unless you mean to replace the working proposals. Remaining findings can be intended: SBS hyphen sandhi (`X-Y` for the epub's `X’Y`), `sankha-` and `paṭīgha` (epub typos), `Thai` chant leaders, and the chant 27 name (the epub has a space, we keep `Cha-sāraṇīya-dhammā`).
- `scripts/check_sutta_links.py`: Checks that every `s.dhamma.gift` link in the two linked folders returns HTTP 200 and that its `#anchor` exists (network; ids cached in `temp/sutta_link_ids/`).
  - Usage: `uv run python scripts/check_sutta_links.py [paths…] [--refresh]`
- `scripts/generate_pdfs.py`: Generates PDF for bhikkhu-patimokkha, sbs-per-analysis, and suttas content folders. Output: `output/pdf/`.
  - Usage: `uv run python scripts/generate_pdfs.py` (all folders) or `uv run python scripts/generate_pdfs.py <folder>` (single folder). Use `--html-only` for debug HTML output without running WeasyPrint.
- `scripts/generate_docx.py`: Generates DOCX for the same three folders. Output: `output/docs/`.
  - Usage: `uv run python scripts/generate_docx.py` (all) or `uv run python scripts/generate_docx.py --folder <name>` (single).

## Project Structure

- `docs/` — Markdown source files and assets.
- `scripts/` — Python and Bash scripts for content generation and maintenance.
- `identity/` — Custom CSS and JavaScript for the SBS brand, plus the logo (`sbs-mark.svg`, `sbs-mark-ghost.svg`) and favicon (`sbs-favicon-48.png`, `sbs-favicon.svg`).
- `tools/` — Shared utilities and MkDocs hooks (`patimokkha_hook.py` for table widths, `home_hook.py` for the home page hero and cards, `dark_image_hook.py` for light/dark screenshots). To give a screenshot a proper dark version, add a `-d` twin beside it (`name-b.png` → `name-d.png`, or `name.png` → `name-d.png`); it overrides the automatic inversion.

## Editing the Pātimokkha data

The word-by-word source is `data/patimokkha_word_by_word.tsv` (tab-separated, one row per word, 21 columns: `x pali pos grammar case native meaning meaning_lit root root_gp root_sign base construction compound_type compound_construction variant abbrev source sentence commentary comments`). Bold is written as `<b>…</b>` (the Anki deck needs it; the Markdown pages strip it). There is no `#` column: the Anki deck keeps the first row with a `pos` for each word. Edit the TSV and commit: the `patimokkha-regen` pre-commit hook regenerates `docs/6-pali-class/bhikkhu-patimokkha/` and adds the pages to the same commit (a generation error blocks the commit). The hook needs `uv run pre-commit install` once per clone. Use a plain `git add` + `git commit`; `--no-verify` skips the hook, and the `regen_patimokkha.yaml` workflow (manual dispatch) is the fallback. The dpd-db Anki deck reads the same file.

## Monthly update

The Anki decks and CSVs are built in [dpd-db](https://github.com/sasanarakkha/dpd-db-sbs) (folder `~/Documents/dpd-db`) and released from this repo. `update_decks.sh` asks a question before most steps; answer `y` to run the step.

Before you start:

- Apply the suggestions from the feedback forms.
- Mount the file server (`~/filesrv1`). Without it the move steps fail.
- Remember that the script stops at the first error, before the upload questions. Correct the error and run it again; answer `n` for the steps that are done. Only a failed single upload does not stop it.
- If `data/patimokkha_word_by_word.tsv` changed, commit and push it (see above).
- If the static decks `patimokkha-learning.apkg` or `sbs-daily-chanting.apkg` changed, replace them in `temp-push/` by hand. No script copies them.

Steps:

1. Run the update script:
   ```bash
   bash ~/Documents/dpd-db/scripts/bash/update_decks.sh
   ```
   It makes the CSVs, updates the Anki collection, saves the decks and copies them with the CSVs to `temp-push/` and the file server. Close Anki Desktop when it asks. The step "push vocab for classes" also commits and pushes to `dpd-pali-courses`.
2. At "need to push all on GitHub?" answer `y`. This runs `scripts/upload.sh`, which makes a draft release. If the upload stops, run `bash scripts/resume_upload.sh`. You do not need "push individually": it replaces single files in the newest release.
3. Open the [releases page](https://github.com/sasanarakkha/study-tools/releases), check the draft and publish it.
4. Publishing should start the workflow [Generate and Release Documents](https://github.com/sasanarakkha/study-tools/actions/workflows/generate_documents.yaml), which adds the PDFs to the release. If no new run appears, start it by hand with "Run workflow". Wait until it finishes.
5. Test one [deck link](https://github.com/sasanarakkha/study-tools/releases/latest/download/vocab-pali-class.apkg) and one [PDF link](https://github.com/sasanarakkha/study-tools/releases/latest/download/suttas.pdf).
6. Share the updated decks on AnkiWeb: sync Anki Desktop, then share each of these again on your [shared decks page](https://ankiweb.net/shared/mine), logged in with the `studytools` account. Not every deck is shared there.
   - Grammar for Pali Class
   - Most common Pali roots
   - Pali DHP vocab
   - Patimokkha Word By Word
   - Roots Pali Class
   - Vocab Pali Class
