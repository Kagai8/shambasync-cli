import uuid


class CareTask:
    """M:N side -> can be assigned to many FarmAssets via self.assignments."""

    def __init__(self, title: str, category: str, description: str = "", task_id: str | None = None):
        self.task_id = task_id or f"TASK-{uuid.uuid4().hex[:6].upper()}"
        self.title = title
        self.category = category.strip().title()
        self.description = description.strip()
        self.assignments: list = []  # <-- Holds all AssetTaskAssignments using this task

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Care task title cannot be empty.")
        self._title = cleaned

    def add_assignment(self, assignment) -> None:
        if assignment not in self.assignments:
            self.assignments.append(assignment)

    def to_dict(self) -> dict:
        return {
            "task_id": self.task_id,
            "title": self.title,
            "category": self.category,
            "description": self.description,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "CareTask":
        return cls(
            task_id=data["task_id"],
            title=data["title"],
            category=data.get("category", "General"),
            description=data.get("description", ""),
        )