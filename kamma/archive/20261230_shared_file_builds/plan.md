# Plan: shared scripts work in each repo alone

**Thread:** `20261230_shared_file_builds` · **GitHub issue:** none · **Spec:** `spec.md` in this folder

`ST` = `~/Documents/sasanarakkha/study-tools`, `C` = `~/Documents/dpd-pali-courses` ("courses").

## Architecture Decisions

- **Real files in both repos.** study-tools can be pushed first only if its commit holds the code it was tested with. A download, a clone on GitHub, a submodule or a package all need a commit number or a push order.
- **One home, courses.** The direction of a copy is then always known. This keeps the present rule in `AGENTS.md`.
- **Git history decides, not dates.** A copy is old if its text is a former committed version of the home. This also handles a home version that was taken back.
- **The hook stops the commit instead of adding the file silently,** because the owner checks the staged files before approving a commit.
- **The hook is only in study-tools.** Courses is the home, so it has nothing to compare.
- **Rejected:** a `cmp` hook in both repos (does not say which copy is newer); a hook that always copies (can overwrite an edit or bring unfinished work).

## Model Strategy

| Phase | Tier | Suggested model | Reason |
|---|---|---|---|
| 1. Real files in both repos | Fast | Sonnet | exact steps, tried in scratch clones |
| 2. Sync check and workflows | Fast | Sonnet | code is given and tested |
| 3. Docs and final check | Fast | Sonnet | small known edits, commands |
| Review (`/kamma:3-review`) | Pro | Opus | two repos, other users affected |

## Phase 1 — Real files in both repos — *Fast*

- [x] **1.1 Failing test first.** Create `ST/tests/test_sync_shared_files.py` with only `test_real_file` from the code in 2.1. The script does not exist yet, so give the six paths as a literal list and the root as `Path(__file__).resolve().parent.parent`.
  → verify: `uv run pytest tests/test_sync_shared_files.py -v` gives 2 failures, `tools/clean_markup.py` and `scripts/verify_pdf_content.py`, because they are links. Paste the output here.
- [x] **1.2 Prepare the files in the repo where each is real now** (`grammar_check.py` and `rewrite_english.py` in ST, the other four in C).
  - Below the docstring of all six: `# Shared with study-tools. Edit it in dpd-pali-courses; study-tools gets the new version at its next commit.`
  - `rewrite_english.py`: `import requests  # pyrefly: ignore [untyped-import]`, and `payload = {` → `payload: dict[str, object] = {`.
  → verify: `git -C C diff --stat` and `git -C ST diff --stat` list these files; ruff, pyright and pyrefly pass on them.
- [x] **1.3 Replace links and old copies.** Always `rm` first, then `cp`.
  - C → ST: `tools/clean_markup.py`, `tools/printer.py`, `scripts/fix_heading_hierarchy.py`, `scripts/verify_pdf_content.py`
  - ST → C: `scripts/grammar_check.py`, `scripts/rewrite_english.py`
  → verify: `cmp` finds no difference for the six files, `ls -l` shows no link, and the test from 1.1 passes.
- [x] **1.4 Move `tests/test_grammar_check.py` from ST to C** (copy, then `git rm` in ST).
  → verify: `uv run pytest tests/test_grammar_check.py -v` in C: 4 passed.
- [x] **1.5 Phase check, the two repos in parallel.**
  → verify: ruff check, ruff format, pyright and pyrefly pass on the six files in each repo. These tests pass by name:
  - ST: `test_sync_shared_files`, `test_markup_hook`, `test_generate_pdfs`, `test_generate_docx`, `test_stacked_cells_output`
  - C: `test_clean_markup`, `test_markup_hook`, `test_verify_pdf_content`, `test_fix_heading_hierarchy`, `test_grammar_check`

## Phase 2 — Sync check and workflows — *Fast*

- [x] **2.1 Add `ST/scripts/sync_shared_files.py` and complete its test file** with this tested code.

  `scripts/sync_shared_files.py`:

  ```python
  """Keep this repo's copies of the shared scripts equal to their home, dpd-pali-courses (run by the pre-commit hook)."""

  import subprocess
  import sys
  from pathlib import Path

  from tools.printer import printer as pr

  ROOT = Path(__file__).resolve().parent.parent
  HOME = ROOT.parent.parent / "dpd-pali-courses"
  SHARED = [
      "tools/clean_markup.py",
      "tools/printer.py",
      "scripts/fix_heading_hierarchy.py",
      "scripts/verify_pdf_content.py",
      "scripts/grammar_check.py",
      "scripts/rewrite_english.py",
  ]

  ADVICE = {
      "behind": "updated from dpd-pali-courses; add it and commit again",
      "edited": "edited only here; copy it to dpd-pali-courses, its home",
      "both": "edited here and in dpd-pali-courses; merge by hand",
  }


  def git(repo: Path, *args: str) -> str:
      """Output of a git command in a repo."""
      cmd = ["git", "-C", str(repo), *args]
      return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


  def versions(repo: Path, name: str) -> set[str]:
      """Hashes of every committed version of a file."""
      return {
          line.split()[0]
          for line in git(repo, "rev-list", "--objects", "HEAD", "--", name).splitlines()
          if line.endswith(f" {name}")
      }


  def state(
      mine: str, home: str, home_disk: str, my_past: set[str], home_past: set[str]
  ) -> str:
      """Compare version hashes: same, behind (older home version), edited (only here) or both."""
      if mine in (home, home_disk):
          return "same"
      if mine in home_past:
          return "behind"
      return "edited" if home in my_past else "both"


  def main() -> int:
      if not HOME.is_dir():
          return 0
      pr.green_tmr("shared scripts")
      messages: list[str] = []
      for name in SHARED:
          here, there = ROOT / name, HOME / name
          home = git(HOME, "rev-parse", f"HEAD:{name}").strip()
          result = state(
              git(ROOT, "hash-object", str(here)).strip(),
              home,
              git(HOME, "hash-object", str(there)).strip(),
              versions(ROOT, name),
              versions(HOME, name),
          )
          if result == "behind":
              here.write_text(git(HOME, "cat-file", "blob", home), encoding="utf-8")
          if result != "same":
              messages.append(f"{name}: {ADVICE[result]}")
      if not messages:
          pr.yes("ok")
          return 0
      pr.no(f"{len(messages)} files")
      for message in messages:
          pr.amber(message)
      return 1


  if __name__ == "__main__":
      sys.exit(main())
  ```

  `tests/test_sync_shared_files.py`:

  ```python
  """The shared scripts are real files, and the sync check decides correctly which copy is newer."""

  import pytest

  from scripts import sync_shared_files as sync


  @pytest.mark.parametrize("name", sync.SHARED)
  def test_real_file(name: str) -> None:
      """A link into dpd-pali-courses is broken on GitHub and for anyone who has only this repo."""
      assert not (sync.ROOT / name).is_symlink()


  @pytest.mark.parametrize(
      ("mine", "home", "home_disk", "my_past", "home_past", "expected"),
      [
          ("v2", "v2", "v3", {"v1"}, {"v1", "v2"}, "same"),  # home has unfinished work
          ("v3", "v2", "v3", {"v2"}, {"v1", "v2"}, "same"),  # copied, not committed there
          ("v1", "v2", "v2", {"v1"}, {"v1", "v2"}, "behind"),
          ("v2", "v1", "v1", {"v1", "v2"}, {"v1", "v2"}, "behind"),  # home went back
          ("x", "v2", "v2", {"v1", "v2"}, {"v1", "v2"}, "edited"),
          ("x", "v2", "v2", {"v1"}, {"v1", "v2"}, "both"),
      ],
  )
  def test_state(
      mine: str,
      home: str,
      home_disk: str,
      my_past: set[str],
      home_past: set[str],
      expected: str,
  ) -> None:
      assert sync.state(mine, home, home_disk, my_past, home_past) == expected


  def test_silent_without_the_other_repo(
      monkeypatch: pytest.MonkeyPatch, tmp_path, capsys: pytest.CaptureFixture[str]
  ) -> None:
      """Other users have only this repo: the check must not stop their commits."""
      monkeypatch.setattr(sync, "HOME", tmp_path / "missing")
      assert sync.main() == 0
      assert capsys.readouterr().out == ""
  ```

  → verify: `uv run pytest tests/test_sync_shared_files.py -v`: 13 passed; `uv run python scripts/sync_shared_files.py` prints ok and exits 0; ruff, pyright and pyrefly pass on both files.
- [x] **2.2 Two hooks in `ST/.pre-commit-config.yaml`,** the first one before `ruff`, the second one last:

  ```yaml
      - id: shared-scripts
        name: shared scripts are up to date
        entry: uv run python scripts/sync_shared_files.py
        language: system
        always_run: true
        pass_filenames: false

      - id: clean-markup-tests
        name: tests that use clean_markup.py
        entry: uv run pytest tests/test_markup_hook.py tests/test_generate_pdfs.py tests/test_generate_docx.py tests/test_stacked_cells_output.py -q
        language: system
        files: ^tools/clean_markup\.py$
        pass_filenames: false
  ```

  → verify in scratch clones of both repos, laid out as on disk, never in the real repos, with `pre-commit run` on staged files:
  1. Copy set to an older home version, unrelated file staged: the commit stops, the copy is updated. After `git add` it passes.
  2. Copy edited: the commit stops, the edit is still there.
  3. Courses folder renamed: passes.
  4. Home version without `mark_underlines`: the tests stop the commit.
- [x] **2.3 Workflows.** Delete the step `Fetch clean_markup.py from dpd-pali-courses` from `deploy_site.yaml` and `generate_documents.yaml`.
  → verify: `grep -rn "raw.githubusercontent\|clean_markup" .github` finds nothing; both files load with `yaml.safe_load`, and their other steps are unchanged.

## Phase 3 — Docs and final check — *Fast*

- [x] **3.1 Docs in study-tools.**
  - `README.md`: remove the paragraph about the `clean_markup.py` link under Installation. Script Registry: add `sync_shared_files.py`; mark the shared scripts "edit it in dpd-pali-courses"; say that `verify_key.py`, `sbs_check.py` and `epub_check.py` need dpd-pali-courses at `../../dpd-pali-courses`.
  - `kamma/tech.md`: replace the line about the download at a fixed commit with the sync check.
  - `AGENTS.md` → "Shared tools and rules live in dpd-pali-courses": keep the rule name, because guides link to it. Replace the Exceptions sentence: the six files are real copies here, because GitHub and people with one repo need them; edit them in courses; the pre-commit hook updates the copies.
  - `kamma/drafts/automatic-checks.md`: remove the paragraph that uses the clone in the deploy and PDF workflows; "All 8 symlinks" → "The symlinks".
  → verify: `grep -n "fixed courses commit\|Fetch clean_markup\|dpd-pali-courses links to them" README.md AGENTS.md kamma/tech.md` finds nothing.
- [x] **3.2 Docs in courses.**
  - `AGENTS.md` → Sibling scripts: add a line for the six files (real in both, home here, study-tools takes the committed version at its next commit). Remove them from the "Same name" and both "Shared by symlink" lines; keep `kamma/edits/scripts/` and `kamma/audit/scripts/` as links.
  - `README.md`: remove "symlinked from study-tools; needs that repo at …" from the entries of `rewrite_english.py` and `grammar_check.py`.
  → verify: `grep -n "symlinked from study-tools" README.md` finds nothing; each of the six files is named once in the section.
- [x] **3.3 Final check: each repo alone.** Copy the tracked and new files of each working tree to its own new folder outside both repos, with no other repo beside it. Run the builds in parallel (the PDFs take about 2 minutes).
  → verify, ST: `web_preprocessing.sh`, `mkdocs build --strict`, `generate_pdfs.py` and `generate_docx.py` exit 0, and `sync_shared_files.py` exits 0 with no output.
  → verify, C: `web_preprocessing.sh`, `mkdocs build --strict` and `kamma/edits/scripts/verify_key.py` exit 0; `grammar_check.py --help` and `rewrite_english.py --help` start.

## Changes made in the review (2026-12-30)

- `scripts/sync_shared_files.py` differs from the code in 2.1: `state` answers "edited" only when courses has no uncommitted change in that file, otherwise "both". The test file has two more cases, so 15 tests pass, not 13.

## Phase 4 — Fix the leftovers (R8) — *Fast*

Shared files are edited in courses and copied to ST. Each behaviour fix gets a test that fails first.

- [x] **4.1 `grammar_check.py`, `rewrite_english.py`:** `q` ends a folder run; `~~~` fences; report path that is a checked file is refused; `—` does not join words.
- [x] **4.2 `verify_pdf_content.py`:** `--pdf` without `--md` is an error; batch mode honours `--docs_dir`.
- [x] **4.3 `sync_shared_files.py`:** ignore the `GIT_*` variables of a worktree commit; the "edited" advice also says to pull courses.
- [x] **4.4 courses `npc3_check.py`:** default database path works for other people.
- [x] **4.5 Scripts that need dpd-db:** run them with no database and fix what fails badly.
- [x] **4.6 README note** for a hand-replaced `clean_markup.py` link; final checks; copies identical.

## After the review

- One draft commit message per repo. The owner commits and pushes in any order.
- After the push: `gh run list --repo sasanarakkha/study-tools --limit 4`; Deploy Site and Generate and Release Documents must pass. The push also replaces the PDFs in the latest release.
- At finalize, move the draft to `kamma/archive/draft/`.

## Leftovers

Closed at finalize (2026-12-30). No leftovers thread.

- Earlier leftovers: done in Phase 4 (R8).
- `scripts/check_frequencies.py` without the database: done in courses, it now says to set `$DPD_DB`.
- Worktree check: done, tried with a real commit in a linked worktree of a scratch clone; without the fix the hook said "Passed".
- `review.md` Not Verified, `grammar_check.py` in courses: done, a `--report` run on one page.
- Same, the new hooks together with ruff, pyright and pyrefly: done, `pre-commit run` on all changed files.
- Same, `rewrite_english.py` against OpenRouter: dropped, it needs a paid API call and its request code is unchanged apart from two type notes.
- Same, look of PDFs and DOCX: dropped, this thread changes no appearance.
- Same, the real GitHub run: dropped from the thread, the owner accepted that it is checked at the push (R2).
- CodeRabbit findings not taken: dropped, reasons in `review.md`.
- Fixes made after the review (Phase 4) were not reviewed by a second reader.
