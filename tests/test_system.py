import os
import tempfile
import unittest
from datetime import date, timedelta

from productivity import TaskManager, Storage, Analytics


def make_manager():
    path = os.path.join(tempfile.mkdtemp(), "tasks.json")
    return TaskManager(Storage(path)), path


class TaskManagerTests(unittest.TestCase):
    def test_add_and_persist(self):
        m, path = make_manager()
        m.add_task("Write report", "Study", "High")
        self.assertEqual(len(TaskManager(Storage(path)).tasks), 1)

    def test_invalid_priority(self):
        m, _ = make_manager()
        with self.assertRaises(ValueError):
            m.add_task("Bad", priority="Urgent")

    def test_empty_title(self):
        m, _ = make_manager()
        with self.assertRaises(ValueError):
            m.add_task("   ")

    def test_complete_and_delete(self):
        m, _ = make_manager()
        t = m.add_task("Task")
        m.complete_task(t.id, actual_minutes=25)
        self.assertEqual(m.get(t.id).status, "Completed")
        m.delete_task(t.id)
        with self.assertRaises(KeyError):
            m.get(t.id)

    def test_overdue_and_search(self):
        m, _ = make_manager()
        past = (date.today() - timedelta(days=3)).isoformat()
        m.add_task("Old task", due_date=past)
        m.add_task("Fresh task")
        self.assertEqual(len(m.overdue()), 1)
        self.assertEqual(len(m.search("fresh")), 1)


class AnalyticsTests(unittest.TestCase):
    def test_rates_and_score(self):
        m, _ = make_manager()
        today = date.today().isoformat()
        a = m.add_task("A", due_date=today, priority="High")
        m.add_task("B", due_date=today)
        m.complete_task(a.id, 30)
        an = Analytics(m.tasks)
        self.assertEqual(an.completion_rate(), 50.0)
        self.assertEqual(an.on_time_rate(), 100.0)
        self.assertGreater(an.productivity_score(), 0)

    def test_empty(self):
        self.assertEqual(Analytics([]).summary(), {"total_tasks": 0})


if __name__ == "__main__":
    unittest.main()
