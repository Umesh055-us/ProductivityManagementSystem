"""Command-line interface for the Productivity Management System."""
import argparse
from productivity import TaskManager, Storage, Analytics, Visualizer

MENU = """
=== Productivity Management System ===
1. Add task          5. Search tasks
2. View tasks        6. Overdue tasks
3. Complete task     7. Analytics summary
4. Delete task       8. Generate charts
0. Exit
"""


def show(tasks):
    if not tasks:
        print("No tasks found.")
        return
    print(f"{'ID':<4}{'Title':<28}{'Category':<10}{'Priority':<9}{'Due':<12}{'Status'}")
    for t in tasks:
        flag = " (OVERDUE)" if t.is_overdue else ""
        print(f"{t.id:<4}{t.title[:26]:<28}{t.category:<10}{t.priority:<9}{(t.due_date or '-'):<12}{t.status}{flag}")


def ask_int(prompt, default=None):
    raw = input(prompt).strip()
    if not raw and default is not None:
        return default
    return int(raw)


def run(manager: TaskManager, out_dir: str):
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                t = manager.add_task(
                    input("Title: "), input("Category [General]: ").strip() or "General",
                    input("Priority (Low/Medium/High) [Medium]: ").strip() or "Medium",
                    input("Due date YYYY-MM-DD (optional): ").strip() or None,
                    ask_int("Estimated minutes [30]: ", 30))
                print(f"Added task #{t.id}")
            elif choice == "2":
                show(manager.tasks)
            elif choice == "3":
                tid = ask_int("Task id: ")
                raw = input("Actual minutes spent (optional): ").strip()
                manager.complete_task(tid, int(raw) if raw else None)
                print("Marked as completed.")
            elif choice == "4":
                manager.delete_task(ask_int("Task id: "))
                print("Deleted.")
            elif choice == "5":
                show(manager.search(input("Keyword: ")))
            elif choice == "6":
                show(manager.overdue())
            elif choice == "7":
                for k, v in Analytics(manager.tasks).summary().items():
                    print(f"{k:>22}: {v}")
            elif choice == "8":
                a = Analytics(manager.tasks)
                if a.empty:
                    print("Add some tasks first.")
                else:
                    for p in Visualizer(a, out_dir).generate_all():
                        print("Saved", p)
            elif choice == "0":
                print("Goodbye!")
                return
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as exc:
            print("Error:", exc)


def main():
    parser = argparse.ArgumentParser(description="Productivity Management System")
    parser.add_argument("--data", default="data/tasks.json", help="path to tasks JSON file")
    parser.add_argument("--charts", action="store_true", help="generate charts and exit")
    parser.add_argument("--out", default="screenshots", help="chart output folder")
    args = parser.parse_args()
    manager = TaskManager(Storage(args.data))
    if args.charts:
        a = Analytics(manager.tasks)
        for p in Visualizer(a, args.out).generate_all():
            print("Saved", p)
        return
    run(manager, args.out)


if __name__ == "__main__":
    main()
