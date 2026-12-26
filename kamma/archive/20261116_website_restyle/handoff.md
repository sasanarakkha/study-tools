# Handoff: website restyle (Issue #25), 2026-11-16

## State
Phases 1–4 and 5.1–5.7 done in `plan.md`. Only the owner sign-off gate 5.8 and Phase 6 (cleanup) are open. Nothing is committed.

**Update 2026-11-16:** the owner sent feedback, now added as plan Phase 5 (automatic light/dark, dark image twins). The sign-off gate moved from 4.3 to 5.8, and cleanup is now Phase 6.

**Next action:** wait for the owner's explicit yes (5.8, project "Visual Changes" rule). On yes: record the confirmation and date in 5.8, then do Phase 6 (`git rm -r kamma/draft/restyle/`, `rm -rf temp/restyle`, grep for live references, `uv run mkdocs build`). Then smoke gate, then "Run `/kamma:3-review`".

## Files touched
- `identity/sbs.css` (replaced with the prototype `sbs.p2.css`; only 2 comment banners reworded)
- New in `identity/`: `sbs-mark.svg`, `sbs-mark-ghost.svg`, `sbs-favicon-48.png`, `sbs-favicon.svg`
- `mkdocs.yaml` (logo, favicon, primary/accent custom, `home_hook` in hooks, copyright, extra.social; generator run afterwards, only `copyright` got line-wrapped)
- New: `tools/home_hook.py`, `tests/test_home_hook.py`
- `kamma/tech.md` ("Website Styling" rewritten), `README.md` (`identity/` and `tools/` lines)
- `kamma/threads/20261116_website_restyle/plan.md` (ticks, findings, deviation note)
- Scratch (gitignored): `temp/restyle_baseline_warnings.txt` (0), `temp/restyle_build_baseline.log`, `temp/mkdocs.hand.yaml`, `temp/site_nohook/`, `temp/restyle_check/` (screenshots)

## Validation run
- `uv run pytest tests/test_home_hook.py -v`: 7 passed. ruff check, ruff format, pyright, pyrefly: clean on the hook and the test.
- `uv run mkdocs build`: 0 warnings (baseline 0).
- Home article: 18 strings and 11 links identical with and without the hook.
- `git status docs/`: clean. No horizontal scroll at 500px on 7 pages.
- Smoke gate (full suite) NOT yet run. Never run bare `uv run pytest`; use targeted files.

## Deviation
Ran only `scripts/generate_mkdocs_yaml.py`, not `web_preprocessing.sh`, because the other steps rewrite `docs/` files.

## Not verified (owner to check on the deployed site)
Search results list (never loaded in the headless run), 404 page (absolute `/study-tools/` paths, can't render locally), real-browser favicon, mobile nav drawer, hover/focus states, non-Chrome browsers.

## Known issues / notes
- PRE-EXISTING: `identity/sbs-pdf*.css` and `identity/fonts/` are already published in `site/`.
- The unrelated dirty files (`kamma/audit/*`, `kamma/threads/20261113_audit_recheck/`) belong to other work; do not touch them.
- A local server may still be running on port 8765 (`site/`); kill it if the port is needed.
- Failed attempt: the first ruff call used a quoted `$F` variable under zsh and errored; use an array.

## Owner decisions
Proposal 2, favicon candidate A, standard header with logo, lockups not on the site, download-button style on all release links, delete `kamma/draft/restyle/` after the thread completes.

## Update (Phase 5 done)
New: `tools/dark_image_hook.py`, `tests/test_dark_image_hook.py`; `pillow` added to `pyproject.toml`/`uv.lock`; `identity/sbs.css` (two `sbs-auto-*` filter rules); `mkdocs.yaml` (auto palette entry, third hook); `kamma/tech.md`, `README.md`. 14 tests pass (two targeted test files); ruff, pyright, pyrefly clean. Build: 0 warnings; 9 pairs, 6 `sbs-auto-dark`, 19 `sbs-auto-light`; `git status docs/` clean. Screenshots: `temp/restyle_check/round1/`. Local server on 8765 serves `site/`. Smoke gate (targeted test files only) still to run after sign-off.
