# Plan: Pātimokkha English translation export

**GitHub issue:** sasanarakkha/dpd-db-sbs#54 — "extract Pātimokkha English" (sub-issue of sasanarakkha/study-tools#24)

## Architecture Decisions
- **Reuse, don't refactor.** Import `load_data`, `get_pages`, `normalize_cell`, `strip_anki_number` from `scripts/generate_patimokkha.py`. Leave that file unchanged so the website output can't drift.
- **Translation selection mirrors `generate_rule_page()`.** Rows are visited sentence by sentence, in first-appearance order, because the rule's Pāḷi heading and label sit inside the previous run with an empty `sentence` and are never rendered. Inside each sentence group, a row with empty `pos` is a translation. Each goes through `normalize_cell` then `strip_anki_number`, and empty strings are dropped. A test cross-checks the result against the website pages, so any drift fails.
- **Section names come from a fixed map in the script**, because the TSV only has Pāḷi case forms. An abbrev missing from the map raises `KeyError`.
- **Output in `output/docs/` (gitignored)**, the same place `generate_docx.py` writes. Plain `pypandoc.convert_file(..., "docx")` with no styling.
- **Pure function plus thin `main()`.** `build_markdown(df, pages) -> str` is testable without any file I/O.

## Phase 1 — Markdown export
- [x] Create `scripts/extract_patimokkha_english.py`
  - First line: a one-sentence docstring stating the purpose.
  - Use `from tools.printer import printer as pr` for output (`pr.bip()` before work, `pr.yes`/`pr.green` after).
  - `SECTION_NAMES = {"NI": "Nidāna", "PA": "Pārājika", "SA": "Saṅghādisesa", "AN": "Aniyata", "NP": "Nissaggiya Pācittiya", "PC": "Pācittiya", "PD": "Pāṭidesanīya", "SE": "Sekhiya", "AS": "Adhikaraṇasamatha"}`.
  - `run_translation(df, run) -> str`: joins the run's translations with single spaces, using the selection rule above.
  - `build_markdown(df, pages) -> str`. For each page:
    - `" " not in abbrev and run_of_rule == 0` → `## {SECTION_NAMES[abbrev]}`, then the text.
    - `run_of_rule >= 1` → the text only.
    - otherwise → `f"{abbrev}. {text}"`.
    - Start with `# Bhikkhu Pātimokkha — English Translation`. Separate blocks with blank lines. End with a trailing newline.
  - `main()`: argparse with optional `tsv` (default: the repo TSV) and `--output-dir` (default: `output/docs`). Writes `patimokkha_english.md`.
  → verify: `uv run python scripts/extract_patimokkha_english.py`. Then `grep -c '^## ' output/docs/patimokkha_english.md` → 9, and `grep -cE '^[A-Z]{2} [0-9]+\. ' output/docs/patimokkha_english.md` → 220.
- [x] Write `tests/test_patimokkha_english.py`. Each test fails for a different reason:
  - Counts: 9 headings, 236 paragraphs, 220 labelled. Labels in order match `get_pages()` abbrevs.
  - Closing runs and section intros have no label (e.g. the paragraph after `## Pārājika` does not start with `PA`).
  - Cross-check: for every page, the paragraph text with any label stripped equals the `**…**` lines of `docs/6-pali-class/bhikkhu-patimokkha/<filename>`, unbolded and joined with a space.
  - A section abbrev missing from the map raises `KeyError`. Use a small synthetic DataFrame.
  → verify: `uv run pytest tests/test_patimokkha_english.py -v`, all pass.
- [x] Markdown-safety check. Run `grep -nE '[*_]|^#' output/docs/patimokkha_english.md`, ignoring the heading lines. If any translation contains `*` or `_`, escape it in `build_markdown` (backslash-escape) and add a test for it.
  - Result: no `*`, `_` or paragraph-leading `#` anywhere in the file. No escaping needed, no test added.
  → verify: the grep shows no unescaped hits in paragraphs. Record the result in this task.
- [x] Phase-end check: run ruff check --fix, ruff format, pyright and pyrefly (`--min-severity warn`) on the script and the test file, then the test file only (not the full suite).
  → verify: all clean, tests pass.
  - Result: ruff + format clean, pyright 0 errors, pyrefly 0 diagnostics, 6 tests pass.

## Phase 2 — DOCX + docs
- [x] Add DOCX conversion in `main()`: `pypandoc.convert_file(md_path, "docx", format="markdown-smart", outputfile=docx_path)` (review fix: `-smart` keeps the text verbatim; `test_docx_text_matches_the_markdown` guards it). Add a test that runs `main()` with `--output-dir` set to a pytest `tmp_path`. It must use `monkeypatch` for `sys.argv` and never write into `temp/` or `output/`. It asserts that both files exist and that `docx.Document` paragraph texts include `"Pārājika"` and a paragraph starting `"PA 1. "`.
  → verify: `uv run pytest tests/test_patimokkha_english.py -v`, all pass. `ls output/docs/patimokkha_english.*` shows both files after a real run.
- [x] Register the script in the root `README.md` next to the `generate_patimokkha.py` entry: what it does, the usage `uv run python scripts/extract_patimokkha_english.py`, and the output paths.
  → verify: `grep -n extract_patimokkha_english README.md` shows the entry.
- [x] Phase-end check: the full validation set from Phase 1 again, plus a final real run.
  → verify: all clean. Report the paths of the generated `.md` and `.docx` and ask the owner to open the `.docx` (the look needs sign-off before finalize).
  - Result: ruff + format clean, pyright 0 errors, pyrefly 0 diagnostics, 8 tests pass. `tests/` suite: 45 passed. Owner DOCX sign-off confirmed 2026-11-14.

## Draft commit message
feat(patimokkha): export English translation as md/docx (refs sasanarakkha/dpd-db-sbs#54)
