from pathlib import Path

from ledger.ingestion.text_utils import split_sentences
from ledger.kpi.table_reader import read_table_rows

WANTED = {"total net sales", "net income", "total assets"}

markdown = Path("data/markdown/apple_2024.md").read_text(encoding="utf-8")
rows = read_table_rows(split_sentences(markdown))

print("Total values found:", len(rows))
for row in rows:
    if row["label"].lower() in WANTED:
        print(row["label"], row["year"], row["value"])