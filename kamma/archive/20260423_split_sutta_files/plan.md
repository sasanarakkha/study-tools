# Plan: Split Sutta Files into Individual Pages

## Architecture Decisions

- **Keep original file paths as index pages.** The `1-pali-class-adv.md` links must not change (URL preservation constraint).
- **Subfolders by samyutta number.** E.g., `suttas/sn-22/`, `sn-56/`, `sn-35/` hold individual files.
- **File naming: sutta number only.** E.g., `## SN 22.12 Aniccasutta` → `sn-22-12.md`. Clean, simple, numbers-only.
- **Individual files: promote H2 to H1, add back link.** Instructions stay in index only.
- **One Python script handles all 3 files.** `scripts/split_sutta_files.py`. One-time script; no README registration needed.

---

## Phase 1: Write Split Script

- [~] Write `scripts/split_sutta_files.py`

  File: `scripts/split_sutta_files.py`
  First line: `# Splits large sutta compilation files into individual sutta pages.`

  Script structure:
  1. Imports: `re`, `Path` from `pathlib`, `printer as pr` from `tools.printer`
  2. Define SUTTA_FILES list with the 3 source files
  3. Implement functions:
     - `extract_sutta_number(heading)`: Extract number from `## SN 22.12 ...` → return `"22-12"`
     - `parse_file(content)`: Split on `\n## ` → return (preamble, sections list)
     - `build_index_preamble(preamble, sections)`: Extract H1, instructions, build new links list pointing to `sn-XX-YY.md` files
     - `build_sutta_file(section, sutta_name, back_link)`: Return `# {sutta_name}\n\n{back_link}\n\n{section}`
  4. Main loop:
     - For each file in SUTTA_FILES:
       - Extract samyutta number (22, 56, or 35) from filename
       - Create subfolder `docs/6-pali-class/suttas/sn-{num}/`
       - Parse file into preamble + sections
       - For each section: extract sutta number (e.g., "22-12"), write individual file
       - Rewrite original as index with new links
       - Print success message via `pr.green()`

  → verify: `uv run python scripts/split_sutta_files.py` exits 0, prints success for all 3 samyuttas.

---

## Phase 2: Run and Verify

- [x] Run the script

  Command: `uv run python scripts/split_sutta_files.py`

  → verify: exits 0, `pr.green` messages for all 3 samyuttas.

- [x] Verify subfolder structure

  Run:
  ```
  ls docs/6-pali-class/suttas/sn-22/ | wc -l
  ls docs/6-pali-class/suttas/sn-56/ | wc -l
  ls docs/6-pali-class/suttas/sn-35/ | wc -l
  ```

  → verify: outputs `17`, `18`, `15` respectively.

- [x] Verify index files are lightweight

  Run: `grep "^## " docs/6-pali-class/suttas/khandha-samyutta-sn-22.md`

  → verify: no output (no H2 sections remain in index).

- [x] Verify individual file structure

  Run: `head -6 docs/6-pali-class/suttas/sn-22/sn-22-12.md`

  → verify: first line is `# SN 22.12 Aniccasutta`, third line is back link `[← Khandha Saṃyutta (SN 22)](../khandha-samyutta-sn-22.md)`, fifth line is `## SN 22.12 Aniccasutta`.

- [x] Verify no data loss

  Run: `wc -l docs/6-pali-class/suttas/sn-22/*.md | tail -1`

  → verify: total line count across individual files is ≥ original H2 content (~4400 lines for SN 22).

- [x] Verify mkdocs build still works

  Run: `uv run mkdocs build`

  → verify: exits 0, no errors.
