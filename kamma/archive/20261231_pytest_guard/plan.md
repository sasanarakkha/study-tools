# Plan: narrow the guard hook for test runs

## Architecture Decisions

- Safe list, not a list of dangerous forms: a forgotten entry costs a rewording, not a crash.
- Changed after R5: the first version (one bash file, short Python step) still blocked 144 of the 149 commands the old hook had really blocked. The check now splits the command into its parts, in its own file `guard_pytest.py`; the bash file blocks unless that file says "safe".
- Checked against real shells (`fuzz_guard.py`), not only against a hand-written list: this found a missed run after a comment ending in a backslash.
- The independent review found that a list of dangerous programs was still used for text that another command runs. Since then such text needs a safe list for everything beside it.
- `ctx_batch` was added during the work: it runs shell commands like `ctx_execute`, and one matcher covers both.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
|---|---|---|---|
| 1. Install and check | Fast | Sonnet | The rule was written and tested while planning |

## Phase 1: Install and check — *Fast*

- [x] Test list `check_guard.py`, random test `fuzz_guard.py` and the old hook `guard_old.sh` in this folder
  → verify: the old hook shows missed runs and false blocks; ruff, pyright and pyrefly pass on the scripts
- [x] New `~/.claude/hooks/guard_pytest.sh` and `guard_pytest.py`, reading all three tools
  → verify: 0 wrong on the live files; 0 missed runs with the Python file missing; `fuzz_guard.py` 0 missed; replay of the 149 commands
- [x] Matcher in `~/.claude/settings.json` covers `ctx_execute` and `ctx_batch`
  → verify: the JSON parses and only the matcher line differs from the backup
- [x] Real calls
  → verify: `git grep -n pytest -- pyproject.toml` runs; `false && pytest` is blocked in Bash, `ctx_execute` and `ctx_batch`
- [x] Delete `kamma/drafts/pytest-guard.md`
  → verify: the file is gone; the spec holds its reasons and origin

## Leftovers

- `~/.claude/hooks/pytest_on_edit.sh`: its test run is commented out, but the script still reads an exit code there. NOTICED — NOT TOUCHING: dead code. Dropped: "agree" (user, 2026-12-31).
- `~/.claude/settings.json`: both `kamma_gate.py` entries (spec-gate, stop-gate) disappeared during this session. Not done by this thread or its reviewer. The earlier content is in the session's temporary backup. Dropped: "this is intentional for my local kamma - we use kamma-sync which always drop the hook" (user, 2026-12-31).
