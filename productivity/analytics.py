"""Productivity analytics built on pandas."""
from typing import Dict, List
import pandas as pd
from .models import Task

PRIORITY_WEIGHT = {"Low": 1, "Medium": 2, "High": 3}


class Analytics:
    def __init__(self, tasks: List[Task]):
        self.df = pd.DataFrame([t.to_dict() for t in tasks])
        if self.df.empty:
            return
        for col in ("created_at", "due_date", "completed_at"):
            self.df[col] = pd.to_datetime(self.df[col])

    @property
    def empty(self) -> bool:
        return self.df.empty

    def completed(self) -> pd.DataFrame:
        return self.df[self.df["status"] == "Completed"] if not self.empty else self.df

    def completion_rate(self) -> float:
        if self.empty:
            return 0.0
        return round(100 * len(self.completed()) / len(self.df), 1)

    def on_time_rate(self) -> float:
        done = self.completed().dropna(subset=["due_date"])
        if done.empty:
            return 0.0
        return round(100 * (done["completed_at"] <= done["due_date"]).mean(), 1)

    def avg_time_accuracy(self) -> float:
        """Average actual / estimated minutes (1.0 = perfect estimates)."""
        done = self.completed().dropna(subset=["actual_minutes"])
        if done.empty:
            return 0.0
        return round((done["actual_minutes"] / done["est_minutes"]).mean(), 2)

    def by_category(self) -> pd.DataFrame:
        if self.empty:
            return pd.DataFrame()
        g = self.df.groupby("category")
        out = pd.DataFrame({"total": g.size(),
                            "completed": g.apply(lambda x: (x["status"] == "Completed").sum())})
        out["rate_%"] = (100 * out["completed"] / out["total"]).round(1)
        return out.sort_values("total", ascending=False)

    def by_priority(self) -> pd.Series:
        return self.df["priority"].value_counts() if not self.empty else pd.Series(dtype=int)

    def daily_completions(self) -> pd.Series:
        done = self.completed()
        if done.empty:
            return pd.Series(dtype=int)
        return done.groupby("completed_at").size()

    def weekly_trend(self) -> pd.Series:
        daily = self.daily_completions()
        return daily.resample("W").sum() if not daily.empty else daily

    def best_streak(self) -> int:
        days = sorted(self.daily_completions().index)
        best = cur = 0
        prev = None
        for d in days:
            cur = cur + 1 if prev is not None and (d - prev).days == 1 else 1
            best, prev = max(best, cur), d
        return best

    def productivity_score(self) -> float:
        """0-100 score: 50% completion, 30% on-time, 20% priority-weighted completion."""
        if self.empty:
            return 0.0
        done = self.completed()
        weights = self.df["priority"].map(PRIORITY_WEIGHT)
        weighted = (done["priority"].map(PRIORITY_WEIGHT).sum() / weights.sum()) * 100
        score = 0.5 * self.completion_rate() + 0.3 * self.on_time_rate() + 0.2 * weighted
        return round(score, 1)

    def summary(self) -> Dict[str, object]:
        if self.empty:
            return {"total_tasks": 0}
        return {
            "total_tasks": len(self.df),
            "completed": len(self.completed()),
            "completion_rate_%": self.completion_rate(),
            "on_time_rate_%": self.on_time_rate(),
            "estimate_accuracy": self.avg_time_accuracy(),
            "best_streak_days": self.best_streak(),
            "productivity_score": self.productivity_score(),
        }
