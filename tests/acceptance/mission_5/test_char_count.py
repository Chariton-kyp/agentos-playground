import pytest


def _fn():
    from playground.text import char_count
    return char_count


def test_hello_world():
    assert _fn()("hello world") == 10


def test_empty_string():
    assert _fn()("") == 0


def test_only_whitespace():
    assert _fn()("  \t\n ") == 0


def test_other_whitespace_only():
    assert _fn()("\r\x0b\x0c  ") == 0


def test_tabs_newlines_not_counted():
    assert _fn()(" a\tb\nc ") == 3


def test_no_whitespace():
    assert _fn()("abc") == 3


@pytest.mark.parametrize("s", ["", "abc", "hello world", "  \t\n ", " a\tb\nc ", "xé中 "])
def test_returns_int(s):
    r = _fn()(s)
    assert type(r) is int
    assert r == sum(1 for c in s if not c.isspace())
