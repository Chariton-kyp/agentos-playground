import pytest


def _lc():
    from playground.text import line_count
    return line_count


def test_empty_string_is_zero():
    r = _lc()("")
    assert r == 0
    assert isinstance(r, int)


def test_single_line_no_break():
    assert _lc()("hello") == 1
    assert _lc()("a single line with spaces") == 1


def test_three_lines_newline():
    assert _lc()("a\nb\nc") == 3


def test_trailing_newline_no_extra_line():
    assert _lc()("a\nb\n") == 2
    assert _lc()("hello\n") == 1


def test_crlf_and_cr_breaks():
    assert _lc()("a\r\nb\rc") == 3
    assert _lc()("a\r\n") == 1


def test_blank_lines_count():
    assert _lc()("\n\n") == 2
    assert _lc()("\n") == 1


@pytest.mark.parametrize("s", ["", "x", "x\n", "\n\n", "a\r\nb\rc", "a\n\nb", "\r\n\r\n"])
def test_matches_splitlines(s):
    assert _lc()(s) == len(s.splitlines())
