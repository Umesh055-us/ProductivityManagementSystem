"""Create realistic sample data so analytics and charts can be demonstrated."""
import random
from datetime import date, timedelta
from productivity import Storage, Task

random.seed(42)
CATEGORIES = {
    "Study": ["Revise Python OOP", "Finish DSA assignment", "Read research paper", "Practice SQL queries",
              "Prepare lab record", "Watch ML lecture", "Solve mock test"],
    "Coding": ["Build login module", "Fix API bug", "Write unit tests", "Refactor utils", "Push to GitHub",
               "Create REST endpoint", "Code review"],
    "Health": ["Morning run", "Gym session", "Meal prep", "Yoga", "Sleep tracking review"],
    "Personal": ["Pay bills", "Clean room", "Call family", "Buy groceries", "Plan weekend"],
}
PRIORITIES = ["Low", "Medium", "High"]


def main(path="data/sample_tasks.json", n=60):
    start = date.today() - timedelta(days=40)
    tasks = []
    for i in range(1, n + 1):
        cat = random.choice(list(CATEGORIES))
        created = start + timedelta(days=random.randint(0, 36))
        due = created + timedelta(days=random.randint(1, 6))
        est = random.choice([20, 30, 45, 60, 90, 120])
        done = random.random() < 0.75
        t = Task(id=i, title=random.choice(CATEGORIES[cat]), category=cat,
                 priority=random.choices(PRIORITIES, [2, 4, 3])[0],
                 due_date=due.isoformat(), created_at=created.isoformat(), est_minutes=est)
        if done:
            finish = due + timedelta(days=random.choice([-2, -1, 0, 0, 0, 1, 2]))
            finish = max(created, min(finish, date.today()))
            t.status, t.completed_at = "Completed", finish.isoformat()
            t.actual_minutes = max(5, int(est * random.uniform(0.6, 1.5)))
        tasks.append(t)
    Storage(path).save(tasks)
    print(f"Wrote {len(tasks)} sample tasks to {path}")


if __name__ == "__main__":
    main()
