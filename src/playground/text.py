"""Small text helpers. agent-os missions extend this module."""


def slugify(text: str) -> str:
    """Lowercase, keep letters and digits, join words with '-'."""
    words = "".join(c.lower() if c.isalnum() else " " for c in text).split()
    return "-".join(words)


def reverse_words(text: str) -> str:
    """Return the whitespace-separated words of text in reverse order."""
    return " ".join(reversed(text.split()))
