from dataclasses import dataclass
from pathlib import Path


@dataclass
class FlashcardSide:
    text: str
    image_path: Path  # TODO: resolve - what to do when there is no image
