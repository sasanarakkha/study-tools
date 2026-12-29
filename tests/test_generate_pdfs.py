"""Tests for the checks scripts/generate_pdfs.py makes before building PDFs."""

from pathlib import Path

import pytest

from scripts import generate_pdfs


def test_missing_font_file_stops_with_its_name(tmp_path: Path) -> None:
    css = tmp_path / "fonts.css"
    css.write_text('@font-face { src: url("fonts/Gone.ttf") format("truetype"); }')
    with pytest.raises(SystemExit) as stop:
        generate_pdfs.check_font_files(str(css))
    assert "Gone.ttf" in str(stop.value.code)
