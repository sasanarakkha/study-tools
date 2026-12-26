# Plan — Link colour contrast and distinction (both schemes)

**GitHub issue:** #18 — Colour of link needs to change to high contrast
https://github.com/sasanarakkha/study-tools/issues/18

Spec: `kamma/threads/20261105_link-contrast/spec.md`

## Architecture Decisions

1. **Scheme-scoped CSS variables in place, not a new global colour.** No single hue passes AA on both `#ffffff` and `#242424`, and light mode additionally needs to separate link from body text. So `identity/sbs.css` gets a light block (`:root, [data-md-color-scheme="default"]`) and a separate `[data-md-color-scheme="slate"]` block, patched in place. Smallest change that fixes both failures; no build step, no new file.
2. **Decision record — colours (owner-approved, measured):**

   | Element | Light (`#ffffff`, text `#212121`) | Dark (`#242424`, text `#c3bfbf`) |
   |---|---|---|
   | `.md-typeset a` | `#9c5a12` — 5.41:1, 2.98:1 vs text | `#d7b98e` — 8.29:1 |
   | `a:hover` | `#8a4b00` — 6.80:1, 1.26:1 vs base | `#efcfa0` — 10.42:1, 1.26:1 vs base |
   | `.md-nav__link--active` | `#9c5a12` | `#d7b98e` |
   | `--md-accent-fg-color` | `#8a4b00` | `#efcfa0` |

   Rejected: `#593e26` light (1.64:1 vs body text — the reported bug), `#c1775c` (4.48:1 on dark, under AA), `#b06a1a` hover (4.27:1 on white, under AA).
3. **`--md-accent-fg-color` is in scope.** Not decorative: Material resolves sidebar link hover/focus, meta/clipboard link hover and all focus `outline-color`s from it (verified in `main.*.css`). Leaving it brown would keep sidebar hover/focus invisible in dark mode — the same bug.
4. **Bold via one rule, weight 700.** `.md-typeset a { font-weight: 700 !important }` covers both schemes; hover rules set colour only, so the weight persists (verified by computed style, not by reading CSS). 700 is the standard bold step and doubles as the non-colour cue for WCAG 1.4.1; fallback to 600 only if the human check finds it too heavy.
5. **Two hard-coded browns need slate-scoped overrides**, because they are literal `color:` declarations: `.md-nav__link--active` (`#593e26`) and `.md-typeset a:hover` (`#7a5c43`). Overrides appended after the originals with the `[data-md-color-scheme="slate"]` prefix → win on specificity and order.
6. **Verification is a throwaway script in `temp/`** (git-ignored), parsing the actual declarations out of `identity/sbs.css` so it re-checks real state rather than an expectation list. Project rule: tests for data output, not UI styling.
7. **Computed styles checked in a real browser (added during Phase 2, drift record).** The spec requires weight verified by computed style, not by reading CSS, so `temp/check_computed_styles.py` drives headless Chrome (Playwright, `channel="chrome"`) against the built `site/` and reads `getComputedStyle` for base/hover colour, weight, sidebar-active colour, accent variable and focus outline, in both schemes. Same throwaway status as (6) — no committed test.

## Files in scope

- `identity/sbs.css` — the only file edited (variable blocks lines 1–9, nav-active/hover rules lines 25–30, plus new rules).
- `temp/check_link_contrast.py` — throwaway verification script (git-ignored, not committed).
- `temp/check_computed_styles.py` — throwaway browser computed-style check (git-ignored, not committed).

## Phase 1 — Reproduce both failures — *Fast*

- [x] Write `temp/check_link_contrast.py`
  - Parse `identity/sbs.css` for per-scheme: `--md-typeset-a-color`, `--md-accent-fg-color`, `.md-nav__link--active` colour, `.md-typeset a:hover` colour, and the `.md-typeset a` font weight.
  - Report for each: contrast against its scheme background (`#ffffff` / `#242424`), light-mode contrast against body text `#212121`, base-vs-hover contrast, and the declared weight.
  - Assert: all scheme/background pairs ≥ 4.5:1; light link vs body text ≥ 2.5:1; base-vs-hover ≥ 1.2:1; weight 700 present.
  → verify: `uv run python temp/check_link_contrast.py` exits non-zero, printing FAIL for dark rows (`1.58`, `2.54`), FAIL for light link vs body text (`1.64`), FAIL for weight (none declared). Paste actual output into this file below.

- [x] Record baseline output in this `plan.md`
  → verify: pasted output shows the real numbers from the run, and Phase 2 does not start until it is here.

**Baseline (pre-fix) output:**

Command: `uv run python temp/check_link_contrast.py` → exit 1 (7 failures).

```
Parsed identity/sbs.css — 26 rules, no expected values are hardcoded.

default scheme — background #ffffff, body text #212121
  [PASS] --md-typeset-a-color (body links) vs background: #593e26 = 9.80:1 (>= 4.5)
  [FAIL] --md-typeset-a-color (body links) vs body text: #593e26 vs #212121 = 1.64:1 (>= 2.5)
  [PASS] .md-nav__link--active vs background: #593e26 = 9.80:1 (>= 4.5)
  [info] .md-nav__link--active vs body text: #593e26 vs #212121 = 1.64:1 (not asserted)
  [PASS] --md-accent-fg-color (hover/focus) vs background: #593e26 = 9.80:1 (>= 4.5)
  [info] --md-accent-fg-color (hover/focus) vs body text: #593e26 vs #212121 = 1.64:1 (not asserted)
  [PASS] .md-typeset a:hover vs background: #7a5c43 = 6.11:1 (>= 4.5)
  [info] .md-typeset a:hover vs body text: #7a5c43 vs #212121 = 2.64:1 (not asserted)
  [PASS] default base-vs-hover: #593e26 vs #7a5c43 = 1.61:1 (>= 1.2)

slate scheme — background #242424, body text #c3bfbf
  [FAIL] --md-typeset-a-color (body links) vs background: #593e26 = 1.58:1 (>= 4.5)
  [FAIL] .md-nav__link--active vs background: #593e26 = 1.58:1 (>= 4.5)
  [FAIL] --md-accent-fg-color (hover/focus) vs background: #593e26 = 1.58:1 (>= 4.5)
  [FAIL] .md-typeset a:hover vs background: #7a5c43 = 2.54:1 (>= 4.5)
  [PASS] slate base-vs-hover: #593e26 vs #7a5c43 = 1.61:1 (>= 1.2)

Font weight — .md-typeset a
  [FAIL] weight (default): declared None -> None, expected '700'
  [FAIL] weight (slate): declared None -> None, expected '700'
  [PASS] hover does not reset weight: hover rules declaring font-weight: none

RESULT: FAIL — 7 check(s) failed
```

Matches the spec's measured state exactly: dark 1.58:1 / 2.54:1, light link-vs-body-text 1.64:1, no weight declared.

## Phase 2 — Fix the CSS — *Fast*

- [x] Split the shared variable block in `identity/sbs.css` into light + slate
  - Keep `:root, [data-md-color-scheme="default"]` for `--md-primary-fg-color*` (`#593e26`, `#7a5c43`, `#3d2614`) — header/tabs stay brown in both schemes.
  - Light block: `--md-accent-fg-color: #8a4b00 !important; --md-typeset-a-color: #9c5a12 !important;`
  - New `[data-md-color-scheme="slate"]` block after it: `--md-accent-fg-color: #efcfa0 !important; --md-typeset-a-color: #d7b98e !important;`
  → verify: `grep -n -A8 'data-md-color-scheme="slate"' identity/sbs.css` shows the slate block with `#d7b98e` / `#efcfa0`; `grep -c 'primary-fg-color: #593e26' identity/sbs.css` still 1 (header colour untouched).

- [x] Replace the light hard-coded state colours and add slate overrides
  - `.md-nav__link--active { color: #9c5a12 !important; }`
  - `.md-typeset a:hover { color: #8a4b00 !important; }`
  - `[data-md-color-scheme="slate"] .md-nav__link--active { color: #d7b98e !important; }`
  - `[data-md-color-scheme="slate"] .md-typeset a:hover { color: #efcfa0 !important; }`
  → verify: `grep -n 'nav__link--active\|md-typeset a:hover' identity/sbs.css` lists 4 rules (2 light, 2 slate) and no `#593e26` / `#7a5c43` remains in those two selectors.

- [x] Make body links bold in both schemes
  - Add `.md-typeset a { font-weight: 700 !important; }` with a comment noting it is the non-colour cue (WCAG 1.4.1), and that hover rules must not reset weight.
  → verify: `grep -n -A3 'md-typeset a {' identity/sbs.css` shows `font-weight: 700`; the hover rules contain no `font-weight`.

- [x] Phase verification: contrast + weight + build
  → verify: (a) `uv run python temp/check_link_contrast.py` exits 0 — all 8 background pairs ≥ 4.5:1, light link-vs-text ≥ 2.5:1, both base-vs-hover ≥ 1.2:1, weight 700 declared; (b) `uv run mkdocs build` completes; (c) `grep -c '9c5a12\|d7b98e' site/sbs.css` ≥ 2, proving both schemes survived into the copied artifact.

  **Results (all pass):**

  ```
  default: #9c5a12 5.41:1 vs white, 2.98:1 vs body text; hover #8a4b00 6.80:1; base-vs-hover 1.26:1
  slate:   #d7b98e 8.29:1 vs #242424; accent/hover #efcfa0 10.42:1; base-vs-hover 1.26:1
  weight:  700 in both schemes; no hover rule declares font-weight
  RESULT: PASS — all contrast and weight checks hold (exit 0)
  ```

  - `uv run mkdocs build` → exit 0, 6.15 s (only the pre-existing Material "mkdocs 2.0" nag).
  - `grep -c '9c5a12\|d7b98e' site/sbs.css` → **4** (both scheme blocks present in the artifact).
  - `uv run --with playwright python temp/check_computed_styles.py` → exit 0. Real browser, both schemes: base colour + hover colour exact per scheme, `fontWeight` **700** on both base and hover, sidebar active = base link colour, `--md-accent-fg-color` = hover colour, focus outline 1px present (`rgb(0,95,204)` light / `rgb(153,200,255)` slate — the UA default, visible on both).
  - Theme check: `main.*.css` contains no `font-weight` for `.md-typeset a`, so nothing competes with the `!important` 700.

## Phase 3 — Human check & wrap-up — *Fast*

- [~] Visual check of the built site in both schemes
  - Serve `site/` (`uv run mkdocs serve`) and check on a text-heavy page plus a link-dense page (Pātimokkha / an Anki index): (1) is a body link obviously a link without hovering, (2) hover shifts colour subtly, stays readable, stays bold, (3) sidebar active item legible, (4) hovered sidebar link legible, (5) keyboard focus ring visible. Repeat in light and dark.
  → verify: result recorded in this file per item × scheme — "ok" or a described problem. Any problem goes back to Phase 2 (weight 600 is the only approved fallback) before review.

  **Measured so far (programmatic, `temp/check_computed_styles.py`, index page):** items 1–5 hold in both schemes by computed value — link ≠ body text colour (`#9c5a12` vs `#212121`; slate same-luminance but different hue, per owner decision), hover shifts base↔hover 1.26:1 and stays 700, sidebar active = base link colour, accent-var-driven hover/focus correct, 1px focus outline present. **Awaiting the owner's eye check** on a text-heavy page and a link-dense page (Pātimokkha / Anki index), in both schemes, incl. `a code` inside links.

  **Screenshots inspected (headless Chrome, 1280×900, `temp/shot_*.png`):**
  - `index` light + dark — links clearly set apart: light amber-brown `#9c5a12` + bold vs neutral near-black body text; dark warm sand `#d7b98e` + bold vs grey body text. Bulleted link lists stay light on the eye at 700.
  - `bhikkhu-patimokkha/āvasathapiṇḍasikkhāpadaṃ` (root/grammar table) light + dark — table text, borders and th styling unchanged; no link styling leaks into table cells.
  - `a code` inside links: **none exist** in the built site (`grep '<a href=...><code'` → no matches), so that plan note is moot.
  - Not eyeballed by the owner yet — that remains the final gate.

- [x] Record results and clean up
  → verify: this `plan.md` holds the visual results; `git status --short` shows only `identity/sbs.css` modified plus the untracked thread dir; the throwaway script stays in git-ignored `temp/`.

  **Verified:** `git status --short` → `M identity/sbs.css`, `?? kamma/draft/`, `?? kamma/threads/20261105_link-contrast/` (pre-existing untracked, not from this thread). All three throwaway artifacts (`check_link_contrast.py`, `check_computed_styles.py`, `shoot.py` + `shot_*.png`) live under git-ignored `temp/`. Nothing under `docs/` or `mkdocs.yaml` touched.

  **Smoke gate:** the repo has no test suite (`tests/` absent, no `test_*.py` outside `temp/`, no pytest config), so the broad check is the full `uv run mkdocs build` of the entire docs corpus incl. hooks → **green, 6.15 s**. Both verification scripts re-run green after `ruff format`. `ruff check` clean; `pyright` (run with `--with playwright`) → 0 errors on both temp scripts. Pre-existing noise only: Material's "mkdocs 2.0" upgrade banner.

## Review & finalize (after Phase 3)

- `/kamma:3-review` — diff against the spec's "How we'll know it's done"; confirm header/tabs/primary colours untouched, light-mode base/link separation measured, and that no unrelated rule changed.
- `/kamma:4-finalize` — commit as `fix(css): high-contrast bold links for light and dark schemes (closes #18)`, post the summary comment on issue #18 and close it, update `tech.md` only if the styling conventions genuinely changed (expected: no change).

## Notes for the executing agent

- Re-read `identity/sbs.css` from disk immediately before editing — other sessions share this tree; the file is 156 lines and the whole CSS diff should stay small.
- Do not touch neighbouring rules (header height, Patimokkha table widths, fonts, `.md-typeset` font-size).
- Bold applies to *all* body links, including ones inside tables and code spans; if `a code` looks wrong in the human check, note it rather than special-casing without approval.
- If `mkdocs build` fails for a reason unrelated to `sbs.css` (stale `site/`, missing hook deps), record it as pre-existing and continue with the contrast check rather than fixing it here.
