from ledger.kpi.parsing import parse_number


def test_dollar_amount():
    assert parse_number("$ 391,035") == 391035.0


def test_plain_number():
    assert parse_number("29,984") == 29984.0


def test_decimal():
    assert parse_number("$ 6.11") == 6.11


def test_brackets_mean_negative():
    assert parse_number("(2) %") == -2.0
    assert parse_number("$ (1,234)") == -1234.0


def test_markdown_bold_is_ignored():
    assert parse_number("**391,035**") == 391035.0


def test_dash_and_empty_are_none():
    assert parse_number("—") is None
    assert parse_number("") is None
    assert parse_number("n/a") is None