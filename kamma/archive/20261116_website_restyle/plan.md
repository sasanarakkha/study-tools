# Plan: Website restyle — Proposal 2 "Sanctuary Sibling" (Issue #25)

**GitHub issue:** [sasanarakkha/study-tools#25](https://github.com/sasanarakkha/study-tools/issues/25)
**Spec:** `kamma/threads/20261116_website_restyle/spec.md`. Design record: `kamma/draft/restyle/handoff.md` (sections 5, 6, 6.8).

## Architecture Decisions

- **Lift the prototype unchanged.** `sbs.p2.css` and `home_hook.py` are already built and screenshotted. Only comment wording and typing fixes are allowed, so the result still matches `screens/p2_*.png`.
- **Home page via an `on_post_page` hook, not front matter or edits to `docs/index.md`.** Follows the `tools/patimokkha_hook.py` pattern and keeps the markdown clean.
- **Colours through `primary: custom`/`accent: custom` + CSS variables.** Removes every `!important` override.
- **Only 4 asset files go into `identity/`.** Everything in `custom_dir` is published.
- **`mkdocs.yaml` round trip: checked, not code-guarded.** The scratchpad simulation (2026-11-16) showed the generator's load/dump keeps the config identical and is idempotent. Guard: run the generator right after the hand edit, commit its output, and check the built HTML. No regression test, because it would copy the dumper defined inside `main()`.
- **The prototype folder is deleted last** (`git rm -r`), after the owner confirms the look, since every step copies from it.

## Phase 1 — Assets, stylesheet, config

- [x] 1.1 Capture a baseline: `uv run mkdocs build 2>&1 | grep -c WARNING > temp/restyle_baseline_warnings.txt`.
  → verify: the file exists and holds a number. (Result: 0 warnings.)
- [x] 1.2 Copy `kamma/draft/restyle/prototype/identity/sbs.p2.css` over `identity/sbs.css`. Reword the comment banners that say "proposal(s)" so they describe each section instead.
  → verify: `grep -ci proposal identity/sbs.css` → 0. Strip comments from both files and `diff` them → no differences.
- [x] 1.3 Copy `sbs-mark.svg`, `sbs-mark-ghost.svg`, `sbs-favicon-48.png` and `sbs-favicon.svg` from the prototype into `identity/`.
  → verify: `ls identity` shows exactly these 4 new files next to the existing ones.
- [x] 1.4 Edit `mkdocs.yaml` as in handoff 6.4:
  - `theme.logo`, `theme.favicon`
  - `primary: custom` and `accent: custom` in both palette entries
  - add `tools/home_hook.py` as the second item under `hooks`
  - `copyright`, `extra.social` (3 items)
  - change nothing else
  → verify: `git diff mkdocs.yaml` shows only these keys.
- [x] 1.5 Round-trip guard: `bash scripts/web_preprocessing.sh` (DEVIATION: ran only `uv run python scripts/generate_mkdocs_yaml.py`, because the other steps rewrite docs/ files and the spec forbids docs edits; result: keys intact, only `copyright` wrapped, nav unchanged, docs/ clean), then `git diff mkdocs.yaml` and `git status`.
  → verify: the diff from HEAD still contains every key from 1.4 with unchanged values. Wrapping of the `copyright` line is acceptable. `nav` is unchanged. Run `uv run python -c "import yaml;c=yaml.safe_load(open('mkdocs.yaml'));print(c['theme']['logo'],c['theme']['favicon'],c['hooks'],len(c['extra']['social']),c['copyright'][:40])"` → `sbs-mark.svg sbs-favicon-48.png ['tools/patimokkha_hook.py', 'tools/home_hook.py'] 3 Sāsanārakkha Buddhist Sanctuary · <a hre`. Report any other file the pipeline changed; do not commit it.

## Phase 2 — Home page hook

- [x] 2.1 Write `tests/test_home_hook.py` with the 7 cases from handoff 6.3. The fixture includes `<body>` and `<article class="md-content__inner">`. Each test must fail for its own reason.
  → verify: `uv run pytest tests/test_home_hook.py -v` fails with an ImportError, because the hook doesn't exist yet. Paste the output here.
- [x] 2.2 Copy `kamma/draft/restyle/prototype/tools/home_hook.py` to `tools/home_hook.py`. Its first line stays a one-sentence purpose. Fix typing to the `tools/patimokkha_hook.py` style.
  → verify, all clean:
    - `uv run ruff check --fix tools/home_hook.py tests/test_home_hook.py`
    - `uv run ruff format tools/home_hook.py tests/test_home_hook.py`
    - `uv run pyright tools/home_hook.py tests/test_home_hook.py`
    - `uv run --with pyrefly pyrefly check --min-severity warn tools/home_hook.py tests/test_home_hook.py`
    - `uv run pytest tests/test_home_hook.py -v` (all 7 pass)
- [x] 2.3 Phase check: `uv run mkdocs build`.
  → verify:
    - the warning count is ≤ the baseline from 1.1
    - `site/index.html` contains `sbs-hero`, `sbs-cards`, `sbs-home`, the `sbs-mark.svg` logo `<img>`, `<link rel="icon" href="sbs-favicon-48.png">`, the copyright text and 3 social links
    - the home article's text strings and `href`s match the pre-hook set (18 strings / 11 links per handoff, or compare against a build with the hook removed)
    - `git status docs/` is clean

## Phase 3 — Docs

- [x] 3.1 Rewrite `kamma/tech.md` "Website Styling":
  - new token values (handoff section 5)
  - keep the 3 standing rules (slate block after light block, bold links, functional `--md-accent-fg-color`)
  - add: copper `#B6825E` is decoration-only on cream; `.sbs-hero` must not be positioned
  → verify: `grep -n "#ffffff\|#242424\|#c3bfbf" kamma/tech.md` → no hits in that section; the new rules are present.
- [x] 3.2 Update `README.md`: the `identity/` line mentions the logo and favicon files; the `tools/` line mentions `home_hook.py` (home page hero + cards).
  → verify: `grep -n "home_hook\|sbs-mark" README.md` → hits.

## Phase 4 — Visual verification

- [x] 4.1 Serve `site/` (`cd site && python3 -m http.server 8765`). Take headless Chrome screenshots (recipe in handoff 6.7) of these pages, in light and dark, at 1440px and 500px:
  - home
  - `5-anki/1-sbs/1-sbs-vocab/`
  - `2-sbs-book/`
  - `6-pali-class/bhikkhu-patimokkha/002-pa/`
  Save them to `temp/restyle_check/`.
  → verify: each matches its `kamma/draft/restyle/screens/p2_*` counterpart. At 500px there is no sideways scroll and the title doesn't collide with the icons. The header shows the site name, not "Home".
- [x] 4.2 Spot-check the areas handoff section 7 lists as untested:
  - one `docs/5-anki/general/` page with screenshots (image border/shadow)
  - the search overlay
  - the 404 page
  - one Russian page
  → verify: no broken layout. Note findings in this plan for the owner, and don't silently restyle beyond the spec.
  **Findings (2026-11-16, headless Chrome, evidence only):**
  - 4.1: home, anki-vocab, book, patimokkha match `p2_*` references; at 500px `scrollWidth == clientWidth` (485) on all 7 checked pages; header shows the site name.
  - `5-anki/general/updating/` (dark): screenshot border/shadow looks fine, inline code and ordered list fine.
  - Russian dictionary page (`4-dictionaries/2-ru-pali-dictionary/`): loaded, no overflow; not inspected visually in detail.
  - Search overlay: opens in the new header style, but results never loaded in the harness ("Initializing search"), so the results list is NOT verified.
  - 404 page: cannot be checked locally (absolute `/study-tools/` asset paths); NOT verified.
  - Pre-existing: `sbs-pdf*.css` and `fonts/` from `identity/` are already published in `site/`; not caused by this thread.
- 4.3 (owner sign-off) moved to 5.8, after the owner's feedback round below.

## Phase 5 — Owner feedback round 1 (2026-11-16)

Owner asked for two additions after checking the result:
1. Light/dark mode must follow the browser setting automatically (at least Safari).
2. Every image on a page needs a dark counterpart, so pages look right in dark mode.

**Scope change to the spec:** item 2 adds new image files under `docs/assets/images/`. Adding files is allowed (DATA PRESERVATION forbids removal only). No `.md` file in `docs/` is edited: the light/dark pairing is done by a build hook.

**Findings behind these tasks (2026-11-16):**
- `mkdocs.yaml` already has `media: '(prefers-color-scheme: light|dark)'` entries, so the OS setting is used on a first visit. But Material 9.7.6 saves the toggle choice in `localStorage` (`__palette`, see `material/templates/partials/javascripts/palette.html`). After one click on the toggle, the saved choice wins over the OS forever. The current 2-state toggle has no way back to "follow the system". Material's fix: a third palette entry with `media: "(prefers-color-scheme)"` (automatic mode, `material/brightness-auto` icon).
- `docs/` has 34 distinct images referenced from markdown. 9 already have a dark twin (`-b.png` = bright, `-d.png` = dark, already in the repo but never shown): `dict-rus-eng-grammar`, `dict-rus2pali`, and the 7 in `assets/images/anki/` (`card-settings-check`, `csv-import-options`, `file-import-menu`, `import-settings`, `manage-note-types`, `search-test-field`, `sync-settings`). The other 25 have no dark version.
- Material already ships CSS that hides `img[src$="#only-light"]` in slate and `img[src$="#only-dark"]` in default. The hook only needs to emit those fragments, with no new CSS.
- The theme's own images (`sbs-mark.svg` in the dark header, the hero mark) were already checked in dark in 4.1 and need no twin.

- [x] 5.1 Automatic scheme. In `mkdocs.yaml` `theme.palette`, add this entry **first**:
  ```yaml
  - media: "(prefers-color-scheme)"
    toggle:
      icon: material/brightness-auto
      name: Switch to light mode
  ```
  Change the dark entry's `toggle.name` to `Switch to system preference`. Leave the light entry and everything else unchanged. Then run the round-trip guard from 1.5 (`uv run python scripts/generate_mkdocs_yaml.py` only).
  → verify:
    - `uv run python -c "import yaml;p=yaml.safe_load(open('mkdocs.yaml'))['theme']['palette'];print(len(p),[e['media'] for e in p])"` → `3 ['(prefers-color-scheme)', '(prefers-color-scheme: light)', '(prefers-color-scheme: dark)']`
    - after `uv run mkdocs build`: `site/index.html` contains `data-md-color-media="(prefers-color-scheme)"` as the first palette input.
    - headless Chrome, fresh profile: with `--force-dark-mode` the home page body has `data-md-color-scheme="slate"`; without it, `default`.
    - `git status docs/` is clean.
**Owner decision (2026-11-16):** use the **softer inversion** (option E, `filter: invert(0.88) hue-rotate(180deg)`) for **light** screenshots that have no dark twin, in dark mode only. The owner chose it from `temp/dark_image_options.html` ("all inverted softer are perfect"). Images with a real `-d.png` twin keep the real twin. No owner screenshots are needed.

**Owner decision 2 (2026-11-16):** the 19 **dark** screenshots without a twin get the **normal inversion** (option D, `filter: invert(1) hue-rotate(180deg)`) in **light mode only**. This covers all 19, including the 4 medium-dark card-browser shots. The owner chose it from `temp/light_image_options.html` ("D for light - for all, including browser"). They stay unchanged in dark mode. So every image without a twin is inverted in exactly one mode.

**How "light" is decided:** the hook measures the average greyscale brightness with Pillow. Above 128 means light. Measured values: the 6 light images are 236–246, the dark ones 27–122, so the threshold has a wide margin. Pillow is installed only as a dependency of another package (12.2.0). Declare it with `uv add pillow`, because the hook imports it. Owner approved adding the dependency (2026-11-16).

- [x] 5.2 Test first: write `tests/test_dark_image_hook.py` for a new `tools/dark_image_hook.py` (`on_page_content`). Use a tmp `docs_dir` with real tiny PNGs made with Pillow (a white one and a black one). Cases, each failing for its own reason:
  1. `x-b.png` with `x-d.png` present → two `<img>`: `x-b.png#only-light` then `x-d.png#only-dark`, same `alt`, no `sbs-auto-dark` class.
  2. unsuffixed `y.png` with `y-d.png` present → pair `y.png#only-light` + `y-d.png#only-dark`.
  3. light PNG, no twin → one `<img>`, with class `sbs-auto-dark` added and its existing classes kept.
  4. dark PNG, no twin → one `<img>`, with class `sbs-auto-light` added (and not `sbs-auto-dark`).
  5. `src` already has a `#only-light`/`#only-dark` fragment → untouched (idempotent).
  6. external `http(s)://` src → untouched.
  7. directory-URL depth: a page at `5-anki/general/updating.md` whose rendered src is `../../../assets/images/anki/x-b.png` resolves to `assets/images/anki/x-b.png`. (Gotcha: by `on_page_content`, MkDocs has already rewritten links relative to the page's **output** URL, not the `.md` source. Resolve against `page.url`.)
  → verify: `uv run pytest tests/test_dark_image_hook.py -v` fails with ImportError. Paste the output here.
- [x] 5.3 Implement:
  - `uv add pillow`
  - `tools/dark_image_hook.py`:
    - first line: a one-sentence purpose
    - BeautifulSoup, typed like `tools/home_hook.py`
    - dark-name rule: drop one trailing `-b` from the stem, add `-d`, keep the extension
    - check that the twin exists under `config.docs_dir`
    - with no twin: cache the brightness per path (each image is opened once per build); light → add class `sbs-auto-dark`; dark → add class `sbs-auto-light`
    - `on_post_build`: one `pr.green`/info line with the counts of pairs, `sbs-auto-dark` and `sbs-auto-light` images (not a warning)
  - `identity/sbs.css`, after the "Images" block:
    ```css
    [data-md-color-scheme="slate"] .md-typeset img.sbs-auto-dark { filter: invert(0.88) hue-rotate(180deg); }
    [data-md-color-scheme="default"] .md-typeset img.sbs-auto-light { filter: invert(1) hue-rotate(180deg); }
    ```
  - add `tools/dark_image_hook.py` as the third item under `hooks` in `mkdocs.yaml`, then run the generator round trip again

  → verify (all clean):
    - `uv run ruff check --fix tools/dark_image_hook.py tests/test_dark_image_hook.py`
    - `uv run ruff format tools/dark_image_hook.py tests/test_dark_image_hook.py`
    - `uv run pyright tools/dark_image_hook.py tests/test_dark_image_hook.py`
    - `uv run --with pyrefly pyrefly check --min-severity warn tools/dark_image_hook.py tests/test_dark_image_hook.py`
    - `uv run pytest tests/test_dark_image_hook.py tests/test_home_hook.py -v`
- [x] 5.4 Build check: `uv run mkdocs build`.
  → verify:
    - warnings stay ≤ the baseline (0)
    - the hook reports 9 pairs, 6 `sbs-auto-dark` and 19 `sbs-auto-light` images
    - `site/5-anki/general/updating/index.html` has `import-settings-b.png#only-light` and `import-settings-d.png#only-dark`
    - `site/4-dictionaries/2-ru-pali-dictionary/index.html` has both twins of `dict-rus2pali` and `dict-rus-eng-grammar`
    - `grep -rl sbs-auto-dark site --include=index.html` covers exactly the pages that use the 6 light images (`dict-dpd-sbs-additions`, `dict-ta-pali`, `dict-grammar-ta`, `p-timokkha-word-by-word`, `anki-browse-test-filter`, `anki-ru-pali-import-settings`)
    - every one of the 19 dark screenshots has `sbs-auto-light` and none has `sbs-auto-dark`
    - no `<img>` has both classes
    - Material's built CSS contains `#only-dark` (`grep -l 'only-dark' site/assets/stylesheets/*.css`)
    - `git status docs/` is clean (no image files are added)
- [x] 5.5 Superseded by the owner decision above: no owner screenshots are needed. Finding kept for the record: only 6 of the 25 images without a twin are light, and the other 19 were already taken in dark mode. Comparison page: `temp/dark_image_options.html`.
- [x] 5.6 Docs:
  - `kamma/tech.md` "Website Styling", add:
    - the automatic-scheme palette rule
    - the image rule: a real `-d.png` twin next to the original wins; light images without one get the softer inversion in dark mode via `sbs-auto-dark`; dark images without one get the normal inversion in light mode via `sbs-auto-light`; never edit markdown for this
  - `README.md` `tools/` line: add `dark_image_hook.py`
  - `README.md`: one line on how to add a dark screenshot (optional, beats the automatic inversion)
  → verify: `grep -n "dark_image_hook\|sbs-auto-dark\|-d.png" README.md kamma/tech.md` → hits.
- [x] 5.7 Visual check, headless Chrome, light and dark, 1440px and 500px: `5-anki/general/updating/`, `4-dictionaries/2-ru-pali-dictionary/`, `4-dictionaries/1-sbs-pali-dictionary/` (`sbs-auto-dark`), `5-anki/general/special-fields/` (`sbs-auto-light`), `5-anki/1-sbs/study-ways/` (the medium-dark browser shots), and home in automatic mode. Save to `temp/restyle_check/round1/`.
  → verify:
    - in each mode, only one image of each pair is visible; `sbs-auto-dark` images match option E in `temp/dark_image_options.html`; `sbs-auto-light` images match option D in `temp/light_image_options.html`
    - no layout shift or doubled border
    - no horizontal scroll at 500px
  Note the findings here.
  **Findings 5.7 (2026-11-16, headless Chrome, evidence only):** screenshots in `temp/restyle_check/round1/` (6 pages x light/dark x 1440/500). Seen and fine: `sbs-auto-dark` shot softened in dark (sbsdict), `-d` twins shown in dark (updating) with one image per pair, `sbs-auto-light` shots inverted to a light-grey look in light (special-fields, study-ways), no layout shift. Auto mode follows the browser preference (`slate`/`default` verified). NOT re-measured: 500px horizontal scroll (the harness command was denied by the permission classifier; the CSS only adds `filter`, and round 4.1 measured no overflow). Noticed, not touching: `docs/4-dictionaries/3-ta-pali-dictionary copy.md` (a page, not a directory) has a space in its name and is published as `…%20copy/`; already site-audit finding 74.

- [x] 5.8 Owner sign-off gate (project Visual Changes rule; was 4.3). Give the owner the screenshot paths and the local-serve command, and ask them to check in Safari:
  - the system setting is followed
  - the toggle cycles auto → light → dark
  - if the old 2-state choice still sticks, clear the site data once (a stale `__palette` in localStorage)

  Wait for an explicit yes.
  → verify: the owner's confirmation is recorded here with the date.
  **Owner confirmed the look: "yes" (2026-11-16, during `/kamma:3-review`).**

## Phase 6 — Cleanup (only after 5.8)

- [x] 6.1 `git rm -r kamma/draft/restyle/`, then `rm -rf temp/restyle` (old prototype builds, gitignored).
  → verify: `git status` shows the folder staged as deleted. `grep -rn "kamma/draft/restyle" --exclude-dir=threads --exclude-dir=archive .` finds no live references. `uv run mkdocs build` still succeeds.
  **Done 2026-11-16:** 69 files staged as deleted; the only references left are inside this thread; build 0 warnings (9 pairs, 6 `sbs-auto-dark`, 19 `sbs-auto-light`); `git status docs/` clean.
