from dataclasses import dataclass
from pathlib import Path
from .folder import Folder


@dataclass
class App:
    name: str
    path: Path
    folders: list[Folder]
