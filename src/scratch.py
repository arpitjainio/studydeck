# import argparse
# from dataclasses import asdict, dataclass, field
#
#
# @dataclass
# class Card:
#     question: str
#     answer: str
#     tags: list[str] = field(default_factory=list)
#
#     def to_dict(self) -> dict:
#         return asdict(self)
#
#
# c = Card(question="What is mutability", answer="The ability to change in place")
# print(c)
# print(c.to_dict())
#
#
# def rebind(xs):
#     xs = xs + [99]
#
#
# def mutate(xs):
#     xs.append(99)
#
#
# data = [1, 2]
# rebind(data)
# print(data)  # [1,2]
# mutate(data)
# print(data)  # [1,2,99]
#
#
# def add_tag(tag: str, tags: None | list[str] = None) -> list[str]:
#     if tags is None:
#         tags = []
#
#     tags.append(tag)
#
#     return tags
#
#
# print(add_tag("cs"))  # ['cs']
# print(add_tag("it"))  # ['it']
#
#
# @dataclass
# class Deck:
#     cards: list[str] = field(default_factory=list)
#     meta: dict = field(default_factory=dict)
#
#
# d1 = Deck()
# d2 = Deck()
# d1.cards.append("card1")
# d1.meta["name"] = "mine"
# print(
#     d2.cards
# )  # A) ['card1']  B) []  — why? B) because Deck class is using default_factory
# print(
#     d2.meta
# )  # A) {'name': 'mine'}  B) {}  — why? B) because Deck class is using default_factory
#
#
# def build_parser() -> argparse.ArgumentParser:
#     p = argparse.ArgumentParser(prog="studydeck")
#     cmd = p.add_subparsers(dest="cmd")
#     add = cmd.add_parser("add", help="Adds a card")
#     add.add_argument("question")
#     add.add_argument("answer")
#     add.add_argument("--tag", help="Repetable tags", default=[], action="append")
#     list = cmd.add_parser("list", help="list cards")
#     list.add_argument("--tag", help="filter by tag")
#     cmd.add_parser("stats")
#
#     return p
#
#
# def main(argv: list[str] | None = None):
#     parser = build_parser()
#     args = parser.parse_args(argv)
#     print(args)
#
#
# if __name__ == "__main__":
#     main()
#
#
# import json
# from contextlib import contextmanager, suppress
# from pathlib import Path
#
#
# class DeckCorruptError(Exception):
#     pass
#
#
# def load(path: Path):
#     try:
#         json.loads(path.read_text(encoding="utf-8"))
#     except json.JSONDecodeError as e:
#         raise DeckCorruptError(f"corrupt deck {path}") from e
#
#
# def load_clean(path: Path):
#     try:
#         json.loads(path.read_text(encoding="utf-8"))
#     except json.JSONDecodeError:
#         raise DeckCorruptError(f"corrupt deck {path}") from None
#
#
# def delete_missing_file(path: Path):
#     with suppress(FileNotFoundError):
#         path.unlink()
#
#
# @contextmanager
# def mark_running(path: Path):
#     flag = path.with_suffix(".running")
#     flag.touch()
#
#     try:
#         yield flag
#     finally:
#         flag.unlink(missing_ok=True)
#
#
# try:
#     print("calling mark_running")
#     genn = mark_running(path=Path("test.txt"))
#     print(genn.gen.send(None))
# except FileNotFoundError:
#     print("exception handled")
#
# from collections.abc import Iterator
#
#
# def iter_even(xs: list[int]) -> Iterator[int]:
#     for x in xs:
#         if x % 2 == 0:
#             yield x
#
#
# print(list(iter_even([1, 2, 3, 4, 5])) == [2, 4])
# # print(next(iter_even([1])))
#
#
# square_list: list[int] = [x * x for x in range(5)]
# square_gen: Iterator[int] = (x * x for x in range(5))
#
# print(square_list)
# print(list(square_gen))
# print(list(square_gen))
