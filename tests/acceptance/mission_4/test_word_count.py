import pytest


def _wc():
    from playground.text import word_count
    return word_count


def test_two_words():
    assert _wc()("hello world") == 2


def test_empty_string():
    assert _wc()("") == 0


def test_whitespace_only():
    wc = _wc()
    assert wc("   \t\n  ") == 0
    assert wc(" ") == 0
    assert wc("\n\n") == 0


def test_mixed_whitespace_runs():
    wc = _wc()
    assert wc("  one   two\tthree\nfour  ") == 4
    assert wc("a\t\t\nb") == 2
    assert wc("\r\nx  y\r\n") == 2


def test_single_word():
    wc = _wc()
    assert wc("single") == 1
    assert wc("  single  ") == 1


@pytest.mark.parametrize(
    "text",
    ["", "single", "hello world", "   \t\n  ", "  one   two\tthree\nfour  "],
)
def test_returns_int(text):
    result = _wc()(text)
    assert type(result) is int
    assert result == len(text.split())
