from backend.src.models.folder import Folder
from backend.src.models.set import Set
from backend.src.services.folder import create_set, delete_set, move_set

import pytest


class MockFolder:
    def __init__(self):
        set_a = Set("set_A", "set_A description")
        set_b = Set("set_B", "set_B description")
        set_c = Set("set_C", "set_C description")
        set_d = Set("set_D", "set_D description")
        self.folder_A = Folder(
            "mock_folder_A", "mock_folder_A description", [set_a, set_b]
        )
        self.folder_B = Folder(
            "mock_folder_B", "mock_folder_B description", [set_c, set_d]
        )


class TestCreateSet:
    def test_new_name(self):
        folder = MockFolder().folder_A
        set_name = "set_Z"
        set_description = "set_Z description"
        create_set(folder, set_name, set_description)
        assert set_name in [folder.sets[i].name for i in range(len(folder.sets))]

    def test_existing_name(self):
        folder = MockFolder().folder_A
        set_name = "set_B"
        set_description = "set_B description"
        with pytest.raises(ValueError):
            create_set(folder, set_name, set_description)

    def test_empty_name(self):
        folder = MockFolder().folder_A
        set_name = ""
        set_description = "set_Z description"
        with pytest.raises(ValueError):
            create_set(folder, set_name, set_description)

    def test_blank_name(self):
        folder = MockFolder().folder_A
        set_name = "  "
        set_description = "set_Z description"
        with pytest.raises(ValueError):
            create_set(folder, set_name, set_description)

    def test_no_description(self):
        folder = MockFolder().folder_A
        set_name = "set_Z"
        create_set(folder, set_name)
        assert set_name in [folder.sets[i].name for i in range(len(folder.sets))]

    def test_empty_description(self):
        folder = MockFolder().folder_A
        set_name = "set_Z"
        set_description = ""
        create_set(folder, set_name, set_description)
        assert set_name in [folder.sets[i].name for i in range(len(folder.sets))]


class TestDeleteSet:
    def test_existing_name(self):
        folder = MockFolder().folder_A
        set_name = "set_B"
        delete_set(folder, set_name)
        assert set_name not in [folder.sets[i].name for i in range(len(folder.sets))]

    def test_non_existing_name(self):
        folder = MockFolder().folder_A
        set_name = "set_Z"
        with pytest.raises(ValueError):
            delete_set(folder, set_name)

    def test_empty_name(self):
        folder = MockFolder().folder_A
        set_name = ""
        with pytest.raises(ValueError):
            delete_set(folder, set_name)


class TestMoveSet:
    def test_existing_name(self):
        folder_a = MockFolder().folder_A
        folder_b = MockFolder().folder_B
        set_name = "set_A"
        move_set(set_name, folder_a, folder_b)
        assert set_name not in [
            folder_a.sets[i].name for i in range(len(folder_a.sets))
        ]
        assert set_name in [folder_b.sets[i].name for i in range(len(folder_b.sets))]

    def non_existing_name(self):
        folder_a = MockFolder().folder_A
        folder_b = MockFolder().folder_B
        set_name = "set_Z"
        with pytest.raises(ValueError):
            move_set(set_name, folder_a, folder_b)
