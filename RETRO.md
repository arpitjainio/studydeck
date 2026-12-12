### 2026-12-10 · C1.1

- Built: Card + Deck + JSON round-trip + 3 tests passing, src/ layout, hatchling build
- Hardest drill: pytest test-writing (new territory)
- Challenge: predicted correct (field + default_factory); verified
- Stuck: writing tests → resolved with pytest intro
- Clicked: build mechanism, ModuleNotFoundError root cause

### 2026-12-12 · C1.2

- Built: studydeck CLI (add/list/stats), [project.scripts], entry point, first CI workflow
- TDD moment: wrote failing test for from_dict aliasing, then fixed it (4 tests green)
- Pushed to GitHub — CI status: ___
- Hardest: ___
- Next: C1.3 (exceptions & context managers — proper error taxonomy in Deck)

### 2026-12-12 . C1.3

Exit codes

| Code  | Meaning                                                         |
| ----- | --------------------------------------------------------------- |
| `0`   | success                                                         |
| `1`   | runtime/internal failure                                        |
| `2`   | usage or validation error                                       |
| `130` | user interrupt (Ctrl-C) — defer unless you handle it explicitly |

### 2026-12-19 · C1.3

- Built: DeckError taxonomy, DeckCorruptError, CardValidationError, with-based save, CLI catch boundary, --verbose
- Tests: 7 passed (added test_errors.py: 2 tests)
- Challenge: load_a/b/c cause/context/display — matched predictions
- Gap to re-drill: try/finally around yield in @contextmanager
- Clicked: Exception taxonomy
- Next: C1.4 (generators/iterators + typing 80/20)
