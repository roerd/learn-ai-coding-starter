# AGENTS.md

Sloperator is a Python 3.13 interpreter for SlopLang (`docs/spec.md`). There are no runtime dependencies; all dev tools run through `uv`.

## Commands

Run from the repository root:

```bash
uv run sloperator.py path/to/program.slop          # execute
uv run sloperator.py --check path/to/program.slop  # syntax check only
uv run pytest                                      # all tests
uv run pytest tests/test_parser.py -k name         # focused test
uv run ruff format --check
uv run ruff check
uv run ty check
uv run playground/server.py                        # web playground on :8080
```

The `validate` skill covers tests/format/lint; also run `ty check` as listed in the README.

## Architecture

- Pipeline: `tokenize` (`sloperator/lexer/`) -> `parse` (`sloperator/parser/`, AST nodes in `ast.py`) -> `Interpreter` (`sloperator/evaluator/`). `sloperator/runner.py` wires the stages and is the common entry point for tests.
- `sloperator.py` is the CLI: exit `0` success, `1` SlopLang error, `2` usage/file-read error.
- `playground/server.py` shells out to the CLI per request with a 5-second timeout and appends results to ignored `logs/runs.log`.
- `docs/spec.md` is the language source of truth. Behavior changes should update the spec, implementation, and tests together.

## SlopLang and Tests

- Source files use smart quotes `“ ”`, em dash `—`, and emoji `✨ ✅ ❌`; straight quotes, semicolons, `//`, and en dashes are deliberately rejected with targeted lexical errors. Tests and examples contain literal Unicode.
- Errors are `SlopError` subclasses in `sloperator/errors.py`; the interpreter must never emit Python tracebacks, and CLI tests assert exact diagnostics including line numbers.
- Tests commonly use `run_source` from `sloperator.runner` (returns `RunResult(stdout, stderr, exit_code)`) with local `run`/`fails` helpers.
- `tests/test_examples.py` runs every `examples/*.slop`: each example must terminate cleanly and print nonempty output.
- Ruff enforces line length 100 and rules `E, F, I, UP, B`.
