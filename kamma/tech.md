# Tech Notes: SBS DhammaVinaya Learning Tools

## Tools & Platforms

- **Static site generator:** MkDocs with Material theme
- **Python:** 3.12+ with uv, pandas, openpyxl, tabulate, beautifulsoup4, pillow, pdfminer-six, weasyprint, markdown, pypandoc
- **Hosting:** GitHub Pages
- **CI/CD:** GitHub Actions. `checks.yaml` runs on pull requests and pushes to `main`, and clones the latest `main` of dpd-pali-courses for the shared code. When a change touches both repos, push courses first. A red check does not stop the deploy.

## Build Workflow

Run `scripts/web_preprocessing.sh`, then `mkdocs build` (commands: README → Building the Site).

## Clean markup conventions

- In `docs/6-pali-class/`, except `bhikkhu-patimokkha/`, a spaced slash `A / B` in a table cell is a line break. A tight slash stays inline. The sources hold no `<br>`.
- `tools/clean_markup.py` does the replacement. `tools/markup_hook.py` applies it on the web and holds the one scope check, `in_scope`. `scripts/generate_pdfs.py` and `scripts/generate_docx.py` use both.
- Scripts shared with dpd-pali-courses are real files in both repos, with their home in courses, because CI and people with one repo have no sibling. The `shared-scripts` pre-commit hook (`scripts/sync_shared_files.py`) compares each copy with the git history of courses and updates it or stops the commit. A module used by a build must never be a symlink into courses; add a new shared one to `SHARED` in that script.
- The PDF font, Inter, lacks `･` (U+FF65), and the GitHub runner has no other font for it, so `scripts/generate_pdfs.py` prints it as `·`. A PDF made on a Mac does not show such a gap, because macOS has a fallback font.
- The `bhikkhu-patimokkha` and `suttas` PDFs are A4 landscape (`identity/sbs-pdf-extra.css`), because their tables are cut off at the right edge in portrait. `scripts/verify_pdf_content.py` reports such pages.

## Pātimokkha Data

- The word-by-word source is the TSV, not the Google Sheet, which is frozen (columns and editing: README → Editing the Pātimokkha data).
- The dpd-db Anki deck reads the same TSV via `DPSPaths.pat_source_path` (sibling repo path).

## Who This Is For

Developers maintaining the study-tools website.

## Constraints

- Release mechanism must remain unchanged (temp-push/ git-ignored)

## Resources

- MkDocs Material documentation
- Reference: dpd-pali-courses repo structure

## Content Improvement & Quality Assurance

What each check does and how to run it: README → Script Registry. Below are design and limits.

- **Table Verification (`scripts/verify_key.py`):** the `--dpd` check writes a TSV report in `temp/`; its DPD layer is the shared `kamma/edits/scripts/dpd_check.py` (edit it in dpd-pali-courses). EXAMPLE-CONFLICT reads the row's sentence from the text above its table (per, sutta) or the TSV `sentence` column, plus the sutta `ID` cell (`Row.source_label` is the citation line above the table, and `block_above` stops at that line). The `verify-key` pre-commit hook and `checks.yaml` run it without `--dpd`.
- **SBS Table Check (`scripts/sbs_check.py`):** builds a `Sentence` per page table and hands pairing to the shared `sbs_sync.compare`; per scope comes from dpd-db's `sbs_index.csv`, sutta scope from the page citations.
- **Epub Check (`scripts/epub_check.py`):** Pāli is compared by a letters-only key (`pkey`); the bilara corpus splits page ≠ epub citations into `epub-verified` / `same-sutta` / `judge`. `--proposals` builds RULE/JUDGE items with exact edits for the one-time `epub_apply.py` (archived in `scripts/archive/` after thread `20261127_epub_alignment`). Stdlib only (`zipfile`, `re`, `html`, `difflib`, `csv`, `sqlite3`); no new dependency.
- **Data Preservation:** Before mass reformatting or structural changes, use `scripts/compare_pali_sources.py --commit <baseline_hash> --dir <path>` to ensure no data loss.
- **Automation First:** Prefer scripts over manual edits for large-scale formatting changes to ensure consistency and repeatability.
- **Audit findings live in `kamma/audit/units/`**, one file per unit with an `index.md`, written by the `audit` skill (`kamma/audit/guide.md`). The old audits (`sutta-audit/`, `sbs-per-audit/`) keep their open rows, with the status words `owner-reviewed`, `keep (n)`, `adjust: <fix>` and `undecided`, until their unit is audited again (`kamma/audit/guide.md` → Old audits).

## Website Styling (`identity/sbs.css`)

`identity/sbs.css` is the only custom stylesheet (`extra_css` + `custom_dir` in `mkdocs.yaml`). The look is a sibling of sasanarakkha.org (ink header and footer, cream page, copper accents). `mkdocs.yaml` sets `primary: custom` / `accent: custom`, so the stylesheet sets all colours through CSS variables with no `!important`. `identity/` also holds the logo (`sbs-mark.svg`, `sbs-mark-ghost.svg`) and favicon files; everything in `identity/` is published.

- **Scheme-scoped colour variables.** Material's light (`default`) and dark (`slate`) schemes need
  different values. `:root` and `[data-md-color-scheme="slate"]` have *equal* specificity, so the
  slate block must be declared **after** the light block.
- **Body links carry no underline** in this theme, so colour is the only default cue. `identity/sbs.css`
  adds `font-weight: 700` on `.md-typeset a` as the non-colour cue (WCAG 1.4.1); hover rules set
  colour only and must never reset the weight.
- **`--md-accent-fg-color` is functional, not decorative.** It drives sidebar link hover/focus,
  meta/clipboard hover and every focus `outline-color`, so it must stay legible in both schemes.
- **Copper `#B6825E` is decoration-only on cream** (2.7:1, fails AA as text). Use `#7D4C29` for
  link and button text in the light scheme; copper is fine for text on the ink header/footer.
- **`.sbs-hero` must not be positioned** (`position` of any value). Material reads the `h1`'s
  `offsetTop` to swap the header title; a positioned hero becomes the offset parent and the header
  shows "Home" instead of the site name.
- **Home page markup comes from `tools/home_hook.py`**, not from `docs/index.md` (hero, cards and
  closing note wrappers are added at build time).
- **Automatic scheme.** The first `theme.palette` entry is `media: "(prefers-color-scheme)"` (no
  `scheme`), followed by light and dark. The toggle cycles auto → light → dark → auto, so a visitor
  can always return to following the system. Material stores the choice in `localStorage`
  (`__palette`); a stale 2-state choice needs the site data cleared once.
- **Dark/light screenshots come from `tools/dark_image_hook.py`**, never from edits to markdown.
  A real `-d` twin next to the original (`x-b.png` → `x-d.png`, or `x.png` → `x-d.png`) wins and is
  emitted as an `#only-light` / `#only-dark` pair (Material hides the wrong one). Images without a
  twin are measured with Pillow (mean greyscale > 128 = light): light ones get `sbs-auto-dark`
  (`invert(0.88) hue-rotate(180deg)` in dark mode only), dark ones get `sbs-auto-light`
  (`invert(1) hue-rotate(180deg)` in light mode only).
- **Scheme tokens for contrast work:**
  - Light: page `#EFE8DE`, raised `#F7F3EC`, sunken `#E6DDD0`, body text `#2B2826`, muted `#5F5A55`,
    link/button `#7D4C29`, hover/focus `#5E3618`.
  - Slate: page `#1E1D1C`, surface `#2A2826`, body text `#D9D1C5`, muted `#A39C93`,
    link/button `#D9A77F`, hover/focus `#F0C9A6`.
  - Header/tabs `#191718` with text `#EFE8DE`; footer `#1E1D1C` / `#141313`.

## What the output looks like

- Static HTML site in `site/` directory
## Sutta Reference Links

- References in `docs/6-pali-class/sbs-per-analysis/` and `docs/6-pali-class/suttas/` link to the parallel-text mirror `https://s.dhamma.gift`.
- SN/AN use sutta anchors (`#sn22.102`, `#an10.48`); MN links to the sutta page only; DN uses section ids without a `dn` prefix (`#16.21`, matching the page's element ids) where they exist, otherwise the sutta page.
- The SBS book numbers some books sequentially: `TH 251` → Thag 16.4, `TH 257` → Thag 16.10, `SNP 8` → Snp 1.8, `Snp 22` → Snp 2.10, `KN 1.7` → Kp 7, `KN 7.5` → Pv 5.
- s.dhamma.gift hosts no Abhidhamma or commentary, so `VIBH`, `DS`, `Abhi-A` and `KN-a` references stay plain text.
- Verify every anchor against the target page's own ids before adding it; the site resolves merged ranges such as `#an3.156` → `an3.156-162`.
