from playground.text import slugify


def test_slugify_basic() -> None:
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty() -> None:
    assert slugify("  ") == ""
