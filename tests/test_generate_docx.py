"""Tests for scripts/generate_docx.py: hyphens of word parts stay literal in DOCX."""

import unittest

from scripts.generate_docx import escape_part_hyphens


class TestGenerateDocx(unittest.TestCase):
    def test_escape_part_hyphens(self):
        """Hyphen runs on a table word are escaped; separator rows and prose stay."""
        text = "\n".join(
            [
                "| Pāli | POS |",
                "| --- | --- |",
                "|---|---|",
                "| brahma-- | n |",
                "| --cariyassa | n |",
                "| x--- | n |",
                "| ---y [ca] | n |",
                "| na- | n |",
                "wait -- or --- here",
            ]
        )
        want = "\n".join(
            [
                "| Pāli | POS |",
                "| --- | --- |",
                "|---|---|",
                "| brahma\\-\\- | n |",
                "| \\-\\-cariyassa | n |",
                "| x\\-\\-\\- | n |",
                "| \\-\\-\\-y [ca] | n |",
                "| na- | n |",
                "wait -- or --- here",
            ]
        )
        self.assertEqual(escape_part_hyphens(text), want)

    def test_alignment_separator_stays(self):
        """`| :--- |` is the separator row of the Pātimokkha pages; escaped, the table is lost."""
        for row in ("| :--- | ---: |", "|:---|:---:|", "| :-- | --: |"):
            self.assertEqual(escape_part_hyphens(row), row)

    def test_escaped_hyphens_survive_pandoc(self):
        """Pandoc smart would turn -- and --- into dashes; the escape keeps them literal."""
        import pypandoc

        md = escape_part_hyphens("| W |\n| --- |\n| brahma-- |\n| ---y |")
        out = pypandoc.convert_text(md, "plain", format="markdown+hard_line_breaks")
        self.assertIn("brahma--", out)
        self.assertIn("---y", out)


if __name__ == "__main__":
    unittest.main()
