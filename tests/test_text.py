from playground.text import slugify, title_case


def test_slugify_basic() -> None:
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty() -> None:
    assert slugify("  ") == ""


def test_title_case_basic() -> None:
    assert title_case("hELLO wORLD") == "Hello World"
    assert title_case("") == ""


def test_title_case_whitespace_and_punctuation() -> None:
    assert title_case("  foo\tbar\n baz ") == "  Foo\tBar\n Baz "
    assert title_case("don't well-known") == "Don't Well-known"
    assert title_case("123ABC x") == "123abc X"
