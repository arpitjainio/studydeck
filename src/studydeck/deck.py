import json
from pathlib import Path

from studydeck.errors import DeckCorruptError
from studydeck.models import Card


class Deck:
    def __init__(self, path: Path):
        # store path, cards: list[Card] = []
        self.path = path
        self.cards: list[Card] = []

    def add(self, card: Card) -> None:  # append
        self.cards.append(card)

    def load(
        self,
    ) -> None:  # missing file → []; corrupt JSON → ValueError with a clear message
        if not self.path.exists():
            self.cards = []
            return

        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise DeckCorruptError(f"corrupt deck file: {self.path}") from e

        self.cards = [Card.from_dict(d) for d in raw]

    def save(self) -> None:  # write JSON list of card dicts, indent=2
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(
                obj=[c.to_dict() for c in self.cards],
                fp=f,
                indent=2,
            )

    def __len__(self) -> int:
        return len(self.cards)
