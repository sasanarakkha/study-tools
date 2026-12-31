"""Tests for the one-off notation converter of the pali-class pages and the Pātimokkha TSV."""

import pytest

from scripts.archive import convert_notation as cn
from scripts.archive.convert_notation import (
    Report,
    convert_page,
    convert_text,
    convert_tsv,
    page_differences,
    split_tsv,
    tsv_differences,
)

HEAD = "| Pāli | POS | Grammar | English |\n| --- | --- | --- | --- |\n"


def words(page: str) -> list[str]:
    return [line.split("|")[1].strip() for line in page.split("\n")[4:] if line]


def page(text: str, *cells: str) -> str:
    return f"{text}\n\n{HEAD}" + "".join(f"| {c} | noun | - | x |\n" for c in cells)


@pytest.mark.parametrize(
    ("old", "new"),
    [
        ("masc.ins.sg", "masc.instr.sg"),
        ("pr.3.sg", "pr.3rd.sg"),
        ("1.nom.sg", "1st.nom.sg"),
        ("2.ins.pl", "2nd.instr.pl"),
        ("aor.3.s", "aor.3rd.sg"),
        ("opt.3.spl", "opt.3rd.pl"),
        ("(lit: bright)", "(lit. bright)"),
        ("[lit.: not]", "[lit. not]"),
        ("“eko’ti” ‘x’", "\"eko'ti\" 'x'"),
        ("1.md and √tap 1 ya, insight, split: 2.5", None),
    ],
)
def test_text_changes(old: str, new: str | None) -> None:
    assert convert_text(old) == (new or old)
    assert convert_text(convert_text(old)) == convert_text(old)


def test_marks_of_two_levels() -> None:
    old = page(
        "x",
        "brahmacariyavāso",
        r"\#brahmacariyaṃ",
        r"\#\#brahma",
        r"\#\#cariyaṃ",
        r"\#vāso",
    )
    assert words(convert_page(old, "p.md", Report())) == [
        "brahmacariyavāso",
        "brahmacariyaṃ-",
        "brahma--",
        "--cariyaṃ",
        "-vāso",
    ]


def test_unmarked_last_part_is_found_in_the_text() -> None:
    old = page("araha sammā-sambuddhassa namo", "sammā-", "sambuddhassa", "namo")
    new = convert_page(old, "p.md", Report())
    assert words(new) == ["sammā-", "-sambuddhassa", "namo"]


def test_group_that_the_text_does_not_join_stays_and_is_reported() -> None:
    old = page("otiṇṇ'āmha jātiyā", "otiṇṇā-", "amha-", "jātiyā")
    report = Report()
    assert words(convert_page(old, "p.md", report)) == ["otiṇṇā-", "amha-", "jātiyā"]
    assert len(report.doubtful) == 1


def test_parts_of_an_x_part_are_one_level_deeper() -> None:
    old = page(
        "pubbabhāga-namakāraṃ",
        "pubbabhāga-",
        r"\>pubba-",
        r"\>bhāga",
        "namakāraṃ",
        r"\>nama",
        r"\>kāraṃ",
    )
    assert words(convert_page(old, "p.md", Report())) == [
        "pubbabhāga-",
        "pubba--",
        "--bhāga",
        "-namakāraṃ",
        "nama--",
        "--kāraṃ",
    ]


def test_sub_parts_marked_too_high_are_reported() -> None:
    old = page(
        "x",
        "asesavirāganirodho",
        r"\#asesa",
        r"\#virāganirodho",
        r"\#virāga (ca)",
        r"\#nirodho (ca)",
    )
    report = Report()
    assert convert_page(old, "p.md", report).count("\\#") == 4
    assert len(report.doubtful) == 1


def test_only_one_part_listed_takes_its_side_from_the_word() -> None:
    old = page("x", "mahāsobbhe", r"\#sobbhe", "musāvādā", r"\#musā", "veramaṇī")
    assert words(convert_page(old, "p.md", Report())) == [
        "mahāsobbhe",
        "-sobbhe",
        "musāvādā",
        "musā-",
        "veramaṇī",
    ]


def test_id_column_bold_and_notes() -> None:
    old = (
        "| ID | Pāli | POS |\n| --- | --- | --- |\n| 1 | devamanussā | noun |\n"
        "| 2 | **\\#deva** (ca) | noun |\n| | \\#manussā / (ca) | noun\\>adj |\n"
    )
    assert convert_page(old, "p.md", Report()) == (
        "| ID | Pāḷi | POS |\n| --- | --- | --- |\n| 1 | devamanussā | noun |\n"
        "| 2 | **deva-** (ca) | noun |\n| | -manussā / (ca) | noun\\>adj |\n"
    )


def test_rows_of_empty_cells_are_no_header() -> None:
    row = "| {} | | | |\n"
    old = page("x") + "".join(
        row.format(c) for c in ("sabbatthikaṃ", r"\#sabba", r"\#atthikaṃ", "")
    )
    new = convert_page(old, "p.md", Report())
    assert words(new) == ["sabbatthikaṃ", "sabba-", "-atthikaṃ", ""]


def test_row_without_table_borders_continues_the_table() -> None:
    old = f"x\n\n{HEAD}| tavāhaṃ | | | |\n\n\\#tava pron 2.gen.sg your\n\n\\#ahaṃ pron 1.nom.sg I\n"
    new = convert_page(old, "p.md", Report())
    assert "\ntava- pron 2nd.gen.sg your\n\n-ahaṃ pron 1st.nom.sg I\n" in new


def test_word_with_an_inner_hyphen_and_number_sign_in_text_stay() -> None:
    old = page("[\\#] uposathā", "yam-(p)-icchaṃ", "na")
    assert convert_page(old, "p.md", Report()) == old.replace("| Pāli |", "| Pāḷi |")


TSV_OLD = (
    "x\tpali\tmeaning\n1\tkallaṃmano\tone’s own\n1\t- kallaṃ 1\ta\n1\t- mano\tb\n"
    '\t“Say ‘no’!”\t\n1\tpattaṃ\t"a\n(or) b"\n'
)


def test_tsv_parts_and_quotes(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cn, "SETTLED", {})
    assert convert_tsv(TSV_OLD, "t.tsv", Report()) == (
        "x\tpali\tmeaning\n1\tkallaṃmano\tone's own\n1\tkallaṃ- 1\ta\n1\t-mano\tb\n"
        '\t"""Say \'no\'!"""\t\n1\tpattaṃ\t"a\n(or) b"\n'
    )


def test_split_tsv_keeps_every_character() -> None:
    assert "\n".join("\t".join(r) for r in split_tsv(TSV_OLD)) == TSV_OLD


def test_check_finds_a_changed_word() -> None:
    old = page("sammā-sambuddhassa", "sammā-", "sambuddhassa")
    new = convert_page(old, "p.md", Report())
    assert page_differences(old, new) == []
    assert page_differences(old, new.replace("-sambuddhassa |", "-sambudhassa |"))
    assert page_differences(old, new.replace("| x |", "| y |", 1))
    good = convert_tsv(TSV_OLD, "t.tsv", Report())
    assert tsv_differences(TSV_OLD, good) == []
    assert tsv_differences(TSV_OLD, good.replace("-mano", "-manu"))
    assert tsv_differences(TSV_OLD, good.replace("\tb\n", "\tc\n"))
