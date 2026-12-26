"""Tests for the pure helpers of the DPD example-rule one-off tool (scripts/archive/dpd_example_rule.py)."""

from scripts.archive.dpd_example_rule import (
    agrees,
    gloss,
    is_stub,
    pair_class,
    raw_coverage,
    row_tokens,
    snippet,
    suggestion_changes,
    word_paragraphs,
)
from kamma.edits.scripts.dpd_check import Reading
from kamma.edits.scripts.sbs_sync import example_coverage
from scripts.verify_key import Row


def sutta_row(
    word: str, pos: str, grammar: str, english: str, ident: str = "20715"
) -> Row:
    return Row(
        source="sutta",
        file="docs/x.md",
        line=1,
        cells=[ident, word, pos, grammar, english, ""],
        word=word,
        pos=pos,
        grammar=grammar,
        word_index=1,
    )


def test_is_stub_true_for_id_and_word_only() -> None:
    assert is_stub(sutta_row("kallaṃ", "", "", ""))


def test_is_stub_false_when_only_english_is_filled() -> None:
    assert not is_stub(sutta_row("kallaṃ", "", "", "fit"))


def test_gloss_page_row_reads_english_cell() -> None:
    assert gloss(sutta_row("kallaṃ", "ind", "", "fit")) == "fit"


def test_gloss_tsv_row_reads_meaning_column() -> None:
    cells = [
        "",
        "kallaṃ",
        "ind",
        "",
        "",
        "",
        "proper, fit",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "s",
    ]
    row = Row(
        source="tsv",
        file="d.tsv",
        line=2,
        cells=cells,
        word="kallaṃ",
        pos="ind",
        grammar="",
    )
    assert gloss(row) == "proper, fit"


def test_agrees_when_pos_matches_example_headword() -> None:
    row = sutta_row("kallaṃ", "ind", "", "fit")
    assert agrees(row, [Reading("kallaṃ", "ind", "")], [("kallaṃ", "ind")], "tag")


def test_agrees_false_when_pos_differs_from_example_headword() -> None:
    row = sutta_row("kallaṃ", "adj", "nt.nom.sg", "fit")
    assert not agrees(row, [Reading("kallaṃ", "ind", "")], [("kallaṃ", "ind")], "tag")


def test_raw_coverage_equals_shared_coverage_at_four_words() -> None:
    a = "evaṃ me sutaṃ ekaṃ samayaṃ bhagavā"
    b = "ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati"
    assert raw_coverage(a, b)[0] == example_coverage(a, b)


def test_raw_coverage_scores_short_side_below_minimum_words() -> None:
    cov, short_len, example_short = raw_coverage("a b c d e f", "a b c")
    assert (cov, short_len, example_short) == (1.0, 3, True)
    assert example_coverage("a b c d e f", "a b c") == 0.0


def test_word_paragraphs_finds_the_paragraph_with_the_word() -> None:
    assert word_paragraphs("evaṃ me sutaṃ\nkallaṃ nu taṃ", "kallaṃ") == [1]


def test_snippet_trims_around_the_word() -> None:
    text = "x " * 400 + "kallaṃ" + " y" * 400
    out = snippet(text, "kallaṃ", 100)
    assert "kallaṃ" in out and len(out) <= 102


def test_pair_class_agreement_notation_other() -> None:
    assert pair_class("adj → pp") == "agreement"
    assert pair_class("adj → noun/pp") == "agreement"
    assert pair_class("comp → noun") == "notation"
    assert pair_class("ind → sandhi") == "notation"
    assert pair_class("noun → ind") == "notation"
    assert pair_class("ind → pron") == "other"
    assert pair_class("prp → noun") == "other"


def test_row_tokens_keeps_empty_cells_and_drops_the_id() -> None:
    assert row_tokens("`\\| 36370 \\| nāparaṃ \\| noun \\| nt.nom.sg \\|`") == [
        "nāparaṃ",
        "noun",
        "nt.nom.sg",
    ]
    assert row_tokens("`nāparaṃ \\| sandhi \\| \\| nothing more`") == [
        "nāparaṃ",
        "sandhi",
        "",
        "nothing more",
    ]


def test_suggestion_changes_forms() -> None:
    cur = ["cattāri", "adj", "nt.acc.pl", "four"]
    assert suggestion_changes("POS `adj` → `card`", cur) == {"pos": ("adj", "card")}
    assert suggestion_changes("Grammar ∅ → `adv`", cur) == {"grammar": ("", "adv")}
    assert suggestion_changes("`\\| cattāri \\| card \\| nt.acc.pl \\|`", cur) == {
        "pos": ("adj", "card")
    }
    assert suggestion_changes("`nt.nom.pl`", cur) == {
        "grammar": ("nt.acc.pl", "nt.nom.pl")
    }
    assert suggestion_changes("`Giving up ill will and anger`", cur) == {}
