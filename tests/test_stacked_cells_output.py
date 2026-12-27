# Tests that stacked table cells become real line breaks in the DOCX and PDF pipelines.
import os
import zipfile
from pathlib import Path

import pypandoc

from scripts.generate_docx import OPENXML_BR, aggregate_markdown
from scripts.generate_pdfs import build_html_document, read_source

PAGE = """# Sample

| word | meaning |
| --- | --- |
| x / y | of/when |
"""


def _aggregate(path: str) -> str:
    return aggregate_markdown(
        title="Sample",
        files_data=[(path, PAGE)],
    )


def test_docx_stacks_in_scope_cells() -> None:
    for path in (
        "docs/6-pali-class/suttas/x.md",
        os.path.abspath("docs/6-pali-class/suttas/x.md"),
    ):
        result = _aggregate(path)
        assert result.count(OPENXML_BR) == 1
        assert "of/when" in result


def test_docx_leaves_patimokkha_cells() -> None:
    result = _aggregate("docs/6-pali-class/bhikkhu-patimokkha/x.md")
    assert OPENXML_BR not in result
    assert "x / y" in result


def test_docx_file_has_line_break(tmp_path: Path) -> None:
    out = tmp_path / "sample.docx"
    pypandoc.convert_text(
        _aggregate("docs/6-pali-class/suttas/x.md"),
        "docx",
        format="markdown",
        outputfile=str(out),
    )
    with zipfile.ZipFile(out) as docx:
        xml = docx.read("word/document.xml").decode()
    assert "<w:br />" in xml or "<w:br/>" in xml


def test_pdf_cell_has_line_break() -> None:
    html = build_html_document(
        title="Sample",
        files_data=[("docs/6-pali-class/suttas/x.md", PAGE.replace(" / ", "<br>"))],
        title_md_content="",
        literature_md_content="",
        folder_type="suttas",
        root_index_content="",
    )
    assert "<td>x<br/>y</td>" in html


def test_pdf_source_stacks_only_in_scope() -> None:
    page = os.path.abspath("docs/6-pali-class/suttas/sn-35/35-247.md")
    assert "<br>" in read_source(page)
    assert "<br>" not in read_source("docs/6-pali-class/bhikkhu-patimokkha/index.md")


def test_pdf_source_replaces_dot_missing_from_font() -> None:
    page = "docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md"
    content = read_source(page)
    assert "\uff65" not in content
    assert "\u00b7" in content
