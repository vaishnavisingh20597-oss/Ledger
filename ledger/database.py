import sqlite3

from ledger.kpi.matcher import match_kpi

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS kpis (
    company TEXT NOT NULL,
    kpi TEXT NOT NULL,
    year INTEGER NOT NULL,
    value REAL NOT NULL,
    PRIMARY KEY (company, kpi, year)
)
"""


def save_kpis(db_path, company, rows):
    """Store recognised KPIs and return any conflicting values."""
    conflicts = []
    connection = sqlite3.connect(db_path)
    connection.execute(CREATE_TABLE)

    for row in rows:
        kpi = match_kpi(row["label"])
        if kpi is None:
            continue

        key = (company, kpi, row["year"])
        existing = connection.execute(
            "SELECT value FROM kpis WHERE company = ? AND kpi = ? AND year = ?",
            key,
        ).fetchone()

        if existing is None:
            connection.execute(
                "INSERT INTO kpis VALUES (?, ?, ?, ?)", key + (row["value"],)
            )
        elif existing[0] != row["value"]:
            conflicts.append((kpi, row["year"], existing[0], row["value"]))

    connection.commit()
    connection.close()
    return conflicts


def get_kpis(db_path, company):
    """Return (kpi, year, value) tuples for one company."""
    connection = sqlite3.connect(db_path)
    connection.execute(CREATE_TABLE)
    results = connection.execute(
        "SELECT kpi, year, value FROM kpis WHERE company = ? ORDER BY kpi, year",
        (company,),
    ).fetchall()
    connection.close()
    return results