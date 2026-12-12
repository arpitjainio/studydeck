Q: Why is `def f(x, items=[])` dangerous?
A: The default list is created ONCE at definition and shared across all calls; use `None` + create inside, or `field(default_factory=...)` in dataclasses.

Q: Rebinding vs mutating a list — difference?
A: Rebinding moves a name to a new object; mutating changes the existing object in place, visible through every alias.

Q: What does `default_factory` do in `dataclass.field`?
A: Calls the given callable to produce a fresh default value per instance, avoiding shared mutable defaults.

Q: `is` vs `==`?
A: `is` = same object (identity); `==` = equal value (equality).

Q: What does [project.scripts] in pyproject.toml do?
A: Declares a command-line entry point. Installer creates an executable that imports the target module and calls the function. Makes `studydeck` work like any system command.

Q: Why is `argparse add_argument(..., default=[])` safe when a function default=[] is a bug?
A: argparse builds a fresh namespace per parse_args() call; function defaults are evaluated once at definition and shared.

Q: What is the shim script in .venv/bin/<command>?
A: A tiny Python script the installer creates for each entry point — imports the target module and calls the function. It's why `uv run studydeck` works.

Q: What's the minimum CI workflow for a uv project?
A: checkout → setup-uv → uv sync → uv run ruff check . → uv run pytest -v, on ubuntu-latest, triggered by push/PR.

Q: `raise NewError(...) from e` — what does it set, and how does the traceback change?
A: Sets `__cause__ = e` (and `__context__ = e`). Traceback says "direct cause" instead of "during handling". Use when translating an exception.

Q: `raise NewError(...) from None` — what does it do?
A: Sets `__suppress_context__ = True`. Traceback shows only NewError, but the original is still in `__context__` for debugging. Use to hide implementation details from users.

Q: When do you raise inside `except` without `from`?
A: Almost never deliberately — implicit chaining ("during handling") is usually the wrong message. Prefer explicit `from e` or `from None`.

Q: What belongs in the CLI layer vs the domain layer for errors?
A: Domain raises specific exceptions; CLI catches them at the boundary, prints to stderr, returns exit codes. `sys.exit` in domain code is a design smell.

Q: `contextlib.suppress` replaces what pattern?
A: `try: ... except SpecificError: pass`. It's narrower and reads as intent ("suppress this one").

Q: `@contextmanager` — what happens if the body raises and your generator doesn't re-raise?
A: The exception is suppressed (the generator's `except` swallowed it). Usually a bug; let it propagate unless suppression is intentional.
