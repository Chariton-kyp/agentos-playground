def _rw():
    from playground.text import reverse_words
    return reverse_words


def test_reverses_multiple_words():
    assert _rw()("hello world foo") == "foo world hello"


def test_two_words():
    assert _rw()("a b") == "b a"


def test_single_word():
    assert _rw()("single") == "single"


def test_empty_string():
    result = _rw()("")
    assert result == ""
    assert isinstance(result, str)


def test_whitespace_only():
    assert _rw()("   ") == ""


def test_mixed_whitespace_only():
    assert _rw()(" \t\n  ") == ""


def test_collapses_whitespace():
    assert _rw()("  a   b\tc\n ") == "c b a"


def test_single_word_with_padding():
    assert _rw()("\n  word\t ") == "word"


def test_punctuation_attached():
    assert _rw()("Hello, world!") == "world! Hello,"


def test_does_not_reverse_characters():
    assert _rw()("abc def") == "def abc"
