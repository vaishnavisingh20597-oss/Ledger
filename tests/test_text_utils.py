from ledger.ingestion.text_utils import split_sentences


def test_splits_two_sentences():
    text = "Revenue was strong. Profit grew."
    assert split_sentences(text) == ["Revenue was strong.", "Profit grew."]


def test_decimals_are_not_split():
    text = "Growth was 11.2% this year. Margins improved."
    assert split_sentences(text) == ["Growth was 11.2% this year.", "Margins improved."]


def test_wrapped_lines_are_joined():
    assert split_sentences("Net profit rose\nto 5 crore.") == ["Net profit rose to 5 crore."]


def test_rs_abbreviation_is_not_a_break():
    text = "Revenue was Rs. 52 crore. Profit rose."
    assert split_sentences(text) == ["Revenue was Rs 52 crore.", "Profit rose."]
def test_table_rows_stay_on_their_own_line():
    text = "Sales by product.\n\n|Item|2024|2023|\n|---|---|---|\n|iPhone|$ 201,183|$ 200,583|\n|Mac|29,984|29,357|"
    assert split_sentences(text) == [
        "Sales by product.",
        "|Item|2024|2023|",
        "|iPhone|$ 201,183|$ 200,583|",
        "|Mac|29,984|29,357|",
    ]


def test_table_directly_after_a_sentence():
    text = "Net sales rose.\n|Item|2024|\n|iPhone|5|"
    assert split_sentences(text) == ["Net sales rose.", "|Item|2024|", "|iPhone|5|"]


def test_br_tags_become_spaces():
    assert split_sentences("|4.12|Officer's<br>Certificate|8-K|") == ["|4.12|Officer's Certificate|8-K|"]    