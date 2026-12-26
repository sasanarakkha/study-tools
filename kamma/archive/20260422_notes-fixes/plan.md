# Plan: 20260422_notes-fixes

Resolves all NOTES.md issues + patimokkha nav buttons + table column widths.

---

## Phase 1 — Fix nav and index auto-generation (Issues 2, 3, 4)

### Task 1.1 — Fix `scripts/generate_mkdocs_yaml.py`
**Change A — Remove non-digit `.md` items from nav**

- [x] Delete the `non_digit_md` collection block (lines 43–48):
  ```python
  non_digit_md = sorted([
      item for item in dir_path.iterdir()
      if item.is_file() and item.suffix == ".md" and not is_digit_prefixed(item.name)
      and item.name != "index.md" and not item.name.startswith(".")
  ])
  ```
- [x] Change `all_children` line (line 51):
  ```python
  # FROM: all_children = digit_children + non_digit_md
  # TO:   all_children = digit_children
  ```
- [x] Delete the non-digit append loop (lines 86–88):
  ```python
  for child in non_digit_md:
      title = get_first_heading(child)
      items.append({title: str(child.relative_to(DOCS_DIR))})
  ```

**Change B — Fix promotion logic**

- [x] Change promotion condition to skip when `index.md` exists:
  ```python
  # FROM: if not is_root and len(all_children) == 1:
  # TO:   if not is_root and len(all_children) == 1 and not (dir_path / "index.md").exists():
  ```

→ verify: `uv run python scripts/generate_mkdocs_yaml.py` → inspect `mkdocs.yaml` nav: `custom-study`, `study-ways`, `sbs-daily-chanting-text`, `ru-test`, `sbs-per-analysis`, `sbs-per-ex` absent; `4-dictionaries/index.md` appears as section hub under "Dictionaries"

### Task 1.2 — Fix `scripts/generate_indexes.py`

- [x] Change promotion condition to skip when `.header.md` exists:
  ```python
  # FROM: if not is_root and len(digit_children) == 1:
  # TO:   if not is_root and len(digit_children) == 1 and not (dir_path / ".header.md").exists():
  ```

→ verify: `uv run python scripts/generate_indexes.py` → `docs/index.md` has Dictionaries link pointing to `4-dictionaries/index.md`

### Task 1.3 — Restore `docs/4-dictionaries/.header.md` (Issue 2)

- [x] Create `docs/4-dictionaries/.header.md`:
  ```markdown
  # Dictionaries

  In studying Pali digital dictionaries are invaluable resources. Here is a list of them.

  - [Digital Pali Dictionary](https://dpdict.org)

  - [Other Pali and Sanskrit dictionaries](https://github.com/digitalpalidictionary/other-dictionaries/releases/latest)

  - [Russian version of DPD](https://devamitta.github.io/dpd.rus/)

  - [Digital Pāḷi Dictionary with SBS examples](sbs-pali-dictionary.md)
  ```

→ verify: after running both scripts + `uv run mkdocs build`, Dictionaries section index shows all 4 links

---

## Phase 2 — mkdocs.yaml config fixes (Issues 6, 8, 7)

### Task 2.1 — Fix Material footer (Issue 6)

- [x] Remove `- hide.generator` from the `features:` list in `mkdocs.yaml`
- [x] Add after `plugins:` block:
  ```yaml
  extra:
    generator: false
  ```

→ verify: `uv run mkdocs build` → `grep "Material" site/index.html` returns no footer attribution

### Task 2.2 — Load sbs.js (Issue 8)

- [x] Add to `mkdocs.yaml` after `extra_css:`:
  ```yaml
  extra_javascript:
    - sbs.js
  ```

→ verify: header title is clickable in built site

### Task 2.3 — Register patimokkha hook

- [x] Add to `mkdocs.yaml`:
  ```yaml
  hooks:
    - tools/patimokkha_hook.py
  ```

→ complete after Phase 3

---

## Phase 3 — Patimokkha page enhancements (Issues 7 + nav buttons + table widths)

### Task 3.1 — Add `beautifulsoup4` dependency

- [x] Run: `uv add beautifulsoup4`
→ verify: `uv run python -c "from bs4 import BeautifulSoup; print('ok')"` prints `ok`

### Task 3.2 — Create `tools/patimokkha_hook.py`

- [x] Create the file with first line comment:
  `# Applies colspan to patimokkha translation rows and adds CSS class for proportional column widths.`

  Full content:
  ```python
  # Applies colspan to patimokkha translation rows and adds CSS class for proportional column widths.
  from bs4 import BeautifulSoup

  def on_post_page(output, page, config, **kwargs):
      if not page.file.src_path.startswith("6-pali-class/bhikkhu-patimokkha/"):
          return output

      soup = BeautifulSoup(output, "html.parser")
      for table in soup.find_all("table"):
          existing = table.get("class", [])
          table["class"] = existing + ["patimokkha-table"]

          headers = table.find_all("th")
          col_count = len(headers)
          if col_count == 0:
              continue
          tbody = table.find("tbody")
          if not tbody:
              continue
          for tr in tbody.find_all("tr"):
              tds = tr.find_all("td")
              if len(tds) > 1 and tds[0].get_text(strip=True) != "":
                  if all(td.get_text(strip=True) == "" for td in tds[1:]):
                      tds[0]["colspan"] = str(col_count)
                      for td in tds[1:]:
                          td.decompose()
      return str(soup)
  ```

→ verify: `uv run mkdocs build` → in `site/6-pali-class/bhikkhu-patimokkha/nidānuddeso/index.html`: tables have `class="patimokkha-table"`; translation row has `colspan="11"`

### Task 3.3 — Add patimokkha table CSS to `identity/sbs.css`

- [x] Append to `identity/sbs.css`:
  ```css
  /* Patimokkha tables: proportional column widths */
  .patimokkha-table {
      table-layout: fixed !important;
      width: 100% !important;
  }
  .patimokkha-table th:nth-child(1), .patimokkha-table td:nth-child(1) { width: 12%; }
  .patimokkha-table th:nth-child(2), .patimokkha-table td:nth-child(2) { width: 4%; }
  .patimokkha-table th:nth-child(3), .patimokkha-table td:nth-child(3) { width: 10%; }
  .patimokkha-table th:nth-child(4), .patimokkha-table td:nth-child(4) { width: 4%; }
  .patimokkha-table th:nth-child(5), .patimokkha-table td:nth-child(5) { width: 20%; }
  .patimokkha-table th:nth-child(6), .patimokkha-table td:nth-child(6) { width: 12%; }
  .patimokkha-table th:nth-child(7), .patimokkha-table td:nth-child(7) { width: 7%; }
  .patimokkha-table th:nth-child(8), .patimokkha-table td:nth-child(8) { width: 7%; }
  .patimokkha-table th:nth-child(9), .patimokkha-table td:nth-child(9) { width: 10%; }
  .patimokkha-table th:nth-child(10), .patimokkha-table td:nth-child(10) { width: 6%; }
  .patimokkha-table th:nth-child(11), .patimokkha-table td:nth-child(11) { width: 8%; }
  ```

→ verify: built patimokkha page — meaning column visibly wider than case; rows shorter

### Task 3.4 — Update `scripts/generate_patimokkha.py` for nav buttons

- [x] Update `generate_rule_page()` signature:
  ```python
  # FROM:
  def generate_rule_page(source: dict, df: pd.DataFrame, output_dir: Path) -> None:
  # TO:
  def generate_rule_page(source: dict, df: pd.DataFrame, output_dir: Path, sources: list[dict], idx: int) -> None:
  ```

- [x] Replace nav footer line (line 60):
  ```python
  # FROM:
  lines.append(f"\n[← Home](index.md) | [Feedback]({FEEDBACK_URL})")

  # TO:
  prev_link = f"[← previous]({sources[idx - 1]['source']}.md)" if idx > 0 else ""
  index_link = "[index](index.md)"
  feedback_link = f"[Feedback]({FEEDBACK_URL})"
  next_link = f"[next →]({sources[idx + 1]['source']}.md)" if idx < len(sources) - 1 else ""
  nav_parts = [p for p in [prev_link, index_link, feedback_link, next_link] if p]
  lines.append(f"\n{' | '.join(nav_parts)}")
  ```

- [x] Update call site in `main()`:
  ```python
  # FROM:
  for source in sources:
      generate_rule_page(source, df, output_dir)
  # TO:
  for idx, source in enumerate(sources):
      generate_rule_page(source, df, output_dir, sources, idx)
  ```

- [x] Check if xlsx is present: `ls temp/patimokkha.xlsx`
  - If present: run `uv run python scripts/generate_patimokkha.py` to regenerate all pages
  - If absent: update README to note that patimokkha pages need regeneration when xlsx is available

→ verify (when xlsx available): middle patimokkha page shows `← previous | index | Feedback | next →`; first page has no `← previous`; last page has no `next →`

---

## Phase 4 — Content updates (Issues 1, 5)

### Task 4.1 — Write README description (Issue 1)

- [x] Replace `README.md` with a full description:
  - What it is, what it produces, main sections
  - Local dev: `bash scripts/web_preprocessing.sh` + `uv run mkdocs serve`
  - Build: `bash scripts/web_preprocessing.sh && uv run mkdocs build`
  - Patimokkha regen: `uv run python scripts/generate_patimokkha.py [path/to/patimokkha.xlsx]`
  - Link to live site

→ verify: no TODO comment; covers all sections

### Task 4.2 — Fill template links (Issue 5)

- [x] In `docs/5-anki/templates/index.md` fill these `()` link targets:
  - Pali Class Vocab: `(class-front.md)` / `(class-back.md)`
  - Pali Class Grammar Forth: `(grammar-gramm-forth-front.md)` / `(grammar-gramm-forth-back.md)`
  - Pali Class Grammar Back: `(grammar-gramm-back-front.md)` / `(grammar-gramm-back-back.md)`
  - Pali Class Abbrev: `(grammar-abbrev-front.md)` / `(grammar-abbrev-back.md)`
  - Pali Class Sandhi Forth: `(grammar-sandhi-forth-front.md)` / `(grammar-sandhi-forth-back.md)`
  - Pali Class Sandhi Back: `(grammar-sandhi-back-front.md)` / `(grammar-sandhi-back-back.md)`
  - SBS Vocab: `(sbs-front.md)` / `(sbs-back.md)`
  - Pātimokkha word by word: `(pat-front.md)` / `(pat-back.md)`
  - DHP Vocab: `(dhp-front.md)` / `(dhp-back.md)`
  - Vibhanga: `(vibhanga-front.md)` / `(vibhanga-back.md)`
  - Advanced Suttas: `(suttas-front.md)` / `(suttas-back.md)`
  - Leave empty `()` for: Common Roots, Roots Class, Phonetic Class, Paritta

→ verify: `uv run mkdocs build` → templates page — all filled links clickable

---

## Phase 5 — Full Verification

- [x] `uv add beautifulsoup4` ✓
- [x] `bash scripts/web_preprocessing.sh` — clean
- [x] `uv run mkdocs build` — 0 errors
- [x] `uv run mkdocs serve` visual checks:
  - [x] Footer: "Material for MkDocs" gone
  - [x] Header title: clickable → homepage
  - [x] Nav: "Dictionaries" section present
  - [x] Root index: Dictionaries link present
  - [x] Nav: custom-study / study-ways / sbs-daily-chanting-text / ru-test / sbs-per-analysis / sbs-per-ex absent
  - [x] Templates page: filled links work
  - [x] Patimokkha tables: translation rows full-width, meaning column wider
  - [x] Patimokkha pages (if xlsx regen): nav buttons present
  ---

  ## Phase 6 — Review Fixes

  - [x] Rename `docs/6-pali-class/bhikkhu-patimokkha` to `3-bhikkhu-patimokkha` to fix orphaned folder issue.
  - [x] Update `scripts/generate_patimokkha.py` and `tools/patimokkha_hook.py` with new path.
  - [x] Update link in `docs/6-pali-class/2-patimokkha-class.md`.
  - [x] Modify `scripts/generate_indexes.py` to be inclusive of sub-folders while maintaining root surgicality.
  - [x] Final build verification — All legitimate content reachable via index or nav.

