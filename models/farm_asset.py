import uuid
from datetime import date
from models.care_task import CareTask


class FarmAsset:
    """Base asset owned by a Farm (via farm_id) with many CareTasks."""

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
        self.name = name.strip()
        self.tag_code = tag_code.strip().upper()
        self.acquired_date = acquired_date or date.today().isoformat()
        self.notes = notes.strip()
        self.care_tasks: list[CareTask] = []  # <-- 1:N / M:N list of CareTasks

    def assign_task(self, task: CareTask) -> None:
        """Link this FarmAsset and CareTask together (M:N)."""
        if task not in self.care_tasks:
            self.care_tasks.append(task)
        task.add_asset(self)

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
            "care_tasks": [t.to_dict() for t in self.care_tasks],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "FarmAsset":
        asset = cls(
            asset_id=data["asset_id"],
            farm_id=data["farm_id"],
            name=data["name"],
            tag_code=data["tag_code"],
            acquired_date=data.get("acquired_date"),
            notes=data.get("notes", ""),
        )
        for t_data in data.get("care_tasks", []):
            asset.assign_task(CareTask.from_dict(t_data))
        return asset