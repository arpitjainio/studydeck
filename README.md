# studydeck

A command-line spaced-repetition flashcard engine.

## Usage

    uv sync
    uv run studydeck add "What is a decorator?" "A function that wraps a function"
    uv run studydeck list
    uv run studydeck stats

## Development

    uv run pytest -v
    uv run ruff check .
