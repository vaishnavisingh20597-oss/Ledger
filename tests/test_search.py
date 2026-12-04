import numpy as np

from ledger.search import cached_embedder, search


def fake_embed(texts):
    """Tiny stand-in for the model: counts two words."""
    return np.array(
        [[t.lower().count("sales"), t.lower().count("risk")] for t in texts],
        dtype=float,
    )


CHUNKS = ["Risk factors and more risk.", "Net sales grew.", "Office locations."]


def test_most_similar_chunk_comes_first():
    results = search("sales", CHUNKS, fake_embed, top_k=2)
    assert len(results) == 2
    assert results[0][0] == "Net sales grew."


def test_scores_are_sorted():
    scores = [score for _, score in search("risk", CHUNKS, fake_embed)]
    assert scores == sorted(scores, reverse=True)


def test_empty_input_gives_no_results():
    assert search("sales", [], fake_embed) == []
    assert search("   ", CHUNKS, fake_embed) == []
def test_chunks_are_embedded_only_once():
    calls = []

    def counting_embed(texts):
        calls.append(len(texts))
        return fake_embed(texts)

    embed = cached_embedder(CHUNKS, counting_embed)
    first = search("sales", CHUNKS, embed)
    search("risk", CHUNKS, embed)

    assert first[0][0] == "Net sales grew."
    assert calls == [3, 1, 1]