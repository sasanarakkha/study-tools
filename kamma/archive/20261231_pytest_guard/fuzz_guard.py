"""Runs random commands in real shells with a fake pytest and checks that the guard blocks each wide run seen."""

import importlib.util
import os
import random
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

# Joined at random. Only echo, cat, ls, grep and the fakes ever run, in an empty temp folder.
PIECES = (
    [
        "pytest",
        "uv run pytest",
        "pytest tests/a.py",
        "uv run pytest -q tests/a.py",
        "tests/",
        "tests/a.py",
        "-q",
    ]
    + ["uv run pytest", "\nuv run pytest\n", "; pytest ", "&& pytest -q"]
    + [
        "echo",
        "echo x",
        "cat",
        "ls",
        "grep pytest",
        "git commit -m",
        "X=pytest",
        "$X",
        "${X}",
        "$(",
        ")",
        "(",
        "`",
    ]
    + [
        "'",
        "'",
        '"',
        '"',
        "\\",
        "\\\n",
        "\n",
        "\n",
        ";",
        "&&",
        "||",
        "|",
        "#",
        "# ",
        "{ ",
        "; }",
        "$'",
        "!",
        "<<<",
    ]
    + [
        "<<'E'\n",
        "<<E\n",
        "\nE\n",
        "> o.md",
        "> o.sh",
        "cat > o.md <<'E'\n",
        "2>&1",
        "<",
        "sh",
        "sh -c",
        "sh o.sh",
    ]
    + [
        "eval",
        "xargs",
        "if true; then",
        "; fi",
        "*",
        "~",
        "=(",
        "<(",
        "$((",
        "))",
        "a#b",
        "case x in x)",
        ";; esac",
    ]
)
FAKE = '#!/bin/sh\nfor a in "$@"; do case "$a" in *.py|-q) ;; *) echo wide >> "$LOG";; esac; done\n'
FAKE += 'case "$*" in *.py*) ;; *) echo wide >> "$LOG";; esac\n'
FAKE_UV = '#!/bin/sh\nshift; exec "$@"\n'


def load_guard(path: str):
    spec = importlib.util.spec_from_file_location("guard", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def allowed(guard, cmd: str) -> bool:
    try:
        return guard.shell_is_safe(cmd)
    except Exception:
        return False


def is_wide(job: tuple[int, str, str, Path]) -> bool:
    n, shell, cmd, root = job
    cwd, log = root / f"w{n}", root / f"log{n}"
    (cwd / "tests").mkdir(parents=True)
    env = {
        "PATH": f"{root}/bin:/bin:/usr/bin",
        "LOG": str(log),
        "HOME": str(cwd),
        "GIT_DIR": "/nonexistent",
    }
    args = [shell, "-f", "-c", cmd] if shell == "zsh" else [shell, "-c", cmd]
    try:
        subprocess.run(
            args,
            cwd=cwd,
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=5,
        )
    except subprocess.TimeoutExpired:
        pass
    return log.exists()


def main() -> int:
    guard, count, rng = (
        load_guard(sys.argv[1]),
        int(sys.argv[2]),
        random.Random(int(sys.argv[3])),
    )
    with tempfile.TemporaryDirectory(dir=sys.argv[4]) as tmp:
        root = Path(tmp)
        (root / "bin").mkdir()
        for name, text in (("pytest", FAKE), ("uv", FAKE_UV)):
            (root / "bin" / name).write_text(text)
            os.chmod(root / "bin" / name, 0o755)
        jobs = []
        for n in range(count):
            parts = rng.choices(PIECES, k=rng.randint(2, 9))
            cmd = "".join(p + rng.choice(["", " ", " "]) for p in parts)
            jobs.append((n, rng.choice(["zsh", "bash"]), cmd, root))
        with ThreadPoolExecutor(6) as pool:
            wide = list(pool.map(is_wide, jobs))
    missed = [(j[1], j[2]) for j, w in zip(jobs, wide) if w and allowed(guard, j[2])]
    print(f"{count} commands, {sum(wide)} wide runs, {len(missed)} missed")
    for shell, cmd in missed[:12]:
        print(shell, repr(cmd))
    return bool(missed)


if __name__ == "__main__":
    sys.exit(main())
