import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("1 < 2 == ✅", "✅"),
        ("✅ == 1 < 2", "✅"),
        ("1 == 2 < 3", "❌"),
    ],
)
def test_comparison_binds_tighter_than_equality(expression: str, expected: str):
    result = run_source(f"hallucinate({expression})✨")
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == f"{expected}\n"
