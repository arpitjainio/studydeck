# test_load_corrupt_raises_deck_corrupt — write {broken, pytest.raises(DeckCorruptError), and (bonus) assert exc_info.value.__cause__ is a JSONDecodeError.
# test_from_dict_missing_question_raises_validation — pytest.raises(CardValidationError).
from pathlib import Path

import pytest

from studydeck.deck import Deck
from studydeck.errors import CardValidationError, DeckCorruptError
from studydeck.models import Card


def test_load_corrupt_raises_deck_corrupt(tmp_path: Path) -> None:
    bad = tmp_path / "bad.json"
    bad.write_text("{broken")
    with pytest.raises(DeckCorruptError):
        Deck(bad).load()


def test_from_dict_missing_question_raises_validation() -> None:
    with pytest.raises(CardValidationError):
        Card.from_dict(data={})
