from ledger.kpi.table_reader import read_table_rows

HEADER = "||**2024**|**Change**|**2023**|**Change**|**2022**|"
SALES = "|Total net sales|$ 391,035|2 %|$ 383,285|(3) %|$ 394,328|"


def test_values_are_matched_to_years():
    rows = read_table_rows([HEADER, SALES])
    assert rows == [
        {"label": "Total net sales", "year": 2024, "value": 391035.0},
        {"label": "Total net sales", "year": 2023, "value": 383285.0},
        {"label": "Total net sales", "year": 2022, "value": 394328.0},
    ]


def test_row_without_header_is_ignored():
    assert read_table_rows([SALES]) == []


def test_latest_header_wins():
    old_header = "||**2021**|**2020**|"
    new_header = "||**2024**|**2023**|"
    rows = read_table_rows([old_header, new_header, "|Net income|100|90|"])
    assert [row["year"] for row in rows] == [2024, 2023]


def test_prose_is_ignored():
    assert read_table_rows([HEADER, "Sales grew in 2024."]) == []

def test_full_date_headers_are_recognised():
    old_header = "|Item|Rate|Impact|**2024**|**2023**|"
    date_header = "||**September 28,** **2024**|**September 30,** **2023**|**September 24,** **2022**|"
    row = "|Net income|93,736|96,995|99,803|"

    rows = read_table_rows([old_header, date_header, row])

    assert [(r["year"], r["value"]) for r in rows] == [
        (2024, 93736.0),
        (2023, 96995.0),
        (2022, 99803.0),
    ]
