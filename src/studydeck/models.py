from dataclasses import asdict, dataclass, field
from typing import Self

from studydeck.errors import CardValidationError


@dataclass
class Card:
    question: str
    answer: str
    tags: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(obj=self)

    @classmethod
    def from_dict(cls, data: dict) -> Self:
        question: str | None = data.get("question")
        answer: str | None = data.get("answer")
        tags: list[str] | None = data.get("tags")

        if question is None or answer is None:
            raise CardValidationError("question and answer are mandatory")

        if tags is None:
            tags = []

        return cls(question=question, answer=answer, tags=list(tags))
