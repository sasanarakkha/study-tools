"""MkDocs hook that turns a spaced slash in a table cell into a line break on the pali-class pages."""

from typing import Any

from tools.clean_markup import mark_underlines, stack_table_cells

# Same idea as tools/markup_hook.py in dpd-pali-courses, with a different folder scope: change both.
SCOPE = "6-pali-class/"
# Generated from data/patimokkha_word_by_word.tsv, where ` / ` is plain text.
EXCLUDED = "6-pali-class/bhikkhu-patimokkha/"


def in_scope(path: str) -> bool:
    """True when ` / ` means a line break in this page (path with or without a leading docs/)."""
    rel = path.replace("\\", "/").removeprefix("docs/")
    return rel.startswith(SCOPE) and not rel.startswith(EXCLUDED)


def on_page_markdown(markdown: str, page: Any, config: Any, files: Any) -> str:
    """Underline `^^` pairs on every page and stack cell slashes on in-scope pages."""
    markdown = mark_underlines(markdown, "<u>", "</u>")
    if in_scope(page.file.src_path):
        return stack_table_cells(markdown, "<br>")
    return markdown
