"""Tests for scripts/check_sutta_links.py helpers (no network)."""

from pathlib import Path

from scripts.check_sutta_links import (
    DEFAULT_DIRS,
    collect_urls,
    extract_ids,
    fragment_ok,
)

HTML = (
    '<script>{"id": "an4.196", "x": 1}, {"id": "dhp334/0"}</script><div id="top"></div>'
)


def test_default_dirs_are_the_linked_folders() -> None:
    assert [p.name for p in DEFAULT_DIRS] == ["sbs-per-analysis", "suttas"]


def test_extract_ids() -> None:
    assert extract_ids(HTML) == {"an4.196", "dhp334/0", "top"}


def test_fragment_ok() -> None:
    ids = extract_ids(HTML)
    assert fragment_ok("an4.196", ids)
    assert fragment_ok("dhp334", ids)
    assert not fragment_ok("an4.99999", ids)


def test_lookalike_host_is_ignored(tmp_path: Path) -> None:
    page = tmp_path / "x.md"
    page.write_text(
        "[a](https://s.dhamma.gift.evil.com/x) [b](http://s.dhamma.gift/an/an1)",
        encoding="utf-8",
    )
    assert list(collect_urls([page])) == ["http://s.dhamma.gift/an/an1"]


def test_fragment_rejects_book_prefix() -> None:
    """The DN page ids are `16.21`, not `dn16.21`; the prefix must not pass."""
    assert not fragment_ok("dn16.21", {"16.21"})
    assert fragment_ok("16.21", {"16.21"})


def test_fragment_in_merged_range() -> None:
    ids = {"sn35.192-194", "sn35.195-197"}
    assert fragment_ok("sn35.194", ids)
    assert not fragment_ok("sn35.198", ids)
    assert not fragment_ok("sn36.194", ids)
