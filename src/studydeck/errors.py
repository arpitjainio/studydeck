"""StudyDeck exception taxonomy. CLI is the only place that catches these."""


class DeckError(Exception):
    """Base for all studydeck domain errors."""


class DeckCorruptError(DeckError):
    """The deck file exists but is not valid studydeck JSON."""


class CardValidationError(DeckError):
    """A Card's data violates the model (missing/invalid fields)."""
