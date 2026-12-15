import uuid
from datetime import date


class FarmAsset:
    """Base parent class for all productive assets on a farm (Livestock & CropPlot)."""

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
        self.farm_id = farm_id
        self.name = name
        self.tag_code = tag_code.strip().upper()
        self.acquired_date = acquired_date or date.today().isoformat()
        self.notes = notes.strip()

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Asset name cannot be empty.")
        self._name = cleaned

    @staticmethod
    def build_tag_code(farm_prefix: str, category_code: str, sequence_num: int) -> str:
        return f"{farm_prefix.upper()}-{category_code.upper()}-{sequence_num:04d}"

    def summary(self) -> str:
        return f"[{self.tag_code}] {self.name} (Acquired: {self.acquired_date})"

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