from dataclasses import asdict, dataclass, field


@dataclass
class Card:
    question: str
    answer: str
    tags: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        question = data.get("question")
        answer = data.get("answer")
        tags = data.get("tags")

        if question is None or answer is None:
            raise ValueError("question and answer are mandatory")

        if tags is None:
            tags = []

        return cls(question, answer, tags)
