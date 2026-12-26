# Spec: AI-Assisted English Rewriting for docs/ (Pāḷi-aware)

## Overview
Create an interactive CLI script that improves English prose in `docs/` markdown files using OpenRouter AI, while preserving all Pāḷi terms and Buddhist vocabulary exactly as-is.

## What it should do

**Primary flow:**
1. User runs: `uv run scripts/rewrite_english.py [--test] <file_or_folder>`
2. Script processes each markdown file, splitting it into paragraphs
3. For each paragraph (skipping headings and code blocks):
   - Show the paragraph to the user
   - Prompt: `[s]end to AI  [k]skip  [q]uit`
   - If send: call OpenRouter to rewrite the paragraph for clarity/grammar/flow
   - Show the suggestion
   - Prompt: `[a]ccept  [r]eject  [q]uit`
   - If accept: write the change to the file immediately; if reject: keep original
4. Process moves to next paragraph
5. User can quit at any time — file is saved with changes so far

**Key behaviors:**
- Auto-skip headings (`#...`) and code blocks (triple backticks, indented 4 spaces)
- Offer list items for rewriting (user can skip interactively)
- Pāḷi terms (words with diacritics: ā, ī, ū, ṭ, ṇ, ṃ, ḷ, ḍ, ṅ, etc.) and Buddhist proper nouns (Sutta, Nibbana, Dhamma, Vinaya, Nikāya, Bhikkhu) must be preserved **exactly verbatim**
- Model selection: `--test` / `-t` flag uses free OpenRouter models; without flag uses paid work models
- **Session state persistence:** every paragraph decision (skip, send+accept, send+reject) is recorded by paragraph text hash in `temp/rewrite_english_state.json`; on next run, already-reviewed paragraphs are silently skipped — only new or changed paragraphs are offered

## Assumptions & uncertainties

- **Pāḷi detection:** Regex for diacritics catches ~95% of Pāḷi; system prompt instructs model to preserve all words with those diacritics + a small hardcoded list (Sutta, Nibbana, Pali, etc.)
- **OpenRouter API:** Key loaded from `.env` file in project root via `python-dotenv`
- **Markdown safety:** System prompt forbids altering markdown formatting — but user should visually confirm accepted changes don't break layout
- **Model fallback:** If primary model fails, tries next in list; if all fail, raises error and continues to next file/paragraph
- **File persistence:** Each accepted change writes to disk immediately (not buffered)
- **State key:** Paragraph text hash (SHA256 of stripped text) — if a paragraph changes (e.g., was accepted and rewritten), its hash changes and it re-appears as fresh content on the next run; to reset all state, delete `temp/rewrite_english_state.json`

## Constraints

- Must not add, remove, or alter markdown syntax (`**`, `*`, `[]`, `()`, headers, etc.)
- Must preserve all Pāḷi/Buddhist terms exactly as written
- OPENROUTER_API_KEY must be set in `.env` (script exits with error if missing)
- Timeout: 30 seconds per OpenRouter request

## How we'll know it's done

1. Script created at `scripts/rewrite_english.py` and executable
2. `--test` flag uses free models; default uses paid models
3. Manual test on fixture file shows:
   - Headings and code blocks never appear as prompts
   - User can send/skip/quit at paragraph level
   - User can accept/reject suggestions
   - Pāḷi terms in accepted suggestions are identical to original (no corruption)
   - Accepted changes persist to file; rejected changes are discarded
4. State persistence: re-run script on same file → already-reviewed paragraphs not shown again
5. Script registered in README.md with usage and example

## What's not included

- Automated testing suite (manual testing only)
- Batch mode without user approval
- Support for non-.md files

---

## Grammar Check Script (`scripts/grammar_check.py`)

### Overview

A separate script that auto-scans all prose paragraphs for grammar and spelling errors using LanguageTool — no AI, no API key, works offline. Unlike `rewrite_english.py`, there is no "send to AI?" gate: every prose paragraph is checked automatically and errors are shown interactively.

### What it should do

1. User runs: `uv run scripts/grammar_check.py <file_or_folder>`
2. Script loads exception list from `temp/grammar_exceptions.json` (created if missing)
3. Script loads the file(s) and splits into chunks (same logic as `rewrite_english.py`)
4. For each prose paragraph (skipping headings and code blocks):
   - Run LanguageTool check
   - Filter out matches that are in the exception list
   - If no remaining errors: silently continue
   - If errors found: for each match show:
     - The error message and rule
     - The problematic text highlighted in context
     - The suggested replacement
     - Prompt: `[enter] accept  [e]xception  [q]uit`
5. **Accept:** fix is written to file immediately
6. **Exception:** entry saved to `temp/grammar_exceptions.json`; that exact error never shown again in any future run
7. User can quit at any time — file saved with accepted fixes so far

### Key behaviors

- **No "send?" gate** — every paragraph is checked automatically
- **No plain skip** — every decision is permanent: either fix it or add to exceptions
- **Exception list persists across runs** — keyed by `ruleId + matched_text`; loaded at startup and filtered before showing any error
- **Pāḷi terms never flagged:** words with diacritics (ā, ī, ū, ṭ, ṇ, ṃ, ḷ, ḍ, ṅ) are extracted dynamically per paragraph; ASCII Buddhist terms (Sutta, Nibbana, Dhamma, Vinaya, Nikaya, Bhikkhu, Pali, SBS) are hardcoded — both sets are passed to LanguageTool's ignore list
- **Grammar AND spelling** — LanguageTool checks both
- **Offline, free** — no OpenRouter, no API key required

### Constraints

- Language: `en-US`
- Exception list stored at `temp/grammar_exceptions.json`
- LanguageTool requires Java (installed as part of `language-tool-python`)
- Must preserve Pāḷi terms exactly (never flagged, never "fixed")

### How we'll know it's done

1. `uv run scripts/grammar_check.py temp/rewrite_english_fixture.md` runs without error
2. Pāḷi terms with diacritics are NOT shown as spelling errors
3. A real grammar/spelling error IS shown with accept / exception / quit options
4. Accepted fix written to file; `git diff` confirms only that line changed
5. Adding an exception: re-run the script on same file — that error is no longer shown
6. Script registered in README.md
