from pathlib import Path

from ledger.ingestion.semantic_chunker import semantic_chunks

text = Path("data/markdown/apple_2024.md").read_text(encoding="utf-8")
chunks = semantic_chunks(text)

print("Chunks:", len(chunks))
print("Average size:", sum(len(c) for c in chunks) // len(chunks), "characters")
print("Biggest:", max(len(c) for c in chunks), "characters")

for chunk in chunks:
    if "Total net sales" in chunk:
        print("---- chunk containing 'Total net sales' ----")
        print(chunk[:800])
        break
longest = max(chunks, key=len)
print("---- longest chunk (first 600 characters) ----")
print(longest[:600])

Path("data/markdown/apple_chunks.txt").write_text("\n\n=====\n\n".join(chunks), encoding="utf-8")    