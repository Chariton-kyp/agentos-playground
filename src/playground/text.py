"""Small text helpers. agent-os missions extend this module."""


def slugify(text: str) -> str:
    """Lowercase, keep letters and digits, join words with '-'."""
    words = "".join(c.lower() if c.isalnum() else " " for c in text).split()
    return "-".join(words)


def char_count(text: str) -> int:
    """Count characters that are not whitespace."""
    return sum(1 for c in text if not c.isspace())
