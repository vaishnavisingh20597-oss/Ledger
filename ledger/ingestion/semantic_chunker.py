import numpy as np
from sentence_transformers import SentenceTransformer

from .text_utils import split_sentences

_model = None


def _get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def semantic_chunks(text, percentile=90, max_chars=1500):
    """Split text into chunks that follow topic changes."""
    sentences = split_sentences(text)
    if len(sentences) < 2:
        return sentences

    embeddings = _get_model().encode(sentences, normalize_embeddings=True)
    similarities = np.sum(embeddings[:-1] * embeddings[1:], axis=1)
    distances = 1 - similarities
    cutoff = np.percentile(distances, percentile)

    chunks = []
    current = [sentences[0]]
    for i, distance in enumerate(distances):
        next_sentence = sentences[i + 1]
        too_long = len(" ".join(current + [next_sentence])) > max_chars
        if distance > cutoff or too_long:
            chunks.append(" ".join(current))
            current = []
        current.append(next_sentence)
    chunks.append(" ".join(current))
    return chunks