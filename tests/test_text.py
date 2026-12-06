from playground.text import slugify


def test_slugify_basic() -> None:
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty() -> None:
    assert slugify("  ") == ""


def test_word_count() -> None:
    from playground.text import word_count

    assert word_count("hello world") == 2
    assert word_count("single") == 1
    assert word_count("") == 0
    assert word_count("   \t\n  ") == 0
    assert word_count("  one   two\tthree\nfour  ") == 4
    assert isinstance(word_count("a b"), int)
