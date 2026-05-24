from dataclasses import dataclass, field
from .set import Set


@dataclass
class Folder:
    name: str
    description: str
    sets: list[Set] = field(default_factory=list)
