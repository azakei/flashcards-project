from backend.src.models.folder import Folder
from backend.src.models.set import Set
import dataclasses


def create_set(folder: Folder, set_name: str, set_description: str = ""):
    stripped_set_name = set_name.strip()
    if stripped_set_name == "":
        raise ValueError("The folder name is empty.")
    for set in folder.sets:
        if set.name == stripped_set_name:
            raise ValueError(f"A set named '{stripped_set_name}' already exists.")
    folder.sets.append(Folder(stripped_set_name, set_description))


def delete_set(folder: Folder, set_name: str):
    for set in folder.sets:
        if set.name == set_name:
            folder.sets.remove(set)
            return
    raise ValueError(f"The folder '{set_name}' does not exist.")


def move_set(set_name: str, from_folder: Folder, to_folder: Folder):
    target_set = None
    for set in from_folder.sets:
        if set.name == set_name:
            target_set = Set(**dataclasses.asdict(set))
            from_folder.sets.remove(set)
            to_folder.sets.append(target_set)
            return
    raise ValueError(f"The folder '{set_name}' does not exist.")
