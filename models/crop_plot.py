from models.farm_asset import FarmAsset
from models.care_task import CareTask


class CropPlot(FarmAsset):
    ASSET_TYPE = "CROP_PLOT"

    def __init__(
        self,
        farm_id: str,
        name: str,
        tag_code: str,
        crop_type: str,
        acres_allocated: float,
        expected_harvest_date: str,
        acquired_date: str | None = None,
        notes: str = "",
        asset_id: str | None = None,
    ):
        super().__init__(farm_id, name, tag_code, acquired_date, notes, asset_id)
        self.crop_type = crop_type.strip()
        self.acres_allocated = float(acres_allocated)
        self.expected_harvest_date = expected_harvest_date

    def describe(self) -> str:
        return (
            f"[{self.ASSET_TYPE}] {self.name} ({self.tag_code}) - "
            f"{self.crop_type}, {self.acres_allocated} acres (Harvest: {self.expected_harvest_date})"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "crop_type": self.crop_type,
            "acres_allocated": self.acres_allocated,
            "expected_harvest_date": self.expected_harvest_date,
        })
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "CropPlot":
        plot = cls(
            asset_id=data["asset_id"],
            farm_id=data["farm_id"],
            name=data["name"],
            tag_code=data["tag_code"],
            crop_type=data["crop_type"],
            acres_allocated=data["acres_allocated"],
            expected_harvest_date=data["expected_harvest_date"],
            acquired_date=data.get("acquired_date"),
            notes=data.get("notes", ""),
        )
        for t in data.get("care_tasks", []):
            plot.assign_task(CareTask.from_dict(t))
        return plot