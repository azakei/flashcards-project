from dataclasses import dataclass, field
from .flashcard import Flashcard


@dataclass
class Set:
    name: str
    description: str
    flashcards: list[Flashcard] = field(default_factory=list)
