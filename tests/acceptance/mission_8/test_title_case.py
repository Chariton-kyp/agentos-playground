import pytest


def _tc():
    from playground.text import title_case
    return title_case


def test_basic_two_words():
    assert _tc()("hello world") == "Hello World"


def test_single_word_and_returns_str():
    result = _tc()("python")
    assert isinstance(result, str)
    assert result == "Python"


def test_mixed_case_lowercases_rest():
    assert _tc()("hELLO wORLD") == "Hello World"


def test_all_upper_lowercases_rest():
    assert _tc()("THE QUICK FOX") == "The Quick Fox"


def test_empty_string():
    assert _tc()("") == ""


def test_whitespace_preserved_exactly():
    assert _tc()("  foo\tbar\n baz ") == "  Foo\tBar\n Baz "


def test_whitespace_only_unchanged():
    assert _tc()(" \t\n  ") == " \t\n  "


def test_multiple_spaces_between_words_preserved():
    assert _tc()("a   b") == "A   B"


def test_only_whitespace_separates_words():
    assert _tc()("don't well-known") == "Don't Well-known"


def test_non_letter_first_char_kept_rest_lowercased():
    assert _tc()("123ABC x") == "123abc X"


def test_punctuation_first_char():
    assert _tc()("(HELLO) world") == "(hello) World"


def test_input_not_mutated():
    s = "hELLO wORLD"
    _tc()(s)
    assert s == "hELLO wORLD"
