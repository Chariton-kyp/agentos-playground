"""Small text helpers. agent-os missions extend this module."""


def slugify(text: str) -> str:
    """Lowercase, keep letters and digits, join words with '-'."""
    words = "".join(c.lower() if c.isalnum() else " " for c in text).split()
    return "-".join(words)


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``."""
    return len(text.split())
