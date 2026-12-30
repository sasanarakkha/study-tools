"""Tests that scripts/upload.sh stops before or during a release when something is wrong."""

import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_upload(
    tmp_path: Path, present: list[str], fail_on: str = ""
) -> tuple[subprocess.CompletedProcess[str], list[str]]:
    """Run a copy of upload.sh with two listed assets and a fake gh that logs calls."""
    (tmp_path / "scripts").mkdir()
    shutil.copy(ROOT / "scripts" / "upload.sh", tmp_path / "scripts")
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "for_release.py").write_text('print("a.apkg b.csv")\n')
    (tmp_path / "temp-push").mkdir()
    for name in present:
        (tmp_path / "temp-push" / name).write_text("x")

    log = tmp_path / "gh.log"
    fake_gh = tmp_path / "bin" / "gh"
    fake_gh.parent.mkdir()
    fake_gh.write_text(
        f'#!/bin/bash\necho "$*" >> "{log}"\n'
        f'[ "$1 $2" = "{fail_on}" ] && exit 1\nexit 0\n'
    )
    fake_gh.chmod(0o755)

    env = {**os.environ, "PATH": f"{fake_gh.parent}{os.pathsep}{os.environ['PATH']}"}
    result = subprocess.run(
        ["bash", str(tmp_path / "scripts" / "upload.sh")],
        capture_output=True,
        text=True,
        env=env,
    )
    calls = log.read_text().splitlines() if log.exists() else []
    return result, calls


def test_missing_files_are_all_named_and_no_release_is_created(tmp_path: Path) -> None:
    result, calls = run_upload(tmp_path, present=[])

    assert result.returncode == 1
    assert "temp-push/a.apkg" in result.stdout
    assert "temp-push/b.csv" in result.stdout
    assert not [c for c in calls if c.startswith("release")]


def test_failed_upload_stops_the_script(tmp_path: Path) -> None:
    result, calls = run_upload(
        tmp_path, present=["a.apkg", "b.csv"], fail_on="release upload"
    )

    assert result.returncode != 0
    assert "Successfully" not in result.stdout
    assert "resume_upload.sh" in result.stdout
    assert len([c for c in calls if c.startswith("release upload")]) == 1


def test_complete_run_creates_the_release_and_uploads_every_file(
    tmp_path: Path,
) -> None:
    result, calls = run_upload(tmp_path, present=["a.apkg", "b.csv"])

    assert result.returncode == 0
    assert [c.split()[1] for c in calls if c.startswith("release")] == [
        "create",
        "upload",
        "upload",
    ]
    assert [c.split()[-1] for c in calls if c.startswith("release upload")] == [
        "temp-push/a.apkg",
        "temp-push/b.csv",
    ]
