# Spec — Link colour contrast and distinction (both schemes)

**GitHub issue:** #18 — Colour of link needs to change to high contrast
https://github.com/sasanarakkha/study-tools/issues/18

Maintainer comment on the issue: *"on the https://sasanarakkha.github.io/study-tools/ find a suitable color for links which will work for light/dark modes."*
Follow-up from the owner while planning: *"light mode also need change — now almost no difference between normal text and the links"*, plus *"make sure links are bold, and hover change colour a bit, but it still visible and bold"*.

## Overview

`identity/sbs.css` (the site's only custom stylesheet — `extra_css: sbs.css` + `custom_dir: identity` in `mkdocs.yaml`) pins one brown for every colour scheme and never declares a font weight:

```css
:root,
[data-md-color-scheme="default"],
[data-md-color-scheme="slate"] {
    --md-primary-fg-color: #593e26 !important;
    --md-accent-fg-color: #593e26 !important;
    --md-typeset-a-color: #593e26 !important;
}
```

Material renders body links with **no underline** — `.md-typeset a{color:var(--md-typeset-a-color);word-break:break-word}` (verified in `site/assets/stylesheets/main.484c7ddc.min.css`) — so colour is the *only* cue separating a link from running text. Two separate failures follow.

**Failure 1 — dark mode is unreadable.** Slate background `#242424` (from `--md-default-bg-color: hsla(var(--md-hue),15%,14%,1)`, default hue 0, no `--md-hue` override in this project). `#593e26` on it = **1.58:1**, far below WCAG AA 4.5:1.

**Failure 2 — light mode links look like body text.** Light body text is `--md-default-fg-color: #000000de` → **`#212121`** (neutral, chroma 0). Link `#593e26` passes on the background (9.80:1 on white) but sits at **1.64:1 and near-identical luminance against the body text**, with only chroma 51 — i.e. "slightly brown black". This is the owner's actual complaint.

Bold weight is part of the fix, not decoration: it is the non-colour cue that WCAG 1.4.1 ("Use of Color") asks for, and it is what the owner asked for.

## Measured state (WCAG 2.1 relative luminance, computed from the real values)

| Element | Light on `#ffffff` | Dark on `#242424` |
|---|---|---|
| body text reference | `#212121` | `#c3bfbf` |
| `--md-typeset-a-color` | `#593e26` → 9.80:1 (but 1.64:1 vs text) | `#593e26` → **1.58:1 ❌** |
| `.md-nav__link--active` | `#593e26` → 9.80:1 | **1.58:1 ❌** |
| `--md-accent-fg-color` (sidebar hover/focus, focus rings, meta+clipboard hover) | `#593e26` → 9.80:1 | **1.58:1 ❌** |
| `.md-typeset a:hover` | `#7a5c43` → 6.11:1 | **2.54:1 ❌** |

## What it should do

**Light scheme (`default`)**
1. Body links `#9c5a12` — 5.41:1 on white, **2.98:1 against body text `#212121`**, chroma 138 (vs 0). Clearly a distinct amber-brown, not "black-ish".
2. Link hover `#8a4b00` — 6.80:1 on white, 1.26:1 relative to the base link colour (a visible-but-subtle shift, per the owner), still ≥ 4.5:1, still bold.
3. `.md-nav__link--active` `#9c5a12` and `--md-accent-fg-color` `#8a4b00`, so the sidebar's current page and sidebar hover/focus follow the same scheme.

**Dark scheme (`slate`)**
4. Body links `#d7b98e` — 8.29:1 on `#242424`, chroma 73 against chroma-4 grey text.
5. Link hover `#efcfa0` — 10.42:1 on `#242424`, 1.26:1 relative to the base link colour, still bold.
6. `.md-nav__link--active` `#d7b98e` and `--md-accent-fg-color` `#efcfa0`.

**Both schemes**
7. **Bold links:** `.md-typeset a { font-weight: 700 }`. Hover rules set colour only, so weight must remain 700 on hover (verify computed weight, not just source).
8. CSS only, in `identity/sbs.css`. No `docs/` change, no `mkdocs.yaml` change, no HTML.

## Assumptions & uncertainties

**Verified by reading real sources**
- `identity/sbs.css` is the only site stylesheet (`find` → one `sbs.css`, 156 lines); `mkdocs.yaml` wires it via `extra_css` + `custom_dir`.
- Current declarations and the four leaking selectors: `identity/sbs.css` lines 1–9 and 25–30 (read in full).
- Slate background `#242424`: `site/assets/stylesheets/palette.ab4e12ef.min.css` → slate `--md-default-bg-color:hsla(var(--md-hue),15%,14%,1)`; no `--md-hue` override anywhere in `mkdocs.yaml` or `identity/sbs.css`.
- Light body text `#000000de` → `#212121`: `site/assets/stylesheets/main.484c7ddc.min.css` `--md-default-fg-color`.
- Slate body text composite `#c3bfbf`: `hsla(var(--md-hue),15%,90%,0.82)` over `#242424`.
- No underline on body links: `main.*.css` `.md-typeset a{...word-break:break-word}` with no `text-decoration`.
- `--md-accent-fg-color` drives `.md-nav__link[href]:hover`, `.md-meta__link:hover`, `.md-clipboard:hover`, and focus `outline-color`s — grepped, not assumed.
- All contrast/chroma figures above were computed with the WCAG formula, not estimated.

**Assumptions**
- `font-weight: 700` is the right bold step: Inter Regular (400) is loaded for body text; browsers synthesise/embolden 700 acceptably for a system-font fallback. Not verified visually across fonts — covered by the human check.
- GitHub Pages serves the same build as local `uv run mkdocs build`; `extra_css` lands at `site/sbs.css` (confirmed: file exists from a previous build).

**Uncertainties / possible wrongness**
- Bold links on link-dense pages (Pātimokkha tables via `tools/patimokkha_hook.py`, Anki index pages) may read heavy; the human check covers this, and dropping to `600` is the fallback if it looks wrong.
- Perceived look ≠ contrast ratio; `#9c5a12` is a saturated amber-brown and may read orange on some displays. Owner sign-off on the built page is the final gate.
- Local `site/` is stale (May 3 2026), so rebuild output differs from what is checked in for unrelated reasons; only `sbs.css` is inspected.
- Dark-mode base link `#d7b98e` sits at 1.03:1 against slate body text (same luminance, different hue). Owner chose this (kept as previously approved); bold weight and hue carry the distinction.

## Constraints

- **Data preservation:** nothing under `docs/` changes.
- Single CSS file in `identity/`, no new build step, no SCSS pipeline (project has none).
- Existing `!important` cascade preserved; slate overrides must win by specificity (`[data-md-color-scheme="slate"]` prefix) **and** source order.
- `uv run mkdocs build` stays green.
- Colour values must keep AA (≥ 4.5:1) on their own background in both schemes.

## How we'll know it's done

- `identity/sbs.css` has a light block, a separate `[data-md-color-scheme="slate"]` block, scheme-scoped overrides for `.md-nav__link--active` and `.md-typeset a:hover`, and a `font-weight: 700` rule for `.md-typeset a`.
- Recomputed from the values actually in the file: all 8 element×scheme colour pairs ≥ 4.5:1; light link vs body text ≥ 2.5:1; base-vs-hover ≥ 1.2:1 in both schemes; weight for `.md-typeset a` = 700 and not reset by the hover rule.
- `uv run mkdocs build` succeeds and `site/sbs.css` contains both schemes' values.
- Human check of the built site, both schemes: body link is obviously a link (colour + bold), hover shifts colour subtly and stays readable and bold, sidebar active item and hovered sidebar link legible, focus ring visible.

## What's not included

- PDF theme colours (`identity/sbs-pdf*.css`) — release pipeline, not the website.
- Header/tabs/primary colours, typography size/spacing, table borders, status colours.
- Underline on links as an extra cue (owner chose bold instead of underline).
- A permanent automated CSS contrast test: the audit is a recorded one-off in `temp/` (project rule is tests for *data output*, not UI styling).
- Any global theme refresh.
