from pathlib import Path

import pytest

from studydeck.deck import Deck
from studydeck.errors import DeckCorruptError
from studydeck.models import Card


def test_roundtrip(tmp_path: Path) -> None:
    path = tmp_path / "deck.json"
    deck = Deck(path)
    deck.add(Card(question="What is mutability", answer="Ability to change in place"))
    deck.save()

    deck2 = Deck(path)
    deck2.load()

    assert len(deck2) == 1
    assert deck.cards[0] == deck2.cards[0]


def test_mutable_default_regression() -> None:
    c1 = Card(question="What is mutability", answer="Ability to chaing in place")
    c2 = Card(question="What is immutable", answer="Ability to not mutate")
    c1.tags.append("x")

    assert c2.tags == []


def test_load_missing_file(tmp_path: Path) -> None:
    path = tmp_path / "nope.json"
    deck = Deck(path)
    deck.load()

    assert len(deck) == 0


def test_load_corrupt_raises(tmp_path: Path) -> None:
    bad = tmp_path / "bad.json"
    bad.write_text("{broken")
    with pytest.raises(DeckCorruptError):
        Deck(bad).load()
