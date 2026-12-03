from pathlib import Path

from ledger.database import get_kpis, save_kpis
from ledger.ingestion.text_utils import split_sentences
from ledger.kpi.table_reader import read_table_rows

DB_PATH = "data/ledger.db"

markdown = Path("data/markdown/apple_2024.md").read_text(encoding="utf-8")
rows = read_table_rows(split_sentences(markdown))
conflicts = save_kpis(DB_PATH, "Apple", rows)

print("STORED:")
for result in get_kpis(DB_PATH, "Apple"):
    print(result)

print("CONFLICTS:", len(conflicts))
for conflict in sorted(set(conflicts)):
    print(conflict)