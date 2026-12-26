# Plan: AI-Assisted English Rewriting for docs/ (Pāḷi-aware)

## Architecture Decisions

- **Single script** at `scripts/rewrite_english.py` (not in `scripts/cl/`) — self-contained, no separate lib
- **Direct OpenRouter HTTP calls** via `requests` (already a project dependency) — no lib imports from dps
- **Interactive paragraph-by-paragraph loop:** show → [s/k/q] → send/skip → show suggestion → [a/r/q] → write or discard
- **Pāḷi protection via system prompt:** model instructed to preserve all words with diacritics and Buddhist proper nouns exactly as-is
- **Test mode:** `--test` / `-t` flag switches to free OpenRouter models; default uses paid models
- **File persistence:** each accepted change written immediately (no buffer/staged commits)
- **python-dotenv:** load `OPENROUTER_API_KEY` from `.env` in project root

## Critical Files to Create/Modify

- New: `scripts/rewrite_english.py`
- New: `temp/rewrite_english_fixture.md` (for testing)
- Modified: `pyproject.toml` (add `python-dotenv` dependency)
- Modified: `README.md` (register script in Script Registry section)

---

## Phase 1 — Dependencies & Core Script

### Task 1.1 — Add python-dotenv dependency
- [x] Run: `uv add python-dotenv`
- → verify: `uv run python -c "from dotenv import load_dotenv; print('ok')"` outputs `ok`

### Task 1.2 — Create `scripts/rewrite_english.py` with full implementation
- [x] Write script with:
  1. **Imports & constants:**
     - `OPENROUTER_API_KEY` from `.env`
     - `TEST_MODE = "--test" in sys.argv or "-t" in sys.argv`
     - `WORK_MODELS = ["deepseek/deepseek-v3.2", "qwen/qwen-2.5-72b-instruct"]`
     - `TEST_MODELS = ["nvidia/nemotron-3-nano-30b-a3b:free", "openai/gpt-oss-120b:free", "arcee-ai/trinity-large-preview:free", "minimax/minimax-m2.5:free"]`
     - `MODELS = TEST_MODELS if TEST_MODE else WORK_MODELS`
     - `SYSTEM_PROMPT` instructing preservation of Pāḷi terms and markdown

  2. **`split_into_chunks(text: str) -> list[dict]`** function:
     - Split on double newlines
     - Return list of `{"text": str, "type": "prose"}`
     - Mark `"skip"` (never send to AI): headings (`#...`), code blocks (triple backticks or 4-space indent), empty lines
     - Mark `"prose"`: everything else (including list items, which user can skip interactively)

  3. **`rewrite_paragraph(text: str) -> str`** function:
     - Try each model in `MODELS`
     - POST to `https://openrouter.ai/api/v1/chat/completions` with:
       - `headers`: `Authorization: Bearer {OPENROUTER_API_KEY}`, `Content-Type: application/json`, `HTTP-Referer: https://localhost`, `X-Title: English Rewriter`
       - `json`: `{"model": model, "messages": [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": text}], "max_tokens": 2048, "temperature": 0.3}`
       - `timeout`: 30 seconds
     - Return `data["choices"][0]["message"]["content"].strip()`
     - On exception: log "Model X failed...", try next; if all fail, raise

  4. **`process_file(path: Path)`** function:
     - Load file text
     - Split into chunks
     - Filter to prose chunks only
     - Interactive loop per chunk:
       ```
       for i, chunk in enumerate(prose_chunks, 1):
           print(f"\n--- Paragraph {i}/{len(prose_chunks)} ---")
           print(chunk["text"])
           print()
           action = input("[s]end to AI  [k]skip  [q]uit: ").strip().lower()

           if action == "q":
               pr.warning("Quit — file saved with changes so far.")
               break
           if action != "s":  # k or invalid → skip
               continue

           print("  Sending...")
           suggestion = rewrite_paragraph(chunk["text"])

           print("\n--- Suggestion ---")
           print(suggestion)
           print()
           decision = input("[a]ccept  [r]eject  [q]uit: ").strip().lower()

           if decision == "q":
               pr.warning("Quit — file saved with changes so far.")
               break
           if decision == "a":
               content = content.replace(chunk["text"], suggestion, 1)
               path.write_text(content)
               pr.yes("accepted")
           else:  # r or invalid → reject
               print("  rejected, keeping original")
       ```

  5. **`main()`** function:
     - Parse args: `target` (file or folder path)
     - Check `OPENROUTER_API_KEY` exists; exit if missing
     - If `target` is a file: `process_file(target)`
     - If `target` is a directory: `sorted(target.rglob("*.md"))` and process each
     - If not found: exit with error

- → verify: `uv run scripts/rewrite_english.py --help` shows usage; `uv run scripts/rewrite_english.py -t temp/rewrite_english_fixture.md` runs without errors (before fixture exists, will fail on file not found — that's OK)

### Task 1.3 — Make script executable
- [x] `chmod +x scripts/rewrite_english.py`
- → verify: `ls -l scripts/rewrite_english.py` shows `-rwxr-xr-x`

---

## Phase 2 — Integration Test

### Task 2.1 — Create test fixture
- [x] Create `temp/rewrite_english_fixture.md` with:
  ```markdown
  # Test Fixture for English Rewriting

  This is a good paragraph that should come back mostly unchanged.

  The sutta Majjhima Nikāya it is very important for the practitioners of Dhamma.
  This paragraph has awkward English mixed with Pāḷi terms that must be preserved.

  ```python
  # This is a code block and should not be offered to the user
  def hello():
      print("This should be skipped")
  ```

  - List item with some English that could be rewritten
  - Another list item with Dhamma and Pāḷi terms mixed in
  ```

- → verify: file exists and is readable

### Task 2.2 — Run manual integration test
- [x] Run: `uv run scripts/rewrite_english.py --test temp/rewrite_english_fixture.md`
- [x] Interact: skip the heading, send paragraph 1, accept, send paragraph 2, reject
- [x] Check output:
  - Heading never appears as a prompt ✓
  - Code block never appears as a prompt ✓
  - Paragraph 1 accepted → changes written to file ✓
  - Paragraph 2 rejected → original preserved ✓
  - Pāḷi terms (Majjhimā, Nikāya, sutta, Dhamma, Pāḷi) in accepted suggestion are **identical** to original ✓

- → verify: `git diff temp/rewrite_english_fixture.md` shows only the accepted paragraph changed

---

## Phase 3 — Documentation

### Task 3.1 — Add to README.md Script Registry
- [x] Find the "## Scripts" or "## Script Registry" section in README.md
- [x] Add entry:
  ```markdown
  ### `scripts/rewrite_english.py`
  Interactive AI-assisted English rewriting for markdown files using OpenRouter.
  Usage: `uv run scripts/rewrite_english.py <file_or_folder>`
  Add `--test` or `-t` to use free models during development.
  Requires: `OPENROUTER_API_KEY` in `.env`
  ```

- → verify: README.md contains the entry in the Script Registry section

---

---

## Phase 4 — Grammar Check Script (LanguageTool)

### Task 4.1 — Add `language-tool-python` dependency
- [x] Run: `uv add language-tool-python`
- → verify: `uv run python -c "import language_tool_python; print('ok')"` outputs `ok`

### Task 4.2 — Create `scripts/grammar_check.py`
- [x] Write script with:
  1. **Imports & constants:**
     - `language_tool_python`, `re`, `sys`, `tty`, `termios`, `json`, `Path`
     - `from tools.printer import printer as pr`
     - `PALI_ASCII_TERMS = ["Sutta", "Nibbana", "Dhamma", "Vinaya", "Nikaya", "Bhikkhu", "Pali", "SBS"]`
     - `EXCEPTIONS_FILE = Path("temp/grammar_exceptions.json")`

  2. **`load_exceptions() -> set[str]`:**
     - If `EXCEPTIONS_FILE` exists: `return set(json.loads(EXCEPTIONS_FILE.read_text()))`
     - Else: `return set()`

  3. **`save_exception(exceptions: set, rule_id: str, matched_text: str)`:**
     - Key: `f"{rule_id}::{matched_text}"`
     - `exceptions.add(key)`
     - `EXCEPTIONS_FILE.write_text(json.dumps(sorted(exceptions), indent=2))`

  4. **`extract_pali_words(text: str) -> list[str]`:**
     - `re.findall(r'\b\w*[^\x00-\x7F]\w*\b', text)` returns all words containing non-ASCII chars
     - Return combined with `PALI_ASCII_TERMS`

  5. **Copy `split_into_chunks_lossless(text)` verbatim from `rewrite_english.py`**

  6. **Copy `get_key()` verbatim from `rewrite_english.py`**

  7. **`check_paragraph(tool, text: str, exceptions: set) -> list`:**
     - Call `tool.check(text)`
     - Build Pāḷi span set: find positions of all Pāḷi words in `text`
     - Filter out matches that:
       - Have no replacements
       - Fall inside a Pāḷi word span
       - Have exception key `f"{match.ruleId}::{text[match.offset:match.offset+match.errorLength]}"` in `exceptions`
     - Return remaining matches

  8. **`apply_fix(text: str, match) -> str`:**
     - `text[:match.offset] + match.replacements[0] + text[match.offset + match.errorLength:]`

  9. **`process_file(path: Path, tool, exceptions: set)`:**
     ```
     content = path.read_text()
     chunks = split_into_chunks_lossless(content)
     for chunk in chunks:
         if chunk["type"] != "prose":
             continue
         matches = check_paragraph(tool, chunk["text"], exceptions)
         if not matches:
             continue
         for match in matches:
             matched_text = chunk["text"][match.offset:match.offset+match.errorLength]
             before = chunk["text"][max(0, match.offset-30):match.offset]
             after  = chunk["text"][match.offset+match.errorLength:match.offset+match.errorLength+30]
             print(f"\n  Rule:    {match.ruleId}")
             print(f"  Message: {match.message}")
             print(f"  Context: ...{before}[{matched_text}]{after}...")
             print(f"  Fix:     '{matched_text}' → '{match.replacements[0]}'")
             print()
             while True:
                 print("[enter] accept  [e]xception  [q]uit: ", end="", flush=True)
                 key = get_key()
                 if key == "\r":
                     print("accept")
                     chunk["text"] = apply_fix(chunk["text"], match)
                     path.write_text("".join(c["text"] for c in chunks))
                     pr.yes("fix applied")
                     break
                 elif key.lower() == "e":
                     print("exception")
                     save_exception(exceptions, match.ruleId, matched_text)
                     pr.yes(f"added to exceptions: {match.ruleId}::{matched_text}")
                     break
                 elif key.lower() == "q":
                     print("quit")
                     pr.warning("Quit — file saved with changes so far.")
                     return
                 else:
                     print("\r" + " " * 40 + "\r", end="", flush=True)
     ```

  10. **`main()`:**
      - Parse args: `target` (file or folder); `--help`/`-h` prints usage
      - `exceptions = load_exceptions()`
      - `pr.green("Initializing LanguageTool...")`
      - `tool = language_tool_python.LanguageTool('en-US')`
      - If file: `process_file(target, tool, exceptions)`
      - If dir: `for f in sorted(target.rglob("*.md")): process_file(f, tool, exceptions)`
      - If not found: `pr.error(...); sys.exit(1)`

- → verify: `uv run scripts/grammar_check.py --help` shows usage (or at minimum no import error)

### Task 4.3 — Make executable
- [x] `chmod +x scripts/grammar_check.py`
- → verify: `ls -l scripts/grammar_check.py` shows `-rwxr-xr-x`

### Task 4.4 — Manual integration test
- [x] Ensure `temp/rewrite_english_fixture.md` has at least two deliberate errors (e.g., "The sutta it is very important" and a deliberate misspelling)
- [x] Run: `uv run scripts/grammar_check.py temp/rewrite_english_fixture.md`
- [x] Observe:
  - Pāḷi terms (Nikāya, Majjhima, etc.) NOT shown as errors
  - Error 1 shown → press `[enter]` to accept → fix written
  - Error 2 shown → press `[e]` to add exception → saved to `temp/grammar_exceptions.json`
- [x] Run script again on same file
- [x] Observe: Error 2 no longer shown (exception is filtered)
- → verify: `git diff temp/rewrite_english_fixture.md` shows only error 1 fix; `temp/grammar_exceptions.json` contains error 2 key

### Task 4.5 — Register in README.md
- [x] Find the Script Registry section in `README.md`
- [x] Add entry:
  ```markdown
  ### `scripts/grammar_check.py`
  Grammar and spelling check for markdown files using LanguageTool (offline, no API key needed).
  Usage: `uv run scripts/grammar_check.py <file_or_folder>`
  Pāḷi terms with diacritics are automatically ignored.
  ```
- → verify: README.md contains the entry

---

## Phase 5 — Session State Persistence for `rewrite_english.py`

### Task 5.1 — Add state tracking to `scripts/rewrite_english.py`
- [x] Edit `scripts/rewrite_english.py` to add:

  1. **New imports:** `import json`, `import hashlib`

  2. **New constant:** `STATE_FILE = Path("temp/rewrite_english_state.json")`

  3. **`load_state() -> set[str]`:**
     - If `STATE_FILE` exists: `return set(json.loads(STATE_FILE.read_text()))`
     - Else: `return set()`

  4. **`save_state(state: set, text: str)`:**
     - Key: `hashlib.sha256(text.strip().encode()).hexdigest()`
     - `state.add(key)`
     - `STATE_FILE.write_text(json.dumps(sorted(state), indent=2))`

  5. **In `process_file(path: Path)`:** add `state` parameter → `process_file(path: Path, state: set)`
     - At top of function: load `state` is passed in (not loaded per-file)
     - In the prose chunk loop, before displaying the paragraph:
       ```python
       chunk_hash = hashlib.sha256(chunk["text"].strip().encode()).hexdigest()
       if chunk_hash in state:
           continue  # already reviewed — skip silently
       ```
     - After **every** user decision (skip `[enter]`, accept `[enter]` after suggestion, reject `[n]` after suggestion):
       ```python
       save_state(state, chunk["text"])
       ```
     - Note: save the **original** `chunk["text"]` hash (before applying fix), so the old paragraph is marked done

  6. **In `main()`:**
     - Add: `state = load_state()`
     - Pass `state` to every `process_file(...)` call

- → verify: `uv run scripts/rewrite_english.py --test temp/rewrite_english_fixture.md` — interact with all paragraphs; re-run → no paragraphs shown (all already reviewed)

### Task 5.2 — Manual integration test
- [x] Run: `uv run scripts/rewrite_english.py --test temp/rewrite_english_fixture.md`
- [x] Interact: skip paragraph 1, send paragraph 2 and accept, send paragraph 3 and reject
- [x] Re-run same command
- [x] Observe: none of the paragraphs shown again
- [x] Delete `temp/rewrite_english_state.json` and re-run → paragraphs appear again (reset works)
- → verify: `temp/rewrite_english_state.json` contains 3 hashes after first run

---

## End-to-End Verification

- [x] `uv run scripts/rewrite_english.py --test docs/1-pre-pali-study.md`
- [x] Walk through 3+ paragraphs manually: accept 1, reject 1, skip 1
- [x] Run: `git diff docs/1-pre-pali-study.md` → confirm only the accepted paragraph differs
- [x] Inspect the accepted paragraph: Pāḷi terms (Nikāya, sutta, Dhamma, etc.) are character-for-character identical to the original
