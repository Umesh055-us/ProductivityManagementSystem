from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image,
                                Table, TableStyle, Preformatted, KeepTogether)

OUT = "docs/Productivity_Management_System_Final_Report.pdf"
NAME, ROLL = "Umesh Garg", "2601201052"
BLUE = colors.HexColor("#2c7be5")

ss = getSampleStyleSheet()
body = ParagraphStyle("body", parent=ss["Normal"], fontSize=10.5, leading=15, alignment=TA_JUSTIFY, spaceAfter=6)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], textColor=BLUE, fontSize=16, spaceBefore=10, spaceAfter=8)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], textColor=colors.HexColor("#1a3d6d"), fontSize=12.5, spaceBefore=8, spaceAfter=4)
cap = ParagraphStyle("cap", parent=ss["Italic"], fontSize=9, alignment=TA_CENTER, textColor=colors.grey, spaceAfter=10)
code = ParagraphStyle("code", fontName="Courier", fontSize=7.5, leading=10, backColor=colors.HexColor("#f4f6f8"),
                      borderPadding=6, spaceAfter=10)
title = ParagraphStyle("title", parent=ss["Title"], fontSize=28, textColor=BLUE, leading=34)
sub = ParagraphStyle("sub", parent=ss["Normal"], fontSize=14, alignment=TA_CENTER, leading=20)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=14, bulletIndent=2, spaceAfter=2, alignment=0)

P = lambda t, s=body: Paragraph(t, s)
B = lambda items: [Paragraph(i, bullet, bulletText="•") for i in items]


def img(path, w=15):
    from PIL import Image as PI
    iw, ih = PI.open(path).size
    return Image(path, width=w * cm, height=w * cm * ih / iw)


cell = ParagraphStyle("cell", parent=ss["Normal"], fontSize=9, leading=11.5)
cellh = ParagraphStyle("cellh", parent=cell, textColor=colors.white, fontName="Helvetica-Bold")


def table(data, widths=None):
    data = [[Paragraph(str(c), cellh if r == 0 else cell) for c in row] for r, row in enumerate(data)]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLUE), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.lightgrey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f8ff")]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.grey)
    canvas.drawString(2 * cm, 1.2 * cm, f"Productivity Management System  |  {NAME}  |  Roll No. {ROLL}")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.restoreState()


s = []
# ---- cover
s += [Spacer(1, 5 * cm), P("Productivity Management System", title), Spacer(1, 0.5 * cm),
      P("An Integrated Python-Based System for Task Management,<br/>Productivity Analytics and Visual Insights", sub),
      Spacer(1, 2.5 * cm), P("<b>Capstone Project - Final Report</b>", sub), Spacer(1, 1 * cm),
      P(f"Submitted by: <b>{NAME}</b>", sub), P(f"Roll Number: <b>{ROLL}</b>", sub),
      P("Language: Python 3 | Libraries: pandas, matplotlib", sub), PageBreak()]

# ---- contents
s += [P("Table of Contents", h1)]
toc = ["1. Abstract", "2. Introduction and Objectives", "3. Tools and Technologies", "4. System Architecture",
       "5. Module Description", "6. Analytics Methodology", "7. Results and Visual Insights", "8. Testing",
       "9. Challenges and Learnings", "10. Future Scope", "11. Conclusion", "12. References"]
s += [P(t) for t in toc] + [PageBreak()]

# ---- 1-2
s += [P("1. Abstract", h1),
      P("Managing daily tasks and understanding how time is actually spent is a common challenge for students and professionals. "
        "This project presents a Python-based Productivity Management System that combines three capabilities in one tool: "
        "(1) task management with categories, priorities, deadlines and time estimates, (2) analytics that quantify productivity "
        "through completion rate, on-time rate, estimate accuracy, streaks and a composite productivity score, and (3) visual insights "
        "in the form of charts and a one-page dashboard. Data is stored in a JSON file, analysed with pandas and visualised with matplotlib. "
        "The system is modular, tested with unit tests and usable through a command-line interface."),
      P("2. Introduction and Objectives", h1),
      P("Most to-do applications only record what needs to be done. They rarely answer questions such as <i>Am I finishing tasks on time?</i>, "
        "<i>Which category do I neglect?</i> or <i>Do I estimate durations realistically?</i> This project closes that gap by pairing "
        "a task manager with an analytics engine."),
      P("<b>Objectives</b>")] + B([
          "Build a task manager supporting add, view, update, complete, delete, search and filter operations.",
          "Persist data so that tasks survive between sessions.",
          "Analyse productivity trends using pandas (rates, streaks, category and priority breakdowns, weekly trend).",
          "Generate clear visual insights with matplotlib, including a summary dashboard.",
          "Follow good engineering practice: modular design, input validation, error handling and unit tests."])

# ---- 3
s += [P("3. Tools and Technologies", h1),
      table([["Tool", "Purpose"],
             ["Python 3", "Core programming language"],
             ["pandas", "Data analysis and aggregation of task records"],
             ["matplotlib", "Chart generation (line, bar, pie, scatter, dashboard)"],
             ["JSON", "Lightweight file-based persistence"],
             ["unittest", "Automated testing"],
             ["Git / GitHub", "Version control and project hosting"]], [4 * cm, 12 * cm]), Spacer(1, 6)]

# ---- 4
s += [P("4. System Architecture", h1),
      P("The system follows a layered, modular design. The command-line interface (<font face='Courier'>main.py</font>) talks to the "
        "<font face='Courier'>TaskManager</font>, which validates data through the <font face='Courier'>Task</font> model and persists it through "
        "<font face='Courier'>Storage</font>. The <font face='Courier'>Analytics</font> class converts tasks into a pandas DataFrame and computes metrics, "
        "which the <font face='Courier'>Visualizer</font> then renders as charts."),
      KeepTogether(Preformatted("""
 main.py (CLI) --> TaskManager --> Storage --> data/tasks.json
      |                |
      |                +-- Task model (validation)
      v
 Visualizer <-- Analytics (pandas DataFrame -> metrics)
 (charts)
""", code))]

# ---- 5
s += [P("5. Module Description", h1),
      table([["Module", "Responsibility"],
             ["models.py", "Task dataclass with fields (id, title, category, priority, due date, estimates, status); validates priority, status, title and date format; computes overdue state."],
             ["storage.py", "Reads and writes the task list as JSON; raises a clear error for corrupted files."],
             ["task_manager.py", "Add, update, complete, delete, search, filter and overdue queries; auto-assigns IDs and saves after every change."],
             ["analytics.py", "Builds a DataFrame and computes completion rate, on-time rate, estimate accuracy, streaks, breakdowns, weekly trend and productivity score."],
             ["visualizer.py", "Creates five charts including a four-panel dashboard; saves PNG files."],
             ["main.py", "Interactive menu and command-line options (--data, --charts, --out)."]],
            [3.4 * cm, 12.6 * cm]), Spacer(1, 8),
      P("Example - task validation and overdue detection (models.py):", h2),
      Preformatted("""def __post_init__(self):
    if self.priority not in PRIORITIES:
        raise ValueError(f"priority must be one of {PRIORITIES}")
    if not self.title.strip():
        raise ValueError("title cannot be empty")

@property
def is_overdue(self) -> bool:
    if self.status == "Completed" or not self.due_date:
        return False
    return datetime.strptime(self.due_date, DATE_FMT).date() < date.today()""", code)]

# ---- 6
s += [P("6. Analytics Methodology", h1),
      table([["Metric", "Definition"],
             ["Completion rate", "Completed tasks / total tasks x 100"],
             ["On-time rate", "Completed tasks finished on or before the due date / completed tasks with a due date x 100"],
             ["Estimate accuracy", "Mean of actual minutes / estimated minutes (1.0 = perfect estimation)"],
             ["Best streak", "Longest run of consecutive days with at least one completed task"],
             ["Weekly trend", "Completed tasks resampled by week"],
             ["Productivity score", "0.5 x completion rate + 0.3 x on-time rate + 0.2 x priority-weighted completion (High = 3, Medium = 2, Low = 1)"]],
            [4 * cm, 12 * cm]), Spacer(1, 6),
      P("The priority-weighted component rewards finishing important work: completing a High-priority task contributes three times as much as a Low-priority one. "
        "The weights (50/30/20) are a design choice and can be tuned in <font face='Courier'>analytics.py</font>.")]

# ---- 7
s += [PageBreak(), P("7. Results and Visual Insights", h1),
      P("To demonstrate the system, 60 sample tasks across four categories (Study, Coding, Health, Personal) were generated over roughly 40 days using "
        "<font face='Courier'>generate_sample_data.py</font>. <b>This is demonstration data, not real usage records.</b> The key results were:"),
      table([["Metric", "Result"], ["Total tasks", "60"], ["Completed", "44"], ["Completion rate", "73.3%"],
             ["On-time rate", "72.7%"], ["Estimate accuracy", "1.01x"], ["Best streak", "5 days"], ["Productivity score", "73.0 / 100"]],
            [7 * cm, 5 * cm]), Spacer(1, 8),
      P("Category performance (sample data)", h2),
      table([["Category", "Total", "Completed", "Rate"], ["Personal", "19", "12", "63.2%"], ["Health", "17", "13", "76.5%"],
             ["Study", "15", "12", "80.0%"], ["Coding", "9", "7", "77.8%"]], [5 * cm, 3 * cm, 3 * cm, 3 * cm]),
      Spacer(1, 6),
      P("<b>Interpretation:</b> Study tasks have the highest completion rate (80%), while Personal tasks lag (63.2%) and are the largest category, "
        "suggesting that low-stakes chores are the ones most often postponed. Estimates are close to reality on average (1.01x), "
        "though individual tasks vary widely, as the scatter plot shows."),
      img("screenshots/dashboard.png", 15.5), P("Figure 1: Productivity dashboard", cap),
      img("screenshots/completion_trend.png", 14), P("Figure 2: Tasks completed over time (daily and weekly)", cap),
      img("screenshots/category_breakdown.png", 14), P("Figure 3: Total vs completed tasks by category", cap),
      Table([[img("screenshots/priority_distribution.png", 7.5), img("screenshots/estimate_vs_actual.png", 8)]]),
      P("Figure 4: Priority distribution (left) and estimated vs actual time (right)", cap)]

# ---- 8
s += [P("8. Testing", h1),
      P("Seven unit tests were written with Python's <font face='Courier'>unittest</font> module and all pass. They cover persistence, input validation, "
        "complete/delete behaviour, overdue detection, search, analytics rates and the empty-data case."),
      table([["Test", "Checks", "Result"],
             ["test_add_and_persist", "Task saved to disk and reloaded", "Pass"],
             ["test_invalid_priority", "Rejects invalid priority", "Pass"],
             ["test_empty_title", "Rejects blank title", "Pass"],
             ["test_complete_and_delete", "Status change, deletion, KeyError afterwards", "Pass"],
             ["test_overdue_and_search", "Overdue list and keyword search", "Pass"],
             ["test_rates_and_score", "Completion 50%, on-time 100%, score > 0", "Pass"],
             ["test_empty", "Analytics handles no data", "Pass"]], [5 * cm, 8 * cm, 3 * cm])]

# ---- 9-12
s += [P("9. Challenges and Learnings", h1)] + B([
          "Handling empty datasets so that analytics and charts do not crash.",
          "Designing a fair productivity score that balances quantity, punctuality and priority.",
          "Working with dates consistently by validating formats once, at the model level.",
          "Separating concerns (model, storage, logic, analytics, charts) made each part easy to test."]) + [
      P("10. Future Scope", h1)] + B([
          "A graphical or web interface (Tkinter, Streamlit or Flask).",
          "Recurring tasks, reminders and calendar integration.",
          "Pomodoro-style timers and automatic time tracking.",
          "Machine-learning suggestions for better estimates and optimal working hours.",
          "Export of reports to PDF or Excel and a multi-user database such as SQLite."]) + [
      P("11. Conclusion", h1),
      P("The Productivity Management System meets its goal of integrating task management, analytics and visualisation in one Python application. "
        "It lets users record work, measure how well they follow through, and see trends at a glance. The modular structure, validation and tests make it "
        "reliable and easy to extend, and the project strengthened practical skills in Python, pandas, matplotlib and Git."),
      P("12. References", h1)] + B([
          "Python Software Foundation. Python 3 Documentation. https://docs.python.org/3/",
          "pandas Development Team. pandas Documentation. https://pandas.pydata.org/docs/",
          "Hunter, J. D. Matplotlib: A 2D Graphics Environment. Computing in Science and Engineering, 2007.",
          "GitHub Docs. https://docs.github.com"])

SimpleDocTemplate(OUT, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm, bottomMargin=2 * cm,
                  title="Productivity Management System - Final Report", author=NAME).build(s, onFirstPage=lambda c, d: None, onLaterPages=footer)
print("built", OUT)
