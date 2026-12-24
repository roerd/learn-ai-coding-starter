# sloperator/parser/

- Use one method per grammar rule from `docs/spec.md`, named after the rule (e.g. `logic_or`, `function_decl`). Helpers like `match`, `check`, `expect`, and `error` are not grammar rules.
- Make syntax errors describe what was actually found: raise through `self.error(token, message)` so diagnostics end with `found '<lexeme>'` or `but reached end of file`.
