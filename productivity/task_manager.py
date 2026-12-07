"""Create, read, update and delete tasks."""
from datetime import date
from typing import List, Optional
from .models import Task, DATE_FMT
from .storage import Storage


class TaskManager:
    def __init__(self, storage: Optional[Storage] = None):
        self.storage = storage or Storage()
        self.tasks: List[Task] = self.storage.load()

    # ---- helpers
    def _next_id(self) -> int:
        return max((t.id for t in self.tasks), default=0) + 1

    def _save(self) -> None:
        self.storage.save(self.tasks)

    def get(self, task_id: int) -> Task:
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise KeyError(f"No task with id {task_id}")

    # ---- CRUD
    def add_task(self, title: str, category: str = "General", priority: str = "Medium",
                 due_date: Optional[str] = None, est_minutes: int = 30) -> Task:
        task = Task(id=self._next_id(), title=title, category=category,
                    priority=priority, due_date=due_date, est_minutes=est_minutes)
        self.tasks.append(task)
        self._save()
        return task

    def update_task(self, task_id: int, **changes) -> Task:
        task = self.get(task_id)
        updated = Task.from_dict({**task.to_dict(), **changes})  # re-validates
        self.tasks[self.tasks.index(task)] = updated
        self._save()
        return updated

    def complete_task(self, task_id: int, actual_minutes: Optional[int] = None) -> Task:
        return self.update_task(task_id, status="Completed",
                                completed_at=date.today().strftime(DATE_FMT),
                                actual_minutes=actual_minutes)

    def delete_task(self, task_id: int) -> None:
        self.tasks.remove(self.get(task_id))
        self._save()

    # ---- queries
    def filter(self, status: Optional[str] = None, category: Optional[str] = None,
               priority: Optional[str] = None) -> List[Task]:
        result = self.tasks
        if status:
            result = [t for t in result if t.status == status]
        if category:
            result = [t for t in result if t.category.lower() == category.lower()]
        if priority:
            result = [t for t in result if t.priority == priority]
        return result

    def search(self, keyword: str) -> List[Task]:
        key = keyword.lower()
        return [t for t in self.tasks if key in t.title.lower() or key in t.category.lower()]

    def overdue(self) -> List[Task]:
        return [t for t in self.tasks if t.is_overdue]
