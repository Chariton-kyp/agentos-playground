"""Small text helpers. agent-os missions extend this module."""


def slugify(text: str) -> str:
    """Lowercase, keep letters and digits, join words with '-'."""
    words = "".join(c.lower() if c.isalnum() else " " for c in text).split()
    return "-".join(words)


def title_case(text: str) -> str:
    """Uppercase the first char of each whitespace-separated word, lowercase the rest."""
    out = []
    start = True
    for c in text:
        if c.isspace():
            out.append(c)
            start = True
        elif start:
            out.append(c.upper())
            start = False
        else:
            out.append(c.lower())
    return "".join(out)
