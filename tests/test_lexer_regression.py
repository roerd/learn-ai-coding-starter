"""Regression tests for lexical error messages.

Each test here pins a specific bug that was fixed, so it cannot silently
return.
"""

import pytest

from sloperator.errors import LexicalError
from sloperator.lexer import tokenize


@pytest.mark.parametrize(
    ("source", "message"),
    [
        ("a # b", "unexpected character '#'"),
        ("a @ b", "unexpected character '@'"),
    ],
)
def test_unexpected_character_message_is_spelled_correctly(source: str, message: str):
    # Regression: the generic message once read "unexpected charcter".
    with pytest.raises(LexicalError) as info:
        tokenize(source)
    assert info.value.message == message
