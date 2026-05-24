from dataclasses import dataclass
from .flashcard import Flashcard


@dataclass
class Set:
    name: str
    description: str
    flashcards: list[Flashcard]
