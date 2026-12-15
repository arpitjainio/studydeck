import inspect
from pathlib import Path

from studydeck.deck import Deck
from studydeck.models import Card


def test_iter_cards_yields_all(tmp_path: Path) -> None:
    d: Deck = Deck(path=tmp_path / "x.json")
    d.add(card=Card(question="q1", answer="a1"))
    d.add(card=Card(question="q2", answer="a2"))
    assert [c.question for c in d.iter_cards()] == ["q1", "q2"]


def test_iter_cards_filter_case_insensitive(tmp_path: Path) -> None:
    d: Deck = Deck(path=tmp_path / "x.json")
    d.add(card=Card(question="q1", answer="a1", tags=["Python"]))
    d.add(card=Card(question="q2", answer="a2", tags=["SQL"]))
    assert [c.question for c in d.iter_cards(tag="py")] == ["q1"]


def test_iter_cards_is_generator_function() -> None:
    assert inspect.isgeneratorfunction(Deck.iter_cards)


def test_iter_cards_can_be_called_twice(tmp_path: Path) -> None:
    d: Deck = Deck(path=tmp_path / "x.json")
    d.add(card=Card(question="q1", answer="a1"))
    assert len(list(d.iter_cards())) == 1
    assert len(list(d.iter_cards())) == 1  # fresh generator each call
