from ledger.answer import kpi_answer

KPIS = [("revenue", 2024, 391035.0), ("net_income", 2024, 93736.0)]


def test_kpi_question_is_answered_from_stored_values():
    answer = kpi_answer("What were total net sales in 2024?", KPIS)
    assert answer == "revenue in 2024: 391,035 million USD"


def test_other_wording_for_same_kpi():
    answer = kpi_answer("What was the revenue for 2024", KPIS)
    assert answer == "revenue in 2024: 391,035 million USD"


def test_narrower_question_is_not_answered_with_total():
    assert kpi_answer("What were iPhone net sales in 2024?", KPIS) is None


def test_missing_year_or_open_question_gives_none():
    assert kpi_answer("What was net income in 2019?", KPIS) is None
    assert kpi_answer("What risks come from suppliers?", KPIS) is None