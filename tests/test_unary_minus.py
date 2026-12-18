import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize("literal", ["✅", "❌"])
def test_unary_minus_rejects_boolean_literal(literal: str):
    result = run_source(f"hallucinate(-{literal})✨")
    assert result.stdout == ""
    assert result.stderr == (
        "SlopLang runtime error at line 1: operand of unary '-' must be a number, got boolean\n"
    )
    assert result.exit_code == 1


def test_unary_minus_rejects_boolean_variable():
    source = """slop flag = ✅✨
hallucinate(-flag)✨"""
    result = run_source(source)
    assert result.stdout == ""
    assert result.stderr == (
        "SlopLang runtime error at line 2: operand of unary '-' must be a number, got boolean\n"
    )
    assert result.exit_code == 1
