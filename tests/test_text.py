from playground.text import char_count, slugify


def test_slugify_basic() -> None:
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty() -> None:
    assert slugify("  ") == ""


def test_char_count() -> None:
    assert char_count("hello world") == 10
    assert char_count("") == 0
    assert char_count("  \t\n ") == 0
    assert char_count(" a\tb\nc ") == 3
    assert char_count("abc") == 3
    assert isinstance(char_count("abc"), int)
