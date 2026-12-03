from ledger.ingestion.semantic_chunker import semantic_chunks
from ledger.ingestion.text_utils import split_sentences

FINANCE = [
    "Net profit rose sharply this year.",
    "Earnings increased significantly in FY2024.",
    "Revenue growth was driven by strong sales.",
]
OFFICES = [
    "The company opened three new offices in Asia.",
    "New office locations include Singapore and Tokyo.",
    "Hiring for the regional teams has started.",
]
TEXT = " ".join(FINANCE + OFFICES)


def test_short_text_is_returned_as_is():
    assert semantic_chunks("Only one sentence here.") == ["Only one sentence here."]


def test_topic_change_creates_a_break():
    chunks = semantic_chunks(TEXT)
    assert len(chunks) == 2
    assert "Net profit" in chunks[0] and "Revenue growth" in chunks[0]
    assert "new offices" in chunks[1] and "Hiring" in chunks[1]


def test_no_sentence_is_lost():
    chunks = semantic_chunks(TEXT)
    assert " ".join(chunks) == " ".join(split_sentences(TEXT))


def test_max_chars_forces_smaller_chunks():
    chunks = semantic_chunks(TEXT, max_chars=80)
    assert len(chunks) > 2
    assert all(len(c) <= 80 for c in chunks)