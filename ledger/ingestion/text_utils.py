import re

_SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")


def split_sentences(text):
    """Split a report's text into a list of sentences."""
    text = text.replace("Rs.", "Rs")
    paragraphs = re.split(r"\n\s*\n", text)
    sentences = []
    for paragraph in paragraphs:
        paragraph = " ".join(paragraph.split())
        if not paragraph:
            continue
        for sentence in _SENTENCE_BREAK.split(paragraph):
            sentences.append(sentence.strip())
    return sentences