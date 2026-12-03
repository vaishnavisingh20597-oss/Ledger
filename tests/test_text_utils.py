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