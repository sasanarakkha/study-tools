"""Tests for the Pāḷi markdown table normalizer."""

from scripts.fix_pali_tables import add_missing_headers, normalize_separator_row


def test_long_dash_runs_collapse_to_three() -> None:
    line = "| :--------------------- | :-------- | --- |"
    assert normalize_separator_row(line) == "| :--- | :--- | --- |"


def test_short_dash_runs_are_left_alone() -> None:
    line = "| :--- | --- | :---: |"
    assert normalize_separator_row(line) == "| :--- | --- | :---: |"


def test_data_rows_are_not_touched() -> None:
    line = "| bhikkhu | noun | masc nom sg | | monk |"
    assert normalize_separator_row(line) == line


def test_table_with_a_header_gets_no_second_one() -> None:
    table = "| Pāḷi | noun | masc | |\n| --- | --- | --- | --- |"
    assert add_missing_headers(table) == table


def test_added_header_is_spelled_with_retroflex_l() -> None:
    row = "| bhikkhu | noun | masc.nom.sg | monk |"
    assert add_missing_headers(row).startswith("| Pāḷi | POS | Grammar | English |")


def test_word_row_with_pali_in_english_gets_a_header() -> None:
    row = "| sadda | noun | masc.nom.sg | a term in Pāḷi |"
    assert add_missing_headers(row).startswith("| Pāḷi | POS |")
