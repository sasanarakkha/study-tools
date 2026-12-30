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
        ("x", "v2", "v2", {"v1", "v2", "x"}, {"v1", "v2"}, "edited"),  # committed here
        ("x", "v2", "v2", {"v1"}, {"v1", "v2"}, "both"),
        (
            "x",
            "v2",
            "v3",
            {"v1", "v2"},
            {"v1", "v2"},
            "both",
        ),  # home has unfinished work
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


def test_git_ignores_the_hook_variables(
    monkeypatch: pytest.MonkeyPatch, tmp_path
) -> None:
    """In a linked worktree git sets GIT_DIR, which would point every call at this repo."""
    monkeypatch.setenv("GIT_DIR", str(tmp_path))
    assert sync.git(sync.ROOT, "rev-parse", "--is-inside-work-tree") == "true\n"
