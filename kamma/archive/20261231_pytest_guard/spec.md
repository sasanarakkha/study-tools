# Spec: narrow the guard hook for test runs

From the draft `kamma/drafts/pytest-guard.md` (2026-12-31, the housekeeping quick task: the commit for the `dev` dependency group was blocked and had to use `git commit -F <file>`). No GitHub issue.

## Overview

`~/.claude/hooks/guard_pytest.sh` (outside this repo, used by all projects) blocks full test runs, because bare `uv run pytest` calls running in parallel once used 91 GB of memory. Protection comes first: a false block costs a rewording, a missed run can take down the machine.

Measured on the old hook (`guard_old.sh`) with `check_guard.py`:
- It blocked commands that only mention the word (`git commit`, `git add`, `grep`, `cat`).
- It let real wide runs through: `uv run pytest tests/a.py; uv run pytest`, `tests/*.py`, `tests/a.py tests/`, `py.test`.
- It covered only the Bash tool. The context-mode tools `ctx_execute` and `ctx_batch` also run shell commands and were not checked.

## Request lines

- **R1:** "any change must still block every such run, and when it is unclear whether a command runs pytest, block it."
- **R2:** "block only when pytest is actually being run without a test file (`pytest`, `uv run pytest`, `python -m pytest`, also after `;`, `&&` or `|`), and keep blocking those."
- **R3:** "If the narrowed rule can't guarantee this, leave the hook as it is."
- **R4:** "add that you suggest" (reply to the plan, which suggested covering `ctx_execute` through `~/.claude/settings.json`)
- **R5:** "we need to narrow it really in terms of right now, quite often the hook is working in the places where it shouldn't"

## What it should do

`guard_pytest.sh` passes calls without the word and asks `guard_pytest.py` (new, same folder) about the rest. The Python file splits the command into simple commands, also inside `$(...)`, backticks and brackets. Each one with the word must be one of these, otherwise the call is blocked:

1. **A run that names its files:** `pytest` with known options and at least one `.py` file, in any folder. `$name` or `{a,b}` inside a path that ends in `.py` is fine. Blocked: a bare `$T`, `$(...)`, wildcards, folders, unknown options, `xargs` or `bash -c` in front.
2. **A command that only handles text** (`grep`, `echo`, `cat`, `sed`, `git commit`, `gh issue` and others: `TEXT_COMMANDS`, `SUBCOMMANDS`), unless another part of the call could run that text. If the text goes into a pipe, a file that is no document, or `$(...)`, every other command must be on a safe list (`SAFE_PROGRAMS`); `git commit` is not, because it runs hooks.
3. **Text written to a file (here-document):** to `.md`, `.txt` and similar documents, to `git commit`, or Python code that starts no programs. Other files (`.yml`, `.json`, `Makefile`, `.py`) count as text that goes into a file, see 2.

Never counted as the program: `import pytest`, `@pytest.fixture`, `pytest.ini`, `pytest-cov`, `bare-pytest`.
Anything unclear, an error, or a missing Python file: block. The same rules cover `ctx_execute` and `ctx_batch`.

## Assumptions & uncertainties

- The hook sees only the command text, not runs started inside a script, `make`, a git hook, or a file whose content it cannot see. Same as before.
- Named files are not limited in number, and several named runs may run in parallel. Same as before.
- Still blocked although harmless: Python code that starts `pytest` with a named file through `subprocess`, and subfolders such as `tests/gui2`.

## Constraints

- Only a clear "safe" (exit 0 of the Python file) lets a call through.
- `settings.json`: only the matcher of this hook changes.
- The hook runs on `/usr/bin/python3` (3.9), standard library only.

## How we'll know it's done

- `python3 check_guard.py ~/.claude/hooks/guard_pytest.sh`: 0 wrong.
- `python3 fuzz_guard.py ~/.claude/hooks/guard_pytest.py 20000 <seed> <temp folder>`: 0 missed. It runs random commands in zsh and bash with a fake `pytest`.
- Of the 149 commands the old hook really blocked (session logs), only unclear runs and a few rare forms stay blocked.
- Real calls through Bash, `ctx_execute` and `ctx_batch` behave the same way.

## What's not included

Other hooks.
