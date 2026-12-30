"""Tests for the checks scripts/generate_pdfs.py makes before building PDFs."""

from collections import Counter
from pathlib import Path
from types import ModuleType

import pytest

from scripts import generate_docx, generate_pdfs


def test_missing_font_file_stops_with_its_name(tmp_path: Path) -> None:
    css = tmp_path / "fonts.css"
    css.write_text('@font-face { src: url("fonts/Gone.ttf") format("truetype"); }')
    with pytest.raises(SystemExit) as stop:
        generate_pdfs.check_font_files(str(css))
    assert "Gone.ttf" in str(stop.value.code)


@pytest.mark.parametrize("generator", [generate_pdfs, generate_docx])
def test_each_page_is_used_once(generator: ModuleType) -> None:
    """A chapter linked by the page before it ("next") must not be added again."""
    for folder, files in generator.get_markdown_files().items():
        repeated = [f for f, n in Counter(files).items() if n > 1]
        assert not repeated, f"{folder}: {repeated}"


def test_website_navigation_line_is_removed_and_nothing_else() -> None:
    """Only the last line `… [index](…) | [Feedback](…) …` goes; the text above stays."""
    for files in generate_pdfs.get_markdown_files().values():
        for file_path in files:
            source = generate_pdfs.read_source(file_path)
            cleaned = generate_pdfs.clean_markdown_content(source)
            assert "[Feedback](" not in cleaned, file_path
            body = source.rstrip().split("\n")
            if "[Feedback](" in body[-1]:
                body.pop()
            assert cleaned.rstrip() == "\n".join(body).rstrip(), file_path


def test_link_to_a_page_outside_the_pdf_becomes_plain_text() -> None:
    html = (
        '<div id="two_md">x</div>'
        '<p><a href="two.md">inside</a> and <a href="gone.md">outside</a></p>'
    )
    result = generate_pdfs.post_process_html(html)
    assert '<a href="#two_md">inside</a> and outside</p>' in result


def test_pdf_source_underlines_caret_pairs(tmp_path: Path) -> None:
    page = tmp_path / "page.md"
    page.write_text("a ^^b^^ 10^12\n", encoding="utf-8")
    assert generate_pdfs.read_source(str(page)) == "a <u>b</u> 10^12\n"


def test_docx_markdown_underlines_caret_pairs() -> None:
    out = generate_docx.aggregate_markdown("T", [("page.md", "a ^^b^^ c\n")])
    assert "a [b]{.underline} c" in out
