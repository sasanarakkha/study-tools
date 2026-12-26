# Spec: Website restyle — Proposal 2 "Sanctuary Sibling" (Issue #25)

**GitHub issue:** [sasanarakkha/study-tools#25](https://github.com/sasanarakkha/study-tools/issues/25)

> The original SBS site is available at https://sasanarakkha.org/. The sbs-study-tools site should resemble it while remaining distinct. Its logo must also be similar yet different, so users can tell them apart in a browser while recognizing a shared family.

## Overview

Restyle the MkDocs Material site so it reads as a sibling of sasanarakkha.org (ink + cream + copper, dark header/footer, outlined copper buttons, raised cream cards) while staying distinct (own lotus-over-book mark, copper-tile favicon, documentation layout). The design was prototyped and contrast-checked in `kamma/draft/restyle/` (committed in 6a8ddce); `kamma/draft/restyle/handoff.md` is the full design record and this spec implements its section 6. Once the owner has confirmed the look, the thread deletes `kamma/draft/restyle/`.

Owner decisions (2026-11-16): Proposal 2; favicon candidate A (copper tile); standard 2.4rem header with logo; accept the lotus-over-book mark; footer wording and three icon links as prototyped; lockups not used on the site; download-button styling on all release-download links; delete `kamma/draft/restyle/` after the thread is complete.

## Current behaviour (verified 2026-11-16)

- `mkdocs.yaml`: Material, `custom_dir: identity`, palette `primary: brown` / `accent: orange` for both schemes, no `logo`/`favicon`, `hooks: [tools/patimokkha_hook.py]`, `extra: {generator: false}`, `extra_css: [sbs.css]`, `extra_javascript: [sbs.js]`.
- `identity/sbs.css` (176 lines) is the only web stylesheet: forced brown header via `!important`, 26px compact header, logo hidden, bold links (WCAG 1.4.1 cue).
- `identity/` holds no logo/favicon files.
- `docs/index.md`: h1, three paragraphs, `---`, two paragraphs, a list of seven section links.
- `tools/patimokkha_hook.py` (36 lines) is the existing `on_post_page` + BeautifulSoup hook pattern.
- `scripts/generate_mkdocs_yaml.py` (run by `scripts/web_preprocessing.sh` line 22) loads `mkdocs.yaml` with `yaml.safe_load`, replaces only `nav`, and dumps with a `SafeDumper` subclass (`allow_unicode=True, sort_keys=False, default_flow_style=False`). YAML comments are lost.
- `.github/workflows/deploy_site.yaml` deploys on pushes touching `docs/**`, `mkdocs.yaml`, `identity/**` (this change touches the latter two, so merging to `main` deploys it).
- 21 files in `docs/` contain `releases/latest/download/` links.
- `kamma/tech.md` "Website Styling" documents the old colours (`#ffffff`/`#212121`, `#242424`/`#c3bfbf`).
- `README.md` line 84 describes `identity/`, line 85 `tools/`.

## What it should do

1. **Stylesheet:** replace `identity/sbs.css` with `kamma/draft/restyle/prototype/identity/sbs.p2.css`. Only reword comment banners that mention "proposal(s)"; no rule changes.
2. **Logo and favicon:** copy `sbs-mark.svg`, `sbs-mark-ghost.svg`, `sbs-favicon-48.png`, `sbs-favicon.svg` from the prototype into `identity/`. No other prototype assets (lockups, roundel, ink favicon, other PNG sizes) go into `identity/`, because everything there is published.
3. **Home page hook:** add `tools/home_hook.py` (from the prototype) that, only for `index.md`, adds `sbs-home` to `<body>`, wraps the h1 and pre-rule content in `.sbs-hero`, gives the last top-level `<ul>` class `sbs-cards` and moves it after the hero, and wraps the rest in `.sbs-home-foot`. It deletes nothing and returns the input unchanged if `h1`, `hr` or `ul` is missing. Add `tests/test_home_hook.py` (cases in handoff 6.3).
4. **`mkdocs.yaml`:** set `theme.logo`, `theme.favicon`, `primary: custom` / `accent: custom` in both palettes, add `tools/home_hook.py` to `hooks`, add `copyright` and `extra.social` exactly as in handoff 6.4. Everything else unchanged. Immediately run the generator once so the committed file is already in its dump format.
5. **Docs:** rewrite `kamma/tech.md` "Website Styling" to the new tokens (keep the slate-after-light rule, bold-link rule, functional `--md-accent-fg-color`; add copper `#B6825E` decoration-only on cream, and hero must not be positioned). Update `README.md` lines for `identity/` (logo files) and `tools/` (`home_hook.py`).
6. `identity/sbs.js`: no change.
7. **Cleanup (after owner sign-off):** `git rm -r kamma/draft/restyle/` and remove the gitignored `temp/restyle/` prototype builds.

## Assumptions & uncertainties

- **Verified:** all items under "Current behaviour"; the prototype files listed exist; the prototype hook is 70 lines using `bs4` (already a dependency).
- **Verified 2026-11-16 (scratchpad simulation of the generator's exact load/dump code on the current `mkdocs.yaml` plus every proposed key):** the round trip is lossless (re-loaded config equals input, including the `copyright` HTML and diacritics) and idempotent (second dump byte-identical). Only cosmetic effect: the long `copyright` scalar is line-wrapped in the file. No generator change is needed.
- **Assumed from the handoff, not re-run this session:** the prototype CSS renders as in `screens/p2_*.png`; colour contrast ratios in handoff section 5.
- **Unverified (handoff section 7):** prototype hook has not passed ruff/pyright/pyrefly; image border/shadow on screenshot-heavy pages (`docs/5-anki/general/`); search overlay, 404, mobile drawer, Russian/Tamil pages; real-browser favicon; non-Chrome browsers.
- `scripts/web_preprocessing.sh` runs the whole preprocessing pipeline and may touch other generated files; any such change is reported, not committed silently.

## Constraints

- No file in `docs/` is edited, added or removed (data-preservation rule). No raw HTML in markdown.
- No new dependencies, no web fonts.
- WCAG AA for all text/background pairs; links stay bold.
- Light and dark schemes both work; scheme toggle stays.
- Phone width: no sideways scroll; header title must not collide with icons.
- Do not give `.sbs-hero` a `position` (breaks Material's header title swap).
- Python checks (ruff, ruff format, pyright, pyrefly, targeted pytest) must pass. Never bare `uv run pytest`.
- The owner must confirm the look before cleanup and finalize (project "Visual Changes" rule).
- Pre-existing dirty files (`kamma/audit/owner-decisions.md` deletion, modified audit files, `kamma/threads/20261113_audit_recheck/`) belong to other work and are not touched.

## How we'll know it's done

- `uv run pytest tests/test_home_hook.py -v` passes; all four static checks are clean on the hook and test.
- After `bash scripts/web_preprocessing.sh`, `mkdocs.yaml` still holds every new key with unchanged values.
- `uv run mkdocs build` succeeds with no more warnings than the pre-change baseline.
- Built pages (home, `5-anki/1-sbs/1-sbs-vocab/`, `2-sbs-book/`, `6-pali-class/bhikkhu-patimokkha/002-pa/`) match `screens/p2_*.png` in light and dark, desktop and 500px width; home article keeps the same text strings and links as before the hook.
- `git status` shows no changes under `docs/`.
- The owner confirms the look.
- `kamma/draft/restyle/` is staged as deleted and nothing live references it.

## What's not included

- Any edit to `docs/`; PDF/DOCX stylesheets and `identity/fonts/`; web-font loading; imagery from the main site; changes to `site_name` or URLs.
- Proposals 1/3, the slate variant, lockups on the site.
- A regression test for the generator round trip (verified empirically; a test would duplicate the dumper defined inside `main()`).
- Fixing issues found in the unverified areas beyond what the restyle itself causes — they are recorded for the owner, not fixed silently.
