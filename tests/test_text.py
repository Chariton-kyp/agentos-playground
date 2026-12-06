from playground.text import slugify


def test_slugify_basic() -> None:
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty() -> None:
    assert slugify("  ") == ""


def test_reverse_words() -> None:
    from playground.text import reverse_words

    assert reverse_words("hello world foo") == "foo world hello"
    assert reverse_words("single") == "single"
    assert reverse_words("") == ""
    assert reverse_words("   ") == ""
    assert reverse_words("  a   b\tc\n ") == "c b a"
    assert reverse_words("Hello, world!") == "world! Hello,"
