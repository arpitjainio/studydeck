from studydeck.models import Card


def test_from_dict_does_not_share_tags() -> None:
    data = {"question": "q", "answer": "a", "tags": ["x"]}
    c1 = Card.from_dict(data)
    c2 = Card.from_dict(data)
    c1.tags.append("y")
    assert c2.tags == ["x"]  # ← should FAIL right now
