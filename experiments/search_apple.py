from pathlib import Path

from ledger.ingestion.semantic_chunker import semantic_chunks
from ledger.search import search

QUESTIONS = [
    "What were total net sales in 2024?",
    "What risks does the company face from suppliers?",
    "How does the company protect user data and privacy?",
]

markdown = Path("data/markdown/apple_2024.md").read_text(encoding="utf-8")
chunks = semantic_chunks(markdown)
print("Chunks:", len(chunks))

for question in QUESTIONS:
    print("\nQUESTION:", question)
    for chunk, score in search(question, chunks, top_k=2):
        print(f"  [{score:.2f}] {chunk[:250]}")