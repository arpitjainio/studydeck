from dataclasses import asdict, dataclass, field


@dataclass
class Card:
    question: str
    answer: str
    tags: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)


c = Card(question="What is mutability", answer="The ability to change in place")
print(c)
print(c.to_dict())


def rebind(xs):
    xs = xs + [99]


def mutate(xs):
    xs.append(99)


data = [1, 2]
rebind(data)
print(data)  # [1,2]
mutate(data)
print(data)  # [1,2,99]


def add_tag(tag: str, tags: None | list[str] = None) -> list[str]:
    if tags is None:
        tags = []

    tags.append(tag)

    return tags


print(add_tag("cs"))  # ['cs']
print(add_tag("it"))  # ['it']
