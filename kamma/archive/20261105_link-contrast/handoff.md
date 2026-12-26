# Handoff — link contrast thread (issue #18)

## Status: Phase 1 + 2 done and verified; Phase 3 awaiting the owner's eye check

`identity/sbs.css` **is implemented** (one file, small diff). All colour/weight verification passes,
both by parsing the CSS and by `getComputedStyle` in headless Chrome. Only the human visual gate and
then `/kamma:3-review` remain.

Next action: **user confirms the look** (light + dark, text-heavy page + link-dense page). If something
reads wrong, weight 600 is the *only* approved fallback → back to plan Phase 2. If it reads right →
`/kamma:3-review` in a fresh session, then `/kamma:4-finalize` (commit
`fix(css): high-contrast bold links for light and dark schemes (closes #18)`, comment on and close #18).

## What is in `identity/sbs.css` now

- Header/tabs/primary browns untouched, in a block applying to both schemes.
- Light (`:root, [data-md-color-scheme="default"]`): `--md-typeset-a-color: #9c5a12`,
  `--md-accent-fg-color: #8a4b00`.
- `[data-md-color-scheme="slate"]` block *after* it: `#d7b98e` / `#efcfa0`.
- `.md-nav__link--active` + `.md-typeset a:hover` light values, plus two
  `[data-md-color-scheme="slate"]`-prefixed overrides appended after them.
- `.md-typeset a { font-weight: 700 !important }` with a comment saying hover must not reset weight.

## Verified numbers (post-fix)

| Check | Light `#ffffff` | Dark `#242424` |
|---|---|---|
| base link vs bg | `#9c5a12` 5.41:1 | `#d7b98e` 8.29:1 |
| hover/accent vs bg | `#8a4b00` 6.80:1 | `#efcfa0` 10.42:1 |
| base vs hover | 1.26:1 | 1.26:1 |
| base link vs body text | 2.98:1 (was 1.64:1) | same-luminance by owner decision |
| computed weight, base and hover | 700 | 700 |

Sidebar active = base link colour per scheme; `--md-accent-fg-color` resolves correctly; 1px focus
outline visible in both. `uv run mkdocs build` green (6.15 s, only the Material "mkdocs 2.0" nag).

## Tools left in `temp/` (git-ignored, throwaway, do not commit)

- `temp/check_link_contrast.py` — parses `identity/sbs.css`, recomputes every WCAG pair. `uv run python ...`
- `temp/check_computed_styles.py` — headless Chrome, real computed base/hover colour + weight + sidebar
  active + accent var + focus outline, both schemes. `uv run --with playwright python ...`
  (uses `channel="chrome"`; needs a local Chrome install)
- `temp/shoot.py` + `temp/shot_{index,patimokkha}_{default,slate}.png` — screenshots for the visual check.

Both checkers strip CSS comments before parsing — a comma inside a comment otherwise becomes a fake
selector that "applies to both schemes".

## Decisions already made — do not re-litigate

| Element | Light (`#ffffff`, body text `#212121`) | Dark (`#242424`, body text `#c3bfbf`) |
|---|---|---|
| `.md-typeset a` | `#9c5a12` | `#d7b98e` |
| `a:hover` | `#8a4b00` | `#efcfa0` |
| `.md-nav__link--active` | `#9c5a12` | `#d7b98e` |
| `--md-accent-fg-color` | `#8a4b00` | `#efcfa0` |
| weight | 700 | 700 |

Rejected: `#593e26` light (1.64:1 vs body text — the bug), `#c1775c` (4.48:1 dark), `#b06a1a` light
hover (4.27:1), underline instead of bold, `#e8a95c` dark link. Only approved fallback: weight 600 if
700 is too heavy on link-dense pages.

## Non-obvious findings worth keeping

- Material does **not** underline body links, so colour (+ our bold) is the only cue.
- `--md-accent-fg-color` drives sidebar hover, meta/clipboard hover and every focus outline — it is
  functional, not decorative, which is why it is in scope.
- Slate background is `#242424` (hue 0); light body text is `#212121`; slate body text `#c3bfbf`.
- `:root` and `[data-md-color-scheme="slate"]` have equal specificity, so the slate block must stay
  *after* the light block.
- `temp/` is git-ignored (`.gitignore:14`).
- `.md-header__topic a` and `.md-nav__link` are outside `.md-typeset`, so the bold rule does not leak.
- No page in the built site has `<a><code>`, so link-inside-code needs no special case.

## Working-tree state / cautions

- Branch `main`; `git status --short` → `M identity/sbs.css` plus untracked `kamma/draft/` and
  `kamma/threads/20261105_link-contrast/`. Nothing under `docs/` or `mkdocs.yaml` changed.
- Never stage/clean by directory or wildcard; other agent sessions share this tree.
- Scope discipline: link colour + weight only. Header/tabs/primary colours, compact-header rules,
  Patimokkha table widths, fonts and `.md-typeset` font-size are untouched.
