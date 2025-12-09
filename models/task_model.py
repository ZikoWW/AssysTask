import json
import os
from datetime import datetime, timedelta
from typing import List, Optional


class Task:
    def __init__(self, id: int, title: str, description: str = "", 
                 start_date: str = "", due_date: str = "", assignee: str = "", status: str = "TODO"):
        self.id = id
        self.title = title
        self.description = description
        self.start_date = start_date
        self.due_date = due_date
        self.assignee = assignee
        self.status = status

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "start_date": self.start_date,
            "due_date": self.due_date,
            "assignee": self.assignee,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        # Gérer les anciennes tâches sans start_date
        start_date = data.get('start_date', '')
        
        if not start_date and data.get('due_date'):
            # Si pas de start_date, calculer 7 jours avant due_date
            try:
                due = datetime.strptime(data['due_date'], "%Y-%m-%d")
                start = due - timedelta(days=7)
                start_date = start.strftime("%Y-%m-%d")
            except:
                start_date = data['due_date']
        
        return cls(
            id=data.get('id', 0),
            title=data.get('title', ''),
            description=data.get('description', ''),
            start_date=start_date,
            due_date=data.get('due_date', ''),
            assignee=data.get('assignee', ''),
            status=data.get('status', 'TODO')
        )


class TaskRepository:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.tasks: List[Task] = []
        self.next_id = 1
        self.load_tasks()

    def load_tasks(self):
        print(f"📂 Chargement des tâches depuis : {self.file_path}")
        
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    print(f"📊 Données JSON brutes : {data}")
                    
                    self.tasks = [Task.from_dict(task_data) for task_data in data]
                    
                    print(f"✅ {len(self.tasks)} tâches chargées")
                    for task in self.tasks:
                        print(f"  - ID:{task.id} | {task.title} | {task.start_date} → {task.due_date}")
                    
                    if self.tasks:
                        self.next_id = max(task.id for task in self.tasks) + 1
            except json.JSONDecodeError as e:
                print(f"❌ Erreur JSON : {e}")
                self.tasks = []
            except Exception as e:
                print(f"❌ Erreur générale : {e}")
                self.tasks = []
        else:
            print(f"⚠️ Fichier non trouvé : {self.file_path}")

    def save_tasks(self):
        print(f"💾 Sauvegarde de {len(self.tasks)} tâches...")
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=2, ensure_ascii=False)
        print(f"✅ Tâches sauvegardées dans {self.file_path}")

    def add_task(self, title: str, description: str = "", start_date: str = "", 
                 due_date: str = "", assignee: str = "", status: str = "TODO") -> Task:
        task = Task(self.next_id, title, description, start_date, due_date, assignee, status)
        self.tasks.append(task)
        self.next_id += 1
        self.save_tasks()
        print(f"✅ Tâche ajoutée : {task.title}")
        return task

    def get_all_tasks(self) -> List[Task]:
        print(f"🔍 Récupération de toutes les tâches : {len(self.tasks)} trouvées")
        return self.tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def get_tasks_by_date(self, date_str: str) -> List[Task]:
        return [task for task in self.tasks if task.due_date == date_str]

    def update_task(self, task: Task):
        print(f"🔄 Mise à jour de la tâche ID:{task.id}")
        for i, existing_task in enumerate(self.tasks):
            if existing_task.id == task.id:
                self.tasks[i] = task
                self.save_tasks()
                return
        print(f"⚠️ Tâche ID:{task.id} non trouvée pour mise à jour")

    def delete_task(self, task_id: int):
        print(f"🗑️ Suppression de la tâche ID:{task_id}")
        before_count = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id]
        after_count = len(self.tasks)
        
        if before_count > after_count:
            self.save_tasks()
            print(f"✅ Tâche supprimée ({before_count} → {after_count})")
        else:
            print(f"⚠️ Tâche ID:{task_id} non trouvée")
