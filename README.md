# Productivity Management System

An integrated Python-based system that helps users **manage tasks**, **analyze productivity trends** and **generate visual insights**.

**Author:** Umesh Garg (Roll No. 2601201052)

## Features
- Task management: add, view, update, complete, delete, search and filter tasks (category, priority, due date, time estimates)
- JSON persistence (data survives between runs)
- Analytics with pandas: completion rate, on-time rate, estimate accuracy, streaks, category/priority breakdown, weekly trend, productivity score (0-100)
- Visual insights with matplotlib: trend line, category chart, priority pie, estimate-vs-actual scatter, one-page dashboard
- Command-line menu interface and unit tests

## Project Structure
```
ProductivityManagementSystem/
├── main.py                  # CLI entry point
├── generate_sample_data.py  # creates data/sample_tasks.json
├── productivity/
│   ├── models.py            # Task dataclass + validation
│   ├── storage.py           # JSON load/save
│   ├── task_manager.py      # CRUD, search, filters
│   ├── analytics.py         # pandas-based metrics
│   └── visualizer.py        # matplotlib charts
├── tests/test_system.py     # unit tests
├── data/sample_tasks.json   # demo data (60 tasks)
├── screenshots/             # generated charts
└── docs/Productivity_Management_System_Final_Report.pdf
```

## Setup
```bash
pip install -r requirements.txt
python generate_sample_data.py          # optional demo data
```

## Usage
```bash
python main.py                                   # interactive menu (uses data/tasks.json)
python main.py --data data/sample_tasks.json     # explore the demo data
python main.py --data data/sample_tasks.json --charts   # just generate charts
python -m unittest discover -s tests -v          # run tests
```

## Productivity Score
`score = 0.5 × completion rate + 0.3 × on-time rate + 0.2 × priority-weighted completion`

## Sample Output
![Dashboard](screenshots/dashboard.png)
