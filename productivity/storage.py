"""JSON file persistence for tasks."""
import json
import os
from typing import List
from .models import Task


class Storage:
    def __init__(self, path: str = "data/tasks.json"):
        self.path = path

    def load(self) -> List[Task]:
        if not os.path.exists(self.path):
            return []
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return [Task.from_dict(item) for item in json.load(f)]
        except (json.JSONDecodeError, TypeError, ValueError) as exc:
            raise RuntimeError(f"Could not read {self.path}: {exc}") from exc

    def save(self, tasks: List[Task]) -> None:
        folder = os.path.dirname(self.path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([t.to_dict() for t in tasks], f, indent=2)
