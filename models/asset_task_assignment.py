import uuid
from datetime import date


class AssetTaskAssignment:
    """Association class connecting FarmAsset <-> CareTask (Many-to-Many)."""

    def __init__(
        self,
        asset_id: str,
        task_id: str,
        scheduled_date: str | None = None,
        status: str = "Pending",
        assignment_id: str | None = None,
    ):
        self.assignment_id = assignment_id or f"ASN-{uuid.uuid4().hex[:6].upper()}"
        self.asset_id = asset_id
        self.task_id = task_id
        self.scheduled_date = scheduled_date or date.today().isoformat()
        self.status = status

    def mark_completed(self) -> None:
        self.status = "Completed"

    def to_dict(self) -> dict:
        return {
            "assignment_id": self.assignment_id,
            "asset_id": self.asset_id,
            "task_id": self.task_id,
            "scheduled_date": self.scheduled_date,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "AssetTaskAssignment":
        return cls(
            assignment_id=data["assignment_id"],
            asset_id=data["asset_id"],
            task_id=data["task_id"],
            scheduled_date=data.get("scheduled_date"),
            status=data.get("status", "Pending"),
        )