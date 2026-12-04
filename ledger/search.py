import numpy as np

MODEL_NAME = "all-MiniLM-L6-v2"
_model = None


def model_embed(texts):
    """Turn texts into vectors using the local model."""
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer

        _model = SentenceTransformer(MODEL_NAME)
    return _model.encode(texts)

def cached_embedder(chunks, embed=model_embed):
    """Embed the chunks once and reuse the vectors for later searches."""
    chunk_vectors = embed(chunks)

    def embed_with_cache(texts):
        if texts == chunks:
            return chunk_vectors
        return embed(texts)

    return embed_with_cache

def normalise(vectors):
    """Scale each vector to length 1, leaving zero vectors as zero."""
    lengths = np.linalg.norm(vectors, axis=1, keepdims=True)
    lengths[lengths == 0] = 1
    return vectors / lengths


def search(query, chunks, embed=model_embed, top_k=3):
    """Return the top_k (chunk, score) pairs most similar to the query."""
    if not query.strip() or not chunks:
        return []

    chunk_vectors = normalise(embed(chunks))
    query_vector = normalise(embed([query]))[0]
    scores = chunk_vectors @ query_vector

    best = np.argsort(scores)[::-1][:top_k]
    return [(chunks[i], float(scores[i])) for i in best]