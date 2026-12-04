import time
from pathlib import Path

from ledger.database import get_kpis
from ledger.ingestion.semantic_chunker import semantic_chunks
from ledger.rag import answer_question

QUESTIONS = [
    "What was net income in 2024?",
    "What risks does the company face from suppliers?",
    "Who won the 2022 football World Cup?",
]

markdown = Path("data/markdown/apple_2024.md").read_text(encoding="utf-8")
chunks = semantic_chunks(markdown)
kpis = get_kpis("data/ledger.db", "Apple")

for question in QUESTIONS:
    start = time.time()
    result = answer_question(question, kpis, chunks)
    print("\nQUESTION:", question)
    print("SOURCE:", result["source"], f"({time.time() - start:.0f} seconds)")
    print("ANSWER:", result["answer"])
    for passage in result["passages"]:
        print("  PASSAGE:", passage[:200])