# AGENTS.md

Sloperator is a Python 3.13 tree-walking interpreter for SlopLang. Dependencies are managed with `uv`.

## Project layout

- `sloperator.py` — CLI entrypoint
- `sloperator/lexer/` — tokenizer and token definitions
- `sloperator/parser/` — parser and AST nodes (`ast.py`)
- `sloperator/evaluator/` — interpreter, values, and environments
- `sloperator/runner.py` — runs source through all stages
- `tests/` — pytest suite; `examples/` — sample `.slop` programs
- `playground/` — local web playground

For language syntax, semantics, and error behavior, see [docs/spec.md](docs/spec.md).

## Validation

Run from the repository root:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

Run the comparison tests specifically with:

```bash
uv run pytest tests/test_comparisons.py
```

## Regression tests

Add a regression test whenever fixing a bug: pin the failing behavior with a focused test so it cannot silently return.
