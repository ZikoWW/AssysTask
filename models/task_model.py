import json
import os
from datetime import datetime


class Task:
    def __init__(self, task_id, title, description, start_date, due_date, status="TODO", assignee=""):
        self.id = task_id
        self.title = title
        self.description = description
        self.start_date = start_date  # Nouveau champ
        self.due_date = due_date      # string "YYYY-MM-DD"
        self.status = status          # "TODO" / "IN_PROGRESS" / "DONE"
        self.assignee = assignee

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "start_date": self.start_date,  # Nouveau
            "due_date": self.due_date,
            "assignee": self.assignee,
            "status": self.status,
        }

    @staticmethod
    def from_dict(data):
        return Task(
            task_id=data.get("id"),
            title=data.get("title", ""),
            description=data.get("description", ""),
            start_date=data.get("start_date", ""),  # Nouveau champ
            due_date=data.get("due_date", ""),
            status=data.get("status", "TODO"),
            assignee=data.get("assignee", ""),
        )


class TaskRepository:
    def __init__(self, json_path="data/tasks.json"):
        self.json_path = json_path
        self.tasks = []
        self.load()

    def load(self):
        if not os.path.exists(self.json_path):
            self.tasks = []
            return
        try:
            with open(self.json_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.tasks = [Task.from_dict(item) for item in data]
        except Exception:
            self.tasks = []

    def save(self):
        data = [task.to_dict() for task in self.tasks]
        with open(self.json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def _generate_id(self):
        if not self.tasks:
            return 1
        return max(task.id for task in self.tasks) + 1

    def add_task(self, title: str, description: str = "", start_date: str = "", 
                 due_date: str = "", assignee: str = "", status: str = "TODO") -> Task:
        task = Task(self.next_id, title, description, start_date, due_date, assignee, status)
        self.tasks.append(task)
        self.next_id += 1
        self.save_tasks()
        return task

    def update_task(self, task):
        for i, t in enumerate(self.tasks):
            if t.id == task.id:
                self.tasks[i] = task
                self.save()
                return True
        return False

    def delete_task(self, task_id):
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self.save()

    def get_all_tasks(self):
        return list(self.tasks)

    def get_tasks_by_date(self, date_str):
        return [t for t in self.tasks if t.due_date == date_str]

    def get_task_by_id(self, task_id):
        for t in self.tasks:
            if t.id == task_id:
                return t
        return None
