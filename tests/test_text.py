from playground.text import line_count, slugify


def test_slugify_basic() -> None:
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty() -> None:
    assert slugify("  ") == ""


def test_line_count() -> None:
    assert line_count("") == 0
    assert line_count("hello") == 1
    assert line_count("a\nb\nc") == 3
    assert line_count("a\nb\n") == 2
    assert line_count("a\r\nb\rc") == 3
    assert line_count("\n\n") == 2
