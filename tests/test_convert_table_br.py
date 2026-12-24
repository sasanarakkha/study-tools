# Tests that table-row <br> tags are rewritten as spaced slashes without touching anything else.
import importlib.util
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "convert_table_br",
    Path(__file__).parent.parent / "scripts" / "archive" / "convert_table_br.py",
)
assert _spec and _spec.loader
convert_table_br = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(convert_table_br)
convert = convert_table_br.convert

CASES = {
    "middle": ("| kammadhāraya\\><br>bahubbīhi |", "| kammadhāraya\\> / bahubbīhi |"),
    "several": ("| sucira-<br>(or)<br>suciraṃ |", "| sucira- / (or) / suciraṃ |"),
    "space_before": ("| masc.nom.sg <br>(+ instr) |", "| masc.nom.sg / (+ instr) |"),
    "space_after": ("| 23741<br> 23742 |", "| 23741 / 23742 |"),
    "cell_start": ("| | <br>sg | pl |", "| | sg | pl |"),
    "cell_end": ("| the conversation<br> | vi |", "| the conversation | vi |"),
    "escaped_pipe": ("| a\\|<br>b |", "| a\\| / b |"),
    "fenced": ("```\n| a<br>b |\n```", "```\n| a<br>b |\n```"),
    "prose": ("a<br>b", "a<br>b"),
}


@pytest.mark.parametrize(("source", "expected"), CASES.values(), ids=CASES.keys())
def test_convert(source: str, expected: str) -> None:
    assert convert(source)[0] == expected


def test_convert_twice_is_stable() -> None:
    once = convert("| a<br>b | c<br> |")[0]
    assert convert(once) == (once, 0)
