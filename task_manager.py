import json
import uuid

from pathlib import Path
from datetime import datetime

from config import DATA_FILE, PRIORITIES


class TaskManager:

    def __init__(self, file_path=DATA_FILE):

        self.file_path = Path(file_path)
        self.tasks = self.load_tasks()

    def load_tasks(self):

        if not self.file_path.exists():
            return []

        with self.file_path.open(
            "r", encoding="utf-8"
        ) as file:

            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Invalid task data.")

        return data

    def save_tasks(self, tasks):

        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        temp_file = self.file_path.with_suffix(".tmp")

        with temp_file.open(
            "w", encoding="utf-8"
        ) as file:

            json.dump(
                tasks,
                file,
                indent=4,
                ensure_ascii=False
            )

        temp_file.replace(self.file_path)

        self.tasks = tasks

    def validate_task(self, title, priority, due_date):

        if not title.strip():
            raise ValueError("Task name is required.")

        if priority not in PRIORITIES:
            raise ValueError("Invalid priority.")

        if due_date:

            try:
                datetime.strptime(
                    due_date, "%Y-%m-%d"
                )

            except ValueError:
                raise ValueError(
                    "Enter date in YYYY-MM-DD format."
                )

    def add_task(
        self,
        title,
        priority="Medium",
        due_date=""
    ):

        self.validate_task(title, priority, due_date)

        task = {
            "id": str(uuid.uuid4()),
            "title": title.strip(),
            "priority": priority,
            "due_date": due_date,
            "status": "Pending",
            "created_at": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        self.save_tasks(self.tasks + [task])

        return task

    def get_tasks(self):

        return self.tasks

    def get_task(self, task_id):

        for task in self.tasks:

            if task["id"] == task_id:
                return task

        raise ValueError("Task not found.")

    def update_task(
        self,
        task_id,
        title,
        priority,
        due_date
    ):

        self.get_task(task_id)
        self.validate_task(title, priority, due_date)

        updated_tasks = [
            {
                **task,
                "title": title.strip(),
                "priority": priority,
                "due_date": due_date
            }
            if task["id"] == task_id
            else task.copy()
            for task in self.tasks
        ]

        self.save_tasks(updated_tasks)

    def toggle_status(self, task_id):

        self.get_task(task_id)

        updated_tasks = [
            {
                **task,
                "status": (
                    "Completed"
                    if task["status"] == "Pending"
                    else "Pending"
                )
            }
            if task["id"] == task_id
            else task.copy()
            for task in self.tasks
        ]

        self.save_tasks(updated_tasks)

    def delete_task(self, task_id):

        self.get_task(task_id)

        self.save_tasks([
            task
            for task in self.tasks
            if task["id"] != task_id
        ])

    def get_statistics(self):

        total = len(self.tasks)

        completed = sum(
            task["status"] == "Completed"
            for task in self.tasks
        )

        pending = total - completed

        progress = (
            completed / total * 100
            if total else 0
        )

        return total, completed, pending, progress