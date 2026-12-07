"""Data model for a single task."""
from dataclasses import dataclass, asdict
from datetime import datetime, date
from typing import Optional

PRIORITIES = ("Low", "Medium", "High")
STATUSES = ("Pending", "In Progress", "Completed")
DATE_FMT = "%Y-%m-%d"


@dataclass
class Task:
    id: int
    title: str
    category: str = "General"
    priority: str = "Medium"
    due_date: Optional[str] = None          # YYYY-MM-DD
    created_at: str = ""                    # YYYY-MM-DD
    completed_at: Optional[str] = None      # YYYY-MM-DD
    est_minutes: int = 30
    actual_minutes: Optional[int] = None
    status: str = "Pending"

    def __post_init__(self):
        if self.priority not in PRIORITIES:
            raise ValueError(f"priority must be one of {PRIORITIES}")
        if self.status not in STATUSES:
            raise ValueError(f"status must be one of {STATUSES}")
        if not self.title.strip():
            raise ValueError("title cannot be empty")
        if not self.created_at:
            self.created_at = date.today().strftime(DATE_FMT)
        for value in (self.due_date, self.created_at, self.completed_at):
            if value:
                datetime.strptime(value, DATE_FMT)  # validates format

    @property
    def is_overdue(self) -> bool:
        if self.status == "Completed" or not self.due_date:
            return False
        return datetime.strptime(self.due_date, DATE_FMT).date() < date.today()

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(**data)
