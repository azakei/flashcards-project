from backend.src.models.app import App
from backend.src.models.folder import Folder


def create_folder(app: App, folder_name: str, folder_description: str = ""):
    stripped_folder_name = folder_name.strip()
    if stripped_folder_name == "":
        raise ValueError("The folder name is empty.")
    for folder in app.folders:
        if folder.name == stripped_folder_name:
            raise ValueError(f"A folder named '{stripped_folder_name}' already exists.")
    app.folders.append(Folder(stripped_folder_name, folder_description))


def delete_folder(app: App, folder_name: str):
    for folder in app.folders:
        if folder.name == folder_name:
            app.folders.remove(folder)
            return
    raise ValueError(f"The folder '{folder_name}' does not exist.")
