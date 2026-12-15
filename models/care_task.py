import uuid
from datetime import date


class CareTask:
    """Care task that can be linked to many FarmAssets (M:N)."""

    def __init__(
        self,
        title: str,
        category: str,
        scheduled_date: str | None = None,
        status: str = "Pending",
        task_id: str | None = None,
    ):
        self.task_id = task_id or f"TASK-{uuid.uuid4().hex[:6].upper()}"
        self.title = title.strip()
        self.category = category.strip().title()
        self.scheduled_date = scheduled_date or date.today().isoformat()
        self.status = status
        self.assets: list = []  # <-- M:N list (One CareTask -> Many FarmAssets)

    def add_asset(self, asset) -> None:
        if asset not in self.assets:
            self.assets.append(asset)

    def to_dict(self) -> dict:
        return {
            "task_id": self.task_id,
            "title": self.title,
            "category": self.category,
            "scheduled_date": self.scheduled_date,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "CareTask":
        return cls(
            task_id=data["task_id"],
            title=data["title"],
            category=data.get("category", "General"),
            scheduled_date=data.get("scheduled_date"),
            status=data.get("status", "Pending"),
        )