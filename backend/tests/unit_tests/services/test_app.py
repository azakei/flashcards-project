from backend.src.models.app import App
from backend.src.models.folder import Folder
from backend.src.services.app import add_folder, delete_folder

import pytest
from pathlib import Path


class MockApp(App):
    def __init__(self):
        folder_a = Folder("folder_A", "folder_A description")
        folder_b = Folder("folder_B", "folder_B description")
        folder_c = Folder("folder_C", "folder_C description")
        folder_d = Folder("folder_D", "folder_D description")
        self.app = App("mock_app", Path("."), [folder_a, folder_b, folder_c, folder_d])


class TestAddFolder:
    def test_new_name(self):
        app = MockApp().app
        folder_name = "folder_Z"
        folder_description = "folder_Z description."
        add_folder(app, folder_name, folder_description)
        assert folder_name in [app.folders[i].name for i in range(len(app.folders))]

    def test_existing_name(self):
        app = MockApp().app
        folder_name = "folder_A"
        folder_description = "folder_A description."
        with pytest.raises(ValueError):
            add_folder(app, folder_name, folder_description)

    def test_empty_name(self):
        app = MockApp().app
        folder_name = ""
        folder_description = "folder_A description."
        with pytest.raises(ValueError):
            add_folder(app, folder_name, folder_description)

    def test_blank_name(self):
        app = MockApp().app
        folder_name = "  "
        folder_description = "folder_A description."
        with pytest.raises(ValueError):
            add_folder(app, folder_name, folder_description)

    def test_no_description(self):
        app = MockApp().app
        folder_name = "folder_Z"
        add_folder(app, folder_name)
        assert folder_name in [app.folders[i].name for i in range(len(app.folders))]

    def test_empty_description(self):
        app = MockApp().app
        folder_name = "folder_Z"
        folder_description = ""
        add_folder(app, folder_name, folder_description)
        assert folder_name in [app.folders[i].name for i in range(len(app.folders))]


class TestDeleteFolder:
    def test_existing_name(self):
        app = MockApp().app
        folder_name = "folder_A"
        delete_folder(app, folder_name)
        assert folder_name not in [app.folders[i].name for i in range(len(app.folders))]

    def test_non_existing_name(self):
        app = MockApp().app
        folder_name = "folder_Z"
        with pytest.raises(ValueError):
            delete_folder(app, folder_name)

    def test_empty_name(self):
        app = MockApp().app
        folder_name = ""
        with pytest.raises(ValueError):
            delete_folder(app, folder_name)
