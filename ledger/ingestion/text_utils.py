import re

_SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")


def _split_prose(lines):
    """Join wrapped lines into one paragraph, then split it into sentences."""
    paragraph = " ".join(" ".join(lines).split())
    if not paragraph:
        return []
    return [s.strip() for s in _SENTENCE_BREAK.split(paragraph)]


def split_sentences(text):
    """Split a report's text into sentences. Each table row stays as its own unit."""
    text = text.replace("Rs.", "Rs").replace("<br>", " ")
    sentences = []
    for block in re.split(r"\n\s*\n", text):
        prose = []
        for line in block.split("\n"):
            line = line.strip()
            if line.startswith("|"):
                sentences.extend(_split_prose(prose))
                prose = []
                if set(line) - set("|-: "):
                    sentences.append(" ".join(line.split()))
            else:
                prose.append(line)
        sentences.extend(_split_prose(prose))
    return sentences