import re

from ledger.kpi.parsing import parse_number

YEAR_PATTERN = re.compile(r"20\d{2}")


def split_cells(row):
    """Split '|a|b|' into ['a', 'b'], keeping empty cells."""
    inner = row.strip().removeprefix("|").removesuffix("|")
    cells = []
    for cell in inner.split("|"):
        cells.append(cell.replace("**", "").replace("<br>", " ").strip())
    return cells


def read_table_rows(units):
    """Match each table value with its row label and column year."""
    year_columns = {}
    results = []

    for unit in units:
        if not unit.strip().startswith("|"):
            continue

        cells = split_cells(unit)
        header_years = {
            index: int(cell)
            for index, cell in enumerate(cells)
            if YEAR_PATTERN.fullmatch(cell)
        }
        if header_years:
            year_columns = header_years
            continue

        for index, year in year_columns.items():
            if index >= len(cells):
                continue
            value = parse_number(cells[index])
            if value is not None:
                results.append({"label": cells[0], "year": year, "value": value})

    return results