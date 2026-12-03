import re

QUESTION_PATTERN = re.compile(
    r"what (?:was|were|is|are) (?:the )?(?:apple's |company's )?"
    r"(.+?) (?:in|for) (20\d{2})"
)

PHRASES = {
    "revenue": "revenue",
    "total net sales": "revenue",
    "net income": "net_income",
    "operating income": "operating_income",
    "total assets": "total_assets",
    "total liabilities": "total_liabilities",
    "operating cash flow": "operating_cash_flow",
}


def kpi_answer(question, kpis):
    """Answer a simple KPI question from stored values, or return None."""
    cleaned = question.lower().strip().rstrip("?").strip()
    match = QUESTION_PATTERN.fullmatch(cleaned)
    if match is None:
        return None

    wanted = PHRASES.get(match.group(1))
    year = int(match.group(2))

    for kpi, kpi_year, value in kpis:
        if kpi == wanted and kpi_year == year:
            return f"{kpi} in {year}: {value:,.0f} million USD"
    return None