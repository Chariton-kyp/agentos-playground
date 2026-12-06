"""Small text helpers. agent-os missions extend this module."""


def slugify(text: str) -> str:
    """Lowercase, keep letters and digits, join words with '-'."""
    words = "".join(c.lower() if c.isalnum() else " " for c in text).split()
    return "-".join(words)


def line_count(text: str) -> int:
    """Return the number of lines in text, per str.splitlines semantics."""
    return len(text.splitlines())
