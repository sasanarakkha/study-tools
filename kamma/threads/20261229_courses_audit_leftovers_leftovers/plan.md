# Plan: leftovers of the courses audit leftovers thread

No GitHub issue. Spec: `spec.md` in this folder.

## Phase 1 — Fast

- [ ] 1.1 Remove the claim about localizing assets from README.md and `kamma/tech.md`.
  → verify: `git grep -n -i "localiz" -- README.md kamma/tech.md` shows no claim about `web_preprocessing.sh`
- [ ] 1.2 Delete the three uncalled functions from `scripts/generate_pdfs.py`.
  → verify: the validation commands in AGENTS.md pass; `uv run python scripts/generate_pdfs.py --html-only` gives the same three HTML files before and after
