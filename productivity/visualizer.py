"""Matplotlib charts for visual insights."""
import os
import matplotlib
matplotlib.use("Agg")  # works without a display; charts are saved to files
import matplotlib.pyplot as plt
from .analytics import Analytics

COLORS = {"High": "#d9534f", "Medium": "#f0ad4e", "Low": "#5cb85c"}


class Visualizer:
    def __init__(self, analytics: Analytics, out_dir: str = "screenshots"):
        self.a = analytics
        self.out_dir = out_dir
        os.makedirs(out_dir, exist_ok=True)

    def _save(self, fig, name: str) -> str:
        path = os.path.join(self.out_dir, name)
        fig.tight_layout()
        fig.savefig(path, dpi=150)
        plt.close(fig)
        return path

    def completion_trend(self) -> str:
        fig, ax = plt.subplots(figsize=(7, 3.5))
        daily = self.a.daily_completions()
        ax.plot(daily.index, daily.values, marker="o", color="#2c7be5", label="Daily")
        weekly = self.a.weekly_trend()
        ax.bar(weekly.index, weekly.values, width=5, alpha=0.25, color="#2c7be5", label="Weekly total")
        ax.set(title="Tasks Completed Over Time", ylabel="Tasks")
        ax.legend()
        fig.autofmt_xdate()
        return self._save(fig, "completion_trend.png")

    def category_breakdown(self) -> str:
        fig, ax = plt.subplots(figsize=(7, 3.5))
        cat = self.a.by_category()
        x = range(len(cat))
        ax.bar(x, cat["total"], label="Total", color="#adb5bd")
        ax.bar(x, cat["completed"], label="Completed", color="#2c7be5")
        ax.set_xticks(list(x))
        ax.set_xticklabels(cat.index)
        ax.set(title="Tasks by Category", ylabel="Tasks")
        ax.legend()
        return self._save(fig, "category_breakdown.png")

    def priority_distribution(self) -> str:
        fig, ax = plt.subplots(figsize=(4.5, 4))
        p = self.a.by_priority()
        ax.pie(p.values, labels=p.index, autopct="%1.0f%%", startangle=90,
               colors=[COLORS[k] for k in p.index])
        ax.set_title("Priority Distribution")
        return self._save(fig, "priority_distribution.png")

    def estimate_vs_actual(self) -> str:
        fig, ax = plt.subplots(figsize=(5, 4))
        d = self.a.completed().dropna(subset=["actual_minutes"])
        ax.scatter(d["est_minutes"], d["actual_minutes"], color="#2c7be5", alpha=0.7)
        top = max(d["est_minutes"].max(), d["actual_minutes"].max()) + 10
        ax.plot([0, top], [0, top], "--", color="grey", label="Perfect estimate")
        ax.set(title="Estimated vs Actual Time", xlabel="Estimated (min)", ylabel="Actual (min)")
        ax.legend()
        return self._save(fig, "estimate_vs_actual.png")

    def dashboard(self) -> str:
        s = self.a.summary()
        fig, axes = plt.subplots(2, 2, figsize=(10, 7))
        daily = self.a.daily_completions()
        axes[0, 0].plot(daily.index, daily.values, marker="o", color="#2c7be5")
        axes[0, 0].set_title("Daily Completions")
        axes[0, 0].tick_params(axis="x", rotation=30)
        cat = self.a.by_category()
        axes[0, 1].barh(cat.index, cat["rate_%"], color="#2c7be5")
        axes[0, 1].set(title="Completion Rate by Category (%)", xlim=(0, 100))
        p = self.a.by_priority()
        axes[1, 0].pie(p.values, labels=p.index, autopct="%1.0f%%", colors=[COLORS[k] for k in p.index])
        axes[1, 0].set_title("Priority Mix")
        axes[1, 1].axis("off")
        text = (f"Productivity Score: {s['productivity_score']}/100\n\n"
                f"Tasks: {s['completed']}/{s['total_tasks']} completed\n"
                f"Completion rate: {s['completion_rate_%']}%\n"
                f"On-time rate: {s['on_time_rate_%']}%\n"
                f"Estimate accuracy: {s['estimate_accuracy']}x\n"
                f"Best streak: {s['best_streak_days']} days")
        axes[1, 1].text(0.05, 0.5, text, fontsize=13, va="center",
                        bbox=dict(boxstyle="round", fc="#eef4ff", ec="#2c7be5"))
        fig.suptitle("Productivity Dashboard", fontsize=16, fontweight="bold")
        return self._save(fig, "dashboard.png")

    def generate_all(self):
        return [self.completion_trend(), self.category_breakdown(), self.priority_distribution(),
                self.estimate_vs_actual(), self.dashboard()]
