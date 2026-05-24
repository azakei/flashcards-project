from dataclasses import dataclass
from .flashcard_side import FlashcardSide


@dataclass
class Flashcard:
    front: FlashcardSide
    back: FlashcardSide
