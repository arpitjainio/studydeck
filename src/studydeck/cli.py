"""studydeck CLI — thin wrapper over Deck. Business logic lives in deck.py."""

import argparse
import sys
from collections import Counter
from pathlib import Path

from studydeck.deck import Deck
from studydeck.errors import DeckError
from studydeck.models import Card

DEFAULT_DECK_PATH = Path("deck.json")


def cmd_add(deck: Deck, question: str, answer: str, tags: list[str]) -> None:
    # TODO: build a Card, deck.add(), deck.save(), confirm to user
    card = Card(question=question, answer=answer, tags=tags)
    deck.add(card=card)
    deck.save()
    print(f"new card added to the deck {deck.path}")


def cmd_list(deck: Deck, tag: str | None) -> None:
    cards = deck.cards

    if tag is not None:
        q = tag.lower()
        cards = [c for c in cards if any(q in t.lower() for t in c.tags)]

    if len(cards) == 0:
        print("No match")
    else:
        for c in cards:
            print(c.to_dict())


def cmd_stats(deck: Deck) -> None:
    total_cards = len(deck.cards)
    # TODO: print total cards, and card count per tag (top N by count is fine)
    tags_set = {}

    for c in deck.cards:
        for t in c.tags:
            tags_set[t.lower()] = tags_set.get(t.lower(), 0) + 1

    print(f"Total cards: {total_cards}")
    top_n = Counter(tags_set).most_common()
    print(f"Top N tags by card counts \n{top_n}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="studydeck")
    cmd = p.add_subparsers(dest="cmd")
    add = cmd.add_parser("add", help="Adds a card")
    add.add_argument("question")
    add.add_argument("answer")
    add.add_argument("--tag", help="Repetable tags", default=[], action="append")
    list = cmd.add_parser("list", help="list cards")
    list.add_argument("--tag", help="filter by tag")
    cmd.add_parser("stats")
    p.add_argument(
        "-v", "--verbose", action="store_true", help="show full traceback on error"
    )

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    deck = Deck(DEFAULT_DECK_PATH)

    try:
        deck.load()
        cmd = args.cmd

        if cmd == "add":
            cmd_add(
                deck=deck,
                question=args.question,
                answer=args.answer,
                tags=args.tag,
            )
        elif cmd == "list":
            cmd_list(deck=deck, tag=args.tag)
        elif cmd == "stats":
            cmd_stats(deck=deck)
    except DeckError as e:
        if args.verbose:
            raise
        print(f"studydeck: error: {e}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
