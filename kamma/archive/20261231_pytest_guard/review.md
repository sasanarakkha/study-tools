## Thread
- **ID:** 20261231_pytest_guard
- **Objective:** block every pytest run that does not name its test files, and stop blocking commands that only mention the word.

## Files Changed
- `~/.claude/hooks/guard_pytest.sh` — passes calls without the word, blocks unless the Python file says "safe"
- `~/.claude/hooks/guard_pytest.py` — new; splits the command and judges each part
- `~/.claude/settings.json` — matcher of this hook also covers `ctx_execute` and `ctx_batch`
- `kamma/drafts/pytest-guard.md` — deleted, its content is in `spec.md` (it was never committed)
- `kamma/threads/20261231_pytest_guard/` — spec, plan, review, `check_guard.py`, `fuzz_guard.py`, `guard_old.sh`

## Findings
Two rounds by an independent subagent. All findings are in `guard_pytest.py`.

| # | Severity | What | Fix |
|---|----------|------|-----|
| 1 | blocking | Text written to a file or pipe could be run by programs not on a list (`nohup bash x`, `make`, `python3 x`) | safe list for everything beside such text |
| 2 | major | `console_main`, `pytest.__main__`, `pytest-watch`, `from runpy import` not seen | patterns extended |
| 3 | major | Text written to a git hook or pre-commit config, then `git commit` | `git commit` not safe after such a write |
| 4 | major | `noxfile.py` written, then `nox`; `from invoke import run` | written `.py` files count as such text; `run(` added |
| 5 | major | False block: `git commit -m "$(cat <<'EOF' …)"`, also with `git push` | text inside a message is no longer distrusted |
| 6 | minor | `>!` in zsh, `PYTEST_ADDOPTS`, `-o addopts`, `sed -Ei`, `env tee`, `uv run --group`, a document renamed to `Makefile` | each blocked |
| 7 | minor | Slow patterns on artificial long text (37 s) | bounded, length limit; now under 0.3 s |
| 8 | minor | Smaller false blocks (`pkill -f`, `which`, `awk`, `--version`, `-n4`, …) | allowed |

## Fixes Applied
- All of the above. Each has cases in `check_guard.py`.

## Test Evidence
- `check_guard.py` on the live hook (249 command texts) → 0 wrong; the old hook fails it, so it can fail
- `fuzz_guard.py` on the final version (seeds 22 and 23, 30,000 random commands in zsh and bash with a fake pytest, 1,896 wide runs) → 0 missed; it caught real misses in earlier versions
- Replay of the 149 commands the old hook really blocked → 68 still blocked
- Five long inputs near the length limit → under 0.3 s each
- ruff, pyright → pass on `guard_pytest.py`, `check_guard.py`, `fuzz_guard.py`; pyrefly → pass on `guard_pytest.py`
- Live calls on the final version: a wide run was blocked in Bash and `ctx_execute`, a mention passed in `ctx_batch`. The block in `ctx_batch` was seen live only on an earlier version.

## Not Verified
- The fixes of round 2 were checked by the tests above, not by a third independent round.
- The random test does not write files and then run them through `make`, `nox` or git hooks; those are covered only by the cases in `check_guard.py`.
- R1 "every such run": runs hidden in a file or script that the call does not show cannot be seen. Same as before.

| Request | Met |
|---|---|
| R1 | met for every form known to us, with the limit above |
| R2, R4, R5 | met |
| R3 | not needed: the new rule blocks more real runs than the old one |

## Verdict
PASSED
- Review date: 2026-12-31
- Reviewer: independent subagent (two rounds), fixes by kamma (inline)
