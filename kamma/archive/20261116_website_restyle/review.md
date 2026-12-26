## Thread
- **ID:** 20261116_website_restyle
- **Objective:** Restyle the MkDocs site as Proposal 2 "Sanctuary Sibling" of sasanarakkha.org (Issue #25), plus owner round 1: automatic light/dark and dark-mode screenshots.

## Files Changed
- `identity/sbs.css` — replaced with the prototype stylesheet; two `sbs-auto-*` image filter rules added
- `identity/sbs-mark.svg`, `sbs-mark-ghost.svg`, `sbs-favicon-48.png`, `sbs-favicon.svg` — logo and favicon (new)
- `mkdocs.yaml` — logo, favicon, custom palette, automatic-scheme entry, `home_hook` + `dark_image_hook`, copyright, social links
- `tools/home_hook.py`, `tests/test_home_hook.py` — home page hero/cards/foot (new)
- `tools/dark_image_hook.py`, `tests/test_dark_image_hook.py` — `-d` twin pairing and auto-inversion classes (new)
- `pyproject.toml`, `uv.lock` — `pillow` declared (owner approved)
- `kamma/tech.md`, `README.md` — styling rules, hook and dark-screenshot docs
- `kamma/audit/site-audit/site-audit.md` — notes on home-page structure and `-d` twins for the audit's implementer
- `kamma/draft/restyle/` — deleted (69 files, `git rm`)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | blocking (process) | `plan.md` 5.8, 6.1 | Owner sign-off and cleanup open | Visual Changes rule | **Resolved:** owner "yes" 2026-11-16; Phase 6 done |
| 2 | nit | `mkdocs.yaml` auto palette entry | No `primary`/`accent`, so body starts as `indigo` before JS | No visible effect: `sbs.css` overrides every used var later at equal specificity; JS switches to `custom` | Optional: add `primary: custom`, `accent: custom` |
| 3 | nit | `tools/dark_image_hook.py` `_resolve` | `startswith("#")` repeats `"#" in src` | Dead condition | Drop it |
| 4 | nit | `tests/test_dark_image_hook.py` | No test for an unmeasurable (SVG/unreadable) twin-less image | Path exists, none in `docs/` today | Optional test |
| 5 | nit | `mkdocs.yaml` `copyright` | CC licence link is `http://` | Cosmetic | Use `https://` |

## Fixes Applied
- Finding 1: sign-off recorded in plan 5.8; Phase 6 cleanup done.
- Nits 2–5 applied on owner approval (2026-11-16): auto palette entry gets `primary/accent: custom` (built body now `custom`, not `indigo`); redundant `#` check dropped; two tests added (SVG and unreadable PNG without twin stay untouched; they pass on the existing code, so they are coverage tests, not test-first); licence link `https://`. Generator round trip on the edited `mkdocs.yaml`: byte-identical.
- Plan 5.7 note corrected: the Tamil " copy" item is a `.md` page, not a directory.

## Test Evidence
- `uv run ruff check`, `ruff format --check`, `pyright`, `pyrefly check --min-severity warn` (scope: both hooks + both test files) → clean
- `uv run pytest tests/test_home_hook.py tests/test_dark_image_hook.py -q` (scope: these two files only) → 16 passed
- `uv run mkdocs build` (whole site, before and after cleanup) → 0 warnings; 9 pairs, 6 `sbs-auto-dark`, 19 `sbs-auto-light`
- Built-site scan (all 49 article `<img>` in every page) → all handled, none with both classes
- Home article structure: `sbs-hero`, `sbs-cards` (7 items), `sbs-home-foot`; 11 links
- `git status docs/` → clean
- `coderabbit review --agent --base main --type uncommitted` (scope: 6 tracked modified files only; untracked hooks/tests not seen) → 0 findings

## Not Verified
- Search results list, 404 page, real-browser favicon, mobile nav drawer, non-Chrome browsers (owner checked the look; details not itemised).
- 500px horizontal scroll not re-measured after Phase 5 (CSS only adds `filter`).
- Full test suite not run (targeted files only, per project rule).

## Verdict
PASSED
- Review date: 2026-11-16
- Reviewer: Claude Opus 5.5 (fresh session, /kamma:3-review)
