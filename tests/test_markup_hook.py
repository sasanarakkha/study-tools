# Tests that the markup hook stacks spaced cell slashes only on in-scope pali-class pages.
from types import SimpleNamespace

from tools.markup_hook import in_scope, on_page_markdown

SUTTA = "6-pali-class/suttas/sn-35/35-247.md"


def _render(markdown: str, src_path: str) -> str:
    page = SimpleNamespace(file=SimpleNamespace(src_path=src_path))
    return on_page_markdown(markdown, page, config=None, files=None)


def test_spaced_slash_in_cell_is_stacked() -> None:
    assert _render("| a / b |", SUTTA) == "| a<br>b |"


def test_tight_slash_stays_inline() -> None:
    assert _render("| of/when |", SUTTA) == "| of/when |"


def test_prose_slash_is_unchanged() -> None:
    assert _render("a / b", SUTTA) == "a / b"


def test_patimokkha_pages_are_excluded() -> None:
    path = "6-pali-class/bhikkhu-patimokkha/004-pa-2.md"
    assert _render("| a / b |", path) == "| a / b |"


def test_pages_outside_pali_class_are_unchanged() -> None:
    assert _render("| a / b |", "5-anki/5-dhp/1-dhp-vocab.md") == "| a / b |"


def test_scope_ignores_leading_docs() -> None:
    for path in (SUTTA, "5-anki/5-dhp/1-dhp-vocab.md"):
        assert in_scope(path) == in_scope(f"docs/{path}")


def test_caret_pair_is_underlined_on_every_page() -> None:
    assert _render("a ^^b^^ c", "1-intro.md") == "a <u>b</u> c"
