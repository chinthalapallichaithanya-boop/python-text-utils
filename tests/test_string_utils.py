from text_utils import is_palindrome, character_frequency


def test_palindrome_valid():
    assert is_palindrome("madam") is True


def test_palindrome_invalid():
    assert is_palindrome("abca") is False


def test_palindrome_empty():
    assert is_palindrome("") is True


def test_character_frequency():
    assert character_frequency("hello") == {
        "h": 1, "e": 1, "l": 2, "o": 1
    }


def test_character_frequency_case_and_spaces():
    assert character_frequency("Aa Bb Aa") == {
        "a": 4, "b": 2
    }