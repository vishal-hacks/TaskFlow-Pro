import unittest
import tempfile

from pathlib import Path
from task_manager import TaskManager


class TestTaskManager(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.file_path = (
            Path(self.temp_dir.name) / "tasks.json"
        )

        self.manager = TaskManager(self.file_path)

    def tearDown(self):

        self.temp_dir.cleanup()

    def test_initial_empty_tasks(self):

        self.assertEqual(
            len(self.manager.get_tasks()), 0
        )

    def test_add_task(self):

        self.manager.add_task(
            "Learn Python",
            "High",
            "2027-01-05"
        )

        self.assertEqual(
            len(self.manager.get_tasks()), 1
        )

    def test_default_priority(self):

        task = self.manager.add_task("Practice SQL")

        self.assertEqual(
            task["priority"], "Medium"
        )

    def test_update_task(self):

        task = self.manager.add_task("Old Task")

        self.manager.update_task(
            task["id"],
            "Updated Task",
            "High",
            "2027-01-10"
        )

        updated = self.manager.get_task(task["id"])

        self.assertEqual(
            updated["title"], "Updated Task"
        )

    def test_complete_task(self):

        task = self.manager.add_task("Learn Python")

        self.manager.toggle_status(task["id"])

        self.assertEqual(
            self.manager.get_task(task["id"])["status"],
            "Completed"
        )

    def test_reopen_task(self):

        task = self.manager.add_task("Learn Python")

        self.manager.toggle_status(task["id"])
        self.manager.toggle_status(task["id"])

        self.assertEqual(
            self.manager.get_task(task["id"])["status"],
            "Pending"
        )

    def test_delete_task(self):

        task = self.manager.add_task("Delete Me")

        self.manager.delete_task(task["id"])

        self.assertEqual(
            len(self.manager.get_tasks()), 0
        )

    def test_empty_title(self):

        with self.assertRaises(ValueError):

            self.manager.add_task("")

    def test_invalid_priority(self):

        with self.assertRaises(ValueError):

            self.manager.add_task(
                "Test Task", "Invalid"
            )

    def test_invalid_date(self):

        with self.assertRaises(ValueError):

            self.manager.add_task(
                "Test Task",
                "High",
                "2027-13-40"
            )

    def test_json_storage(self):

        self.manager.add_task("Saved Task")

        new_manager = TaskManager(self.file_path)

        self.assertEqual(
            new_manager.get_tasks()[0]["title"],
            "Saved Task"
        )

    def test_statistics(self):

        task1 = self.manager.add_task("Task One")
        self.manager.add_task("Task Two")

        self.manager.toggle_status(task1["id"])

        total, completed, pending, progress = (
            self.manager.get_statistics()
        )

        self.assertEqual(total, 2)
        self.assertEqual(completed, 1)
        self.assertEqual(pending, 1)
        self.assertEqual(progress, 50)


if __name__ == "__main__":

    unittest.main()