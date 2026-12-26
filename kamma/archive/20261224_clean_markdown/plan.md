# Plan: clean Markdown sources and share common scripts with dpd-pali-courses

**GitHub issue:** [#27 Add testing scripts from pali course](https://github.com/sasanarakkha/study-tools/issues/27). Keep the number in the commit message and the finalize comment; close it at finalize.

Read `spec.md` first; "decision N" below means its Owner decisions list.

- **This repo:** `/Users/deva/Documents/sasanarakkha/study-tools`. Run every command from its root unless a task says otherwise.
- **Courses repo:** `/Users/deva/Documents/dpd-pali-courses`, which is `../../dpd-pali-courses` from this repo's root.
- **"In scope"** means every `.md` under `docs/6-pali-class/`, except those under `docs/6-pali-class/bhikkhu-patimokkha/`.

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 1 Rendering | Fast (Sonnet) | Code and expected results are given below |
| 2 PDF and DOCX | Fast (Sonnet) | Two small insertions, already tried |
| 3 Convert sources | Fast (Sonnet) | Scripted, with exact counts to match |
| 4 Shared checks | Fast (Sonnet) | One pattern change and small edits, already tried |
| 5 Records and owner's look | Fast (Sonnet) | Text edits and generation |
| `/kamma:3-review` | Pro (Opus) | Independent check of data preservation and both repos |

There is no model switch during `/kamma:2-do`. Switch to Opus only for the review, or when a stop rule says so.

## Stop rules

Stop, write down what happened in this file, and ask the owner if any of these occurs:

1. A count differs from the expected number in this plan. Do not adjust the script until the numbers match.
2. The text comparison in Phase 3 fails for any file.
3. A verifier reports a finding that is not in the baseline, other than the exceptions named in Phase 3.
4. A file you are about to replace is a symlink, or a symlink elsewhere points to it. Check with `ls -l` in both repos first.
5. A file you need to edit already has uncommitted changes that you did not make.
6. The same task fails twice. For the `verify_roots.py` task, hand over to Opus.

## Never do

- Never replace `scripts/grammar_check.py` or `scripts/rewrite_english.py` with symlinks. They are the real files, and the courses' copies are symlinks to them.
- Never edit `docs/6-pali-class/bhikkhu-patimokkha/` or `data/patimokkha_word_by_word.tsv`. They belong to thread #31.
- Never touch these uncommitted files. Here: `kamma/draft/sandhi-comp-parts-marking.md`, `kamma/threads/20261222_sheet_comments/`. In the courses repo: `kamma/audit/ipc-key-audit.md`, `kamma/drafts/npc3-deepseek-vs-sonnet.md`, `kamma/threads/`, `scripts/npc3_check.py`.
- Never commit, push, or start a GitHub workflow. The owner does that.
- Never run bare `pytest`. Always name the test files.

## Standard checks

"Standard checks on `<files>`" means all of these, and all must pass:

- `uv run ruff check --fix <files>`
- `uv run ruff format <files>`
- `uv run pyright <files>`
- `uv run --with pyrefly pyrefly check --min-severity warn <files>`
- `uv run pytest <the named test files> -v`

## Architecture decisions

- **Symlink plus CI download for `tools/clean_markup.py`.** GitHub Actions checks out only this repo, so the symlink is broken there. Both workflows already download `tools/printer.py`; the same step will fetch this file. The cost is that a courses change reaches this site's next build without review here.
- **Scripts that run in the CI build stay local** (`fix_heading_hierarchy.py`, `clean_dead_links.py`), because each symlink would need its own download step.
- **`grammar_check.py` and `rewrite_english.py` stay as they are.** They are already shared, with the real files here.
- **One scope check,** `in_scope(path)` in `tools/markup_hook.py`, used by the hook and both generators.
- **One-time conversion script,** archived after use. The courses' `convert_br_markup.py` has fixed folders and extra rules we don't need.
- **Tried in advance (2026-12-24, on scratch copies).** The conversion gave 1,021 `<br>` in 26 files with no text change. `sbs_check.py` gave the same findings, `verify_key.py` still exited 0, and the PDF and DOCX paths both produced line breaks. The full site build and the full PDF and DOCX files were not tried.

---

## Phase 1: rendering, before any source changes — *Fast*

- [x] **1.1 Link the shared module.** Run `ls -l tools/clean_markup.py`; it must not exist yet. Then run `ln -s ../../../dpd-pali-courses/tools/clean_markup.py tools/clean_markup.py`. The target has three `../` because it is relative to `tools/`.
  → verify: `uv run python -c "from tools.clean_markup import stack_table_cells; print(stack_table_cells('| a / b |', '<br>'))"` prints `| a<br>b |`.

- [x] **1.2 Download it in CI.** In `.github/workflows/deploy_site.yaml` and `.github/workflows/generate_documents.yaml`, add this step directly after the step that fetches `printer.py`, matching the file's indentation:
  ```yaml
  - name: Fetch clean_markup.py from dpd-pali-courses
    run: |
      rm -f tools/clean_markup.py
      curl -fsSL "https://raw.githubusercontent.com/digitalpalidictionary/dpd-pali-courses/main/tools/clean_markup.py" -o tools/clean_markup.py
  ```
  `rm -f` is needed because curl cannot write through a broken symlink. Leave `regen_patimokkha.yaml` alone; it doesn't use this module.
  → verify: both files parse with `yaml.safe_load`. In an empty scratch folder, make a broken `tools/clean_markup.py` symlink and run the two commands: the result is a regular file identical (`cmp`) to the courses' copy.

- [x] **1.3 Fix four existing slashes (decision 3).** Change only the slash spacing. Find each row by its text:
  - `docs/6-pali-class/advanced/apc-key-to-exercises-40-50.md`
    - `| ekassa | adj | masc.gen.sg | of / when a certain, a single |` → `of/when a certain, a single`
    - `| paccekabuddhassa | noun | masc.gen.sg | of / when Solitary Buddha |` → `of/when Solitary Buddha`
    - `| nhāyantassa | prp | masc.gen.sg | of / when bathing, taking a bath |` → `of/when bathing, taking a bath`
  - `docs/6-pali-class/sbs-per-analysis/per-54-ratana-sutta.md`
    - `| tathāgatena | noun | masc.ins.sg | with / by the Tathāgata, Thus-Gone One. |` → `with/by the Tathāgata, Thus-Gone One.`

  Leave the `atha` row (`then, also, and so, after that / but, rather, even`) as it is. It is meant to become two lines.
  → verify: `git diff --stat docs/` shows 2 files and 4 changed lines.

- [x] **1.4 Write `tests/test_markup_hook.py` first.** Give `page` as `SimpleNamespace(file=SimpleNamespace(src_path=...))`, as `tests/test_home_hook.py` does. One test for each case:
  - `6-pali-class/suttas/sn-35/35-247.md` with `| a / b |` → `| a<br>b |`
  - the same page with `| of/when |` → unchanged
  - the same page with the prose line `a / b` → unchanged
  - `6-pali-class/bhikkhu-patimokkha/004-pa-2.md` with `| a / b |` → unchanged
  - `5-anki/5-dhp/1-dhp-vocab.md` with `| a / b |` → unchanged
  - `in_scope` gives the same answer with and without a leading `docs/`

  → verify: `uv run pytest tests/test_markup_hook.py -v` fails because `tools.markup_hook` does not exist.

- [x] **1.5 Write `tools/markup_hook.py`:**
  ```python
  """MkDocs hook that turns a spaced slash in a table cell into a line break on the pali-class pages."""

  from typing import Any

  from tools.clean_markup import stack_table_cells

  # Same idea as tools/markup_hook.py in dpd-pali-courses, with a different folder scope: change both.
  SCOPE = "6-pali-class/"
  # Generated from data/patimokkha_word_by_word.tsv, where ` / ` is plain text.
  EXCLUDED = "6-pali-class/bhikkhu-patimokkha/"


  def in_scope(path: str) -> bool:
      """True when ` / ` means a line break in this page (path with or without a leading docs/)."""
      rel = path.replace("\\", "/").removeprefix("docs/")
      return rel.startswith(SCOPE) and not rel.startswith(EXCLUDED)


  def on_page_markdown(markdown: str, page: Any, config: Any, files: Any) -> str:
      """Stack spaced cell slashes as <br>."""
      if in_scope(page.file.src_path):
          return stack_table_cells(markdown, "<br>")
      return markdown
  ```
  Register it in `mkdocs.yaml` as the last item under `hooks:`: `  - tools/markup_hook.py`.
  → verify: the tests from 1.4 pass. Run `uv run python scripts/generate_mkdocs_yaml.py`, then `grep -n markup_hook mkdocs.yaml` still finds the line.

- [x] **1.6 Phase check.** Standard checks on `tools/markup_hook.py tests/test_markup_hook.py`, then `uv run mkdocs build`.
  → verify: all pass. In `site/`, the `atha` row of `apc-key-to-exercises-40-50` contains `after that<br` and the `ekassa` row contains `of/when`.

## Phase 2: PDF and DOCX — *Fast*

- [x] **2.1 PDF.** In `scripts/generate_pdfs.py`, import `stack_table_cells` from `tools.clean_markup` and `in_scope` from `tools.markup_hook`. In `main()`, replace the body of the `with open(...)` block that fills `data`:
  ```python
  with open(file_path, "r", encoding="utf-8") as f:
      content = f.read()
  if in_scope(file_path):
      content = stack_table_cells(content, "<br>")
  data.append((file_path, content))
  ```
  First confirm that `file_path` starts with `docs/`. If it is absolute, make it relative to the repo root before calling `in_scope`.
  → verify: `uv run python scripts/generate_pdfs.py suttas --html-only` runs and writes `output/pdf/suttas_debug.html`.

- [x] **2.2 DOCX.** In `scripts/generate_docx.py`, add the same two imports, and this constant next to `PAGEBREAK`:
  ```python
  OPENXML_BR = "`<w:r><w:br/></w:r>`{=openxml}"
  ```
  In `aggregate_markdown`, directly after `c = clean_markdown_content(content)`:
  ```python
  if in_scope(file_path):
      c = stack_table_cells(c, OPENXML_BR)
  ```
  Keep the workflow's DOCX step commented out.
  Deviation (2026-12-24): both generators get absolute paths from `get_markdown_files`, so both call `in_scope(os.path.relpath(file_path))`, and 2.3 also tests an absolute path.

  → verify: covered by 2.3.

- [x] **2.3 Tests.** Add `tests/test_stacked_cells_output.py`. Its sample page is a heading and a table with one `x / y` cell and one `of/when` cell:
  - `generate_docx.aggregate_markdown` with path `docs/6-pali-class/suttas/x.md`: the result contains `OPENXML_BR` once and still contains `of/when`.
  - the same with path `docs/6-pali-class/bhikkhu-patimokkha/x.md`: no `OPENXML_BR`, and `x / y` is unchanged.
  - convert the first result with `pypandoc` to a DOCX in `tmp_path`, unzip it, and find a plain `<w:br` with no `w:type="page"` in `word/document.xml`.
  - `generate_pdfs.build_html_document` with an already stacked page: the cell HTML is `<td>x<br/>y</td>`.

  → verify: all four pass; without the change from 2.2, the first one fails.

- [x] **2.4 Phase check.** Standard checks on `scripts/generate_pdfs.py scripts/generate_docx.py tests/test_stacked_cells_output.py`.
  → verify: all pass.

## Phase 3: convert the sources — *Fast*

- [x] **3.1 Save the baseline** in `temp/clean_markdown/before/` (`temp/` is git-ignored):
  - `COLUMNS=250 uv run python scripts/verify_key.py --dpd --report temp/clean_markdown/before/key_dpd.tsv > temp/clean_markdown/before/key.txt 2>&1`
  - `COLUMNS=250 uv run python scripts/epub_check.py > temp/clean_markdown/before/epub.txt 2>&1`
  - `COLUMNS=250 uv run python scripts/sbs_check.py docs/6-pali-class/suttas > temp/clean_markdown/before/sbs_suttas.txt 2>&1`
  - `COLUMNS=250 uv run python scripts/sbs_check.py docs/6-pali-class/sbs-per-analysis > temp/clean_markdown/before/sbs_per.txt 2>&1`
  - Copy `docs/6-pali-class` to `temp/clean_markdown/before/6-pali-class`.

  `COLUMNS` keeps long lines from wrapping differently between runs.
  → verify: `verify_key.py` exits 0; all five outputs are non-empty; the folder copy equals the original (`diff -r`).

- [x] **3.2 Write `tests/test_convert_table_br.py` first,** with one test per case:
  - middle: `| kammadhāraya\><br>bahubbīhi |` → `| kammadhāraya\> / bahubbīhi |`
  - several: `| sucira-<br>(or)<br>suciraṃ |` → `| sucira- / (or) / suciraṃ |`
  - space before: `| masc.nom.sg <br>(+ instr) |` → `| masc.nom.sg / (+ instr) |`
  - space after: `| 23741<br> 23742 |` → `| 23741 / 23742 |`
  - start of a cell, dropped: `| | <br>sg | pl |` → `| | sg | pl |`
  - end of a cell, dropped: `| the conversation<br> | vi |` → `| the conversation | vi |`
  - an escaped pipe is not a cell edge: `| a\|<br>b |` → `| a\| / b |`
  - a table row inside a fenced code block → unchanged
  - a prose line with `<br>` → unchanged
  - converting twice gives the same text as converting once

  → verify: the tests fail because the script does not exist.

- [x] **3.3 Write `scripts/convert_table_br.py`.** Start with a one-sentence docstring, use `from tools.printer import printer as pr`, and reuse `in_scope`. Dry run by default; `--apply` writes. The core, already tried:
  ```python
  FENCE = re.compile(r"^\s*(```|~~~)")
  TAG = re.compile(r"<br\s*/?>")
  LEADING = re.compile(r"((?<!\\)\|) *(?:<br\s*/?> *)+")
  TRAILING = re.compile(r" *(?:<br\s*/?> *)+((?<!\\)\|)")
  MIDDLE = re.compile(r"\s*<br\s*/?>\s*")


  def convert(text: str) -> tuple[str, int]:
      """Return the text with table-row <br> written as ` / `, and how many tags were handled."""
      out: list[str] = []
      fenced = False
      count = 0
      for line in text.split("\n"):
          if FENCE.match(line):
              fenced = not fenced
          elif not fenced and line.lstrip().startswith("|") and TAG.search(line):
              count += len(TAG.findall(line))
              line = LEADING.sub(r"\1 ", line)
              line = TRAILING.sub(r" \1", line)
              line = MIDDLE.sub(" / ", line)
          out.append(line)
      return "\n".join(out), count
  ```
  Before writing a file, compare old and new text with every `<br>`, `/` and whitespace character removed. If they differ, raise an error and write nothing.
  → verify: the tests from 3.2 pass and the dry run reports **1,021 tags in 26 files**, 930 of them in `draft-advanced-pali-course.md`.

- [x] **3.4 Apply it:** `uv run python scripts/convert_table_br.py --apply`.
  → verify: a second dry run reports 0 tags in 0 files, and `git diff --stat docs/` lists only in-scope files.

- [x] **3.5 Manual edits (decisions 4, 5 and 6).** Find each by its text:
  - `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md`, bold paragraph "When the preliminary duty has been completed": `Uposatha;<br>(or)<br>since today` → `Uposatha; (or) since today`
  - `docs/5-anki/other/reading-common-pali-phrases.md`: `<a class="link" href="">Fix it here</a>` → `[Fix it here](https://docs.google.com/forms/d/1Z8Jjt0-E0HNX7ygABIzAcrChG23M3IOyoZGQ-EDRzXY/viewform?)`
  - `docs/5-anki/4-vibhanga/1-vibhanga.md`, `docs/5-anki/5-dhp/1-dhp-vocab.md`, `docs/5-anki/8-parittas/1-parittas.md`: `usp=pp_url&amp;entry.` → `usp=pp_url&entry.`, once in each file. Change nothing else in the URLs.

  Keep the two HTML comments in `docs/6-pali-class/1-pali-class-adv.md`.
  → verify: `git diff` on these five files shows only these edits, apart from the table rows converted in `pubbakicca-analysis.md`.

- [x] **3.6 Check that no text was lost.** Compare `docs/6-pali-class` with the copy from 3.1, ignoring `<br>`, `/` and whitespace.
  → verify: every file is equal. Outside fenced and inline code, `docs/` has no `<br>`, no `<a` and no `&amp;`; only the two HTML comments remain.

- [x] **3.7 Compare the verifiers.** Run the four commands from 3.1 again into `temp/clean_markdown/after/` and `diff` the two folders.
  → verify: `verify_key.py` exits 0 and there are no new findings. Two differences are allowed: timings, and report rows that show ` / ` where they showed `<br>` (in the trial, one row: `vagga+iye` in `22-59.md`).

- [x] **3.8 Check that the build scripts leave the slashes alone.** Save `git diff | shasum`, run `bash scripts/web_preprocessing.sh`, and compare. Then run both again.
  → verify: the second run changes nothing. If the first run changed something, list it and confirm that no ` / ` was altered.

- [x] **3.9 Phase check.** Standard checks on `scripts/convert_table_br.py tests/test_convert_table_br.py`, also running `tests/test_verify_key.py`, `tests/test_fix_pali_tables.py` and `tests/test_sbs_check.py`. Then `uv run mkdocs build`.
  → verify: all pass. In `site/`, `35-247` shows `kammadhāraya` and `bahubbīhi` separated by `<br`, and no converted page shows ` / ` in a `<td>`.

## Phase 4: shared checks, in both repos — *Fast*

Before starting, run `git -C ../../dpd-pali-courses status --short`. If a file named in this phase is listed, apply stop rule 5.

- [x] **4.1 Save the courses' root results.** From the courses repo root: `uv run python kamma/edits/scripts/verify_roots.py --report temp/roots_before.tsv`.
  → verify: it reports `1 of 4114` (measured 2026-12-24). If course work has changed that since, use the new result as the baseline and note it here.

- [x] **4.2 Read roots written with a middle dot.** Many roots here are written `√kar･7 (do, make)`, where the number after `･` (U+FF65) is the root group. The script takes `√kar･7` as the root's name, so it finds no such root.
  - First add a test to the courses' `tests/test_verify_roots.py`: `| x | √kar･7 (do, make) |` gives one mention with root `√kar`, group `7` and gloss `do, make`, and the check reports no difference.
  - Then change the start of `INLINE` in `kamma/edits/scripts/verify_roots.py`:
    - old: `(√[^\s|,;()\[\]]+)(?: (\d))?`
    - new: `(√[^\s|,;()\[\]･]+)(?:[ ･](\d))?`
  - Change nothing else in the pattern.

  → verify:
  - the new test fails before the change and passes after it, together with the rest of `tests/test_verify_roots.py`
  - in the courses repo, the new report is identical (`cmp`) to `temp/roots_before.tsv`
  - from this repo, with `--folder docs/6-pali-class/<name> --report temp/<name>_roots.tsv`, `suttas` drops from 217 to **13** findings, `sbs-per-analysis` from 27 to **2**, and `bhikkhu-patimokkha` stays at **649**

- [x] **4.3 Let `verify_pdf_content.py` take a folder.** In the courses' `scripts/verify_pdf_content.py`, in the `if args.pdf and args.md:` branch:
  - when `args.md` is a folder, pass every `.md` file in it, sorted and including subfolders; when it is a file, behave as now
  - exit with 1 when words are missing; today this branch always exits 0
  - change the help of `--md` to `Specific MD file or folder`

  Leave the course volumes part alone. Add `tests/test_verify_pdf_content.py` in the courses repo with `extract_text` replaced by a fixed text: a folder with all words present exits 0; a folder with one extra 8-letter word exits 1 and names that word.
  → verify: both tests pass.

- [x] **4.4 Link it here.** Check that `scripts/verify_pdf_content.py` does not exist in this repo, then run `ln -s ../../../dpd-pali-courses/scripts/verify_pdf_content.py scripts/verify_pdf_content.py`. Add the dependency with `uv add "pdfminer-six>=20260107"`, the same as in the courses. CI doesn't run this script, so it needs no download step.
  → verify: `git diff pyproject.toml` shows one added line. `uv run python scripts/verify_pdf_content.py --help` works.

- [x] **4.5 Run it on new PDFs.** Run `uv run python scripts/generate_pdfs.py suttas` and `uv run python scripts/generate_pdfs.py sbs-per-analysis`, then for each: `uv run python scripts/verify_pdf_content.py --pdf output/pdf/<name>.pdf --md docs/6-pali-class/<name>`.
  Deviation (2026-12-24, review): the 0 result meant nothing, because the fuzzy fallback accepted any word in a long PDF. The one-PDF mode is now strict and ignores link URLs; the course volumes mode is unchanged. Result: `suttas` 0 missing, `sbs-per-analysis` 187, all from `pubbakicca-analysis.md`, which the index does not link, so the generators leave it out (older than this thread).

  → verify: no words missing in either. The older PDFs also gave 0.

- [x] **4.6 Phase check.** In the courses repo, standard checks on the two changed scripts and their two test files. In this repo, `uv run pytest tests/test_verify_key.py tests/test_sbs_check.py -v`.
  → verify: all pass, and `git -C ../../dpd-pali-courses status --short` adds only the files changed in this phase.

## Phase 5: records and the owner's look — *Fast*

- [x] **5.1 Save the root findings for a later thread.** Write `kamma/draft/patimokkha-root-meanings.md` from the 4.2 reports: the distinct pairs (root, current, DPD) with their counts, grouped by category. List the Pātimokkha first, then the 15 findings in `suttas` and `sbs-per-analysis`. State at the top that:
  - this waits for #31, which edits the same TSV
  - the rule is in `kamma/edits/common.md` → Root meanings
  - `r > m` (under `√kar`) and `aya` (under `√dis`) are not root meanings but false alarms

  → verify: the counts add up to 649, 13 and 2.

- [x] **5.2 This repo's `AGENTS.md`.** Under Project Principles, after Clean Markdown Sources, add:
  > **Reserved ` / ` (stacked table cell):** in `docs/6-pali-class/`, except `bhikkhu-patimokkha/`, a spaced slash `A / B` in a table cell is a line break: the build shows it as two lines on the web, in PDF and in DOCX. A tight slash (`of/when`) stays inline. So a spaced slash in a cell is never an inline separator. Alternatives in a cell are written ` / or / `. Implementation: `kamma/tech.md` → Clean markup conventions.

  → verify: `CLAUDE.md` shows the same text (check with `ls -l` whether it is a symlink; if not, tell the owner), and the scope matches `in_scope`.

- [x] **5.3 `kamma/tech.md`.** Add a section "Clean markup conventions" with: the rule; the files (`tools/clean_markup.py`, `tools/markup_hook.py`, both generators); that `clean_markup.py` is a symlink downloaded in CI; and the general rule that any symlinked module used by a CI build needs a download step in that workflow. Add `pdfminer-six` to the dependency list.
  → verify: both workflow names are correct, and no line numbers are cited.

- [x] **5.4 `README.md` in both repos.** Here, beside `scripts/verify_key.py`, register `verify_roots.py` and `verify_pdf_content.py` with the commands from 4.2 and 4.5. In the courses README, update the usage of `verify_pdf_content.py`.
  → verify: every command runs exactly as written.

- [x] **5.5 Sibling note in the courses' `AGENTS.md` (owner request).** Add a short section "Sibling scripts in study-tools" (`../sasanarakkha/study-tools`). Rule: after a serious change (bug fix, new check, changed behaviour) to a script listed there, tell the owner and suggest the matching change in study-tools; don't edit study-tools without approval. List:
  - **Same name in `scripts/`:** `check_sutta_links.py`, `clean_dead_links.py`, `fix_heading_hierarchy.py`, `generate_docx.py`, `generate_indexes.py`, `generate_mkdocs_yaml.py`, `generate_pdfs.py`, `web_preprocessing.sh`
  - **Different name (courses ↔ study-tools):** `scripts/fixing_tables.py` ↔ `scripts/fix_pali_tables.py`; `scripts/compare_md_sources.py` ↔ `scripts/compare_pali_sources.py`; `kamma/edits/scripts/verify_key.py` ↔ `scripts/verify_key.py`
  - **Same hook, different folder scope:** `tools/markup_hook.py`
  - **Shared by symlink, real file in the courses:** `tools/clean_markup.py`, `scripts/verify_pdf_content.py`, `kamma/edits/scripts/`, `kamma/audit/scripts/`. A change to `clean_markup.py` also reaches the study-tools site at its next build.
  - **Shared by symlink, real file in study-tools:** `scripts/grammar_check.py`, `scripts/rewrite_english.py`

  → verify: every listed path exists in its repo, `ls -l` confirms each symlink's direction, and nothing contradicts the existing study-tools notes in that file.

- [x] **5.6 Archive the conversion.** Run `git status --short scripts/convert_table_br.py`. If it is untracked, use plain `mv` to `scripts/archive/`; otherwise use `git mv`. Keep its test in `tests/` and load the script from its new path with `importlib.util.spec_from_file_location`, as `tests/test_epub_apply.py` does for its archived script. Then read `kamma/draft/clean-markdown.md` once more, confirm that this thread covers every point in it, and remove it with `git rm`.
  → verify: `uv run pytest tests/test_convert_table_br.py -v` passes, and no active script imports the archived one.

- [x] **5.7 Prepare the owner's look.** Run `uv run python scripts/generate_docx.py --folder suttas`; the PDFs exist from 4.5. Start the site with `uv run mkdocs serve -a 127.0.0.1:8001`. Give the owner these to check:
  - web: `suttas/sn-35/35-247`, `suttas/sn-35/35-70`, `advanced/apc-key-to-idioms`, `sbs-per-analysis/per-01-dedication-of-offerings`, `draft-advanced-pali-course` (the verb tables), and the `atha` row in `advanced/apc-key-to-exercises-40-50`
  - PDF: `output/pdf/suttas.pdf` and `output/pdf/sbs-per-analysis.pdf`
  - DOCX: `output/docs/suttas.docx`

  → verify: the owner says yes. Write the date and their words here: 2026-12-24, "ok good"

- [x] **5.8 Hand over to review.** List the changed files in both repos, and draft one commit message for each repo that names #27. Remind the owner that:
  - pushing `docs/` changes to `main` deploys the site
  - the `clean_markup.py` download uses the version on the courses' `main`
  - `verify_pdf_content.py` and `verify_roots.py` need a commit in the courses repo
  - the next step is `/kamma:3-review` on Opus

  → verify: `git status --short` in both repos shows only this thread's files and the earlier uncommitted files listed under Never do.
