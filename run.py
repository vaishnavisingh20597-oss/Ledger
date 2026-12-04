import logging
from functools import partial
from pathlib import Path

from ledger.api import create_app
from ledger.ingestion.semantic_chunker import semantic_chunks
from ledger.rag import answer_question
from ledger.search import cached_embedder, search

DB_PATH = "data/ledger.db"
MARKDOWN_PATH = "data/markdown/apple_2024.md"

print("Preparing the report, please wait...")
markdown = Path(MARKDOWN_PATH).read_text(encoding="utf-8")
chunks = semantic_chunks(markdown)
embed = cached_embedder(chunks)

ask = partial(answer_question, search_fn=partial(search, embed=embed))
app = create_app(DB_PATH, chunks, ask=ask)
app.logger.setLevel(logging.INFO)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)