import re

NUMBER_PATTERN = re.compile(r"(\()?\s*\$?\s*(\d[\d,]*(?:\.\d+)?)")


def parse_number(text):
    """Turn a table cell like '$ 391,035' into a float, or None."""
    cleaned = text.replace("**", "")
    match = NUMBER_PATTERN.search(cleaned)
    if match is None:
        return None

    value = float(match.group(2).replace(",", ""))
    if match.group(1):
        value = -value
    return value