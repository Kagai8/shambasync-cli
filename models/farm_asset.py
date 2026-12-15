import uuid
from datetime import date
from models.asset_task_assignment import AssetTaskAssignment


class FarmAsset:
    """Base asset owned by a Farm (via farm_id) with many AssetTaskAssignments."""

    ASSET_TYPE = "ASSET"

    def __init__(
        self,
        farm_id: str,
        name: str,
        tag_code: str,
        acquired_date: str | None = None,
        notes: str = "",
        asset_id: str | None = None,
    ):
        self.asset_id = asset_id or f"AST-{uuid.uuid4().hex[:6].upper()}"
        self.farm_id = farm_id  # <-- Foreign Key pointing to Farm.farm_id
        self.name = name
        self.tag_code = tag_code.strip().upper()
        self.acquired_date = acquired_date or date.today().isoformat()
        self.notes = notes.strip()
        self.assignments: list = []  # <-- 1:N list (One FarmAsset -> Many Assignments)

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Asset name cannot be empty.")
        self._name = cleaned

    def assign_task(self, task, scheduled_date: str | None = None) -> AssetTaskAssignment:
        """Link this FarmAsset to a CareTask via AssetTaskAssignment (M:N)."""
        assignment = AssetTaskAssignment(
            asset_id=self.asset_id,
            task_id=task.task_id,
            scheduled_date=scheduled_date,
        )
        self.add_assignment(assignment)
        task.add_assignment(assignment)
        return assignment

    def add_assignment(self, assignment: AssetTaskAssignment) -> None:
        if assignment not in self.assignments:
            self.assignments.append(assignment)

    def describe(self) -> str:
        return f"[{self.ASSET_TYPE}] {self.name} ({self.tag_code}) - Acquired: {self.acquired_date}"

    def to_dict(self) -> dict:
        return {
            "asset_id": self.asset_id,
            "asset_type": self.ASSET_TYPE,
            "farm_id": self.farm_id,
            "name": self.name,
            "tag_code": self.tag_code,
            "acquired_date": self.acquired_date,
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "FarmAsset":
        return cls(
            asset_id=data["asset_id"],
            farm_id=data["farm_id"],
            name=data["name"],
            tag_code=data["tag_code"],
            acquired_date=data.get("acquired_date"),
            notes=data.get("notes", ""),
        )