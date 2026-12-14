from models.farm_asset import FarmAsset


class CropPlot(FarmAsset):
    """Child class representing a cultivated crop block inheriting from FarmAsset."""

    ASSET_TYPE = "CROP_PLOT"

    def __init__(
        self,
        farm_id: str,
        name: str,
        tag_code: str,
        crop_type: str,
        acres_allocated: float,
        expected_harvest_date: str = "TBD",
        acquired_date: str | None = None,
        notes: str = "",
        asset_id: str | None = None,
    ):
        super().__init__(
            farm_id=farm_id,
            name=name,
            tag_code=tag_code,
            acquired_date=acquired_date,
            notes=notes,
            asset_id=asset_id,
        )
        self.crop_type = crop_type.strip().title()
        self.acres_allocated = acres_allocated
        self.expected_harvest_date = expected_harvest_date.strip()

    @property
    def acres_allocated(self) -> float:
        return self._acres_allocated

    @acres_allocated.setter
    def acres_allocated(self, value: float) -> None:
        acres = float(value)
        if acres <= 0:
            raise ValueError("Crop plot acreage must be greater than 0.")
        self._acres_allocated = acres

    def summary(self) -> str:
        return (
            f"[{self.tag_code}] {self.name} — {self.crop_type} | "
            f"{self.acres_allocated} Acres | Harvest: {self.expected_harvest_date}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update(
            {
                "crop_type": self.crop_type,
                "acres_allocated": self.acres_allocated,
                "expected_harvest_date": self.expected_harvest_date,
            }
        )
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "CropPlot":
        return cls(
            asset_id=data["asset_id"],
            farm_id=data["farm_id"],
            name=data["name"],
            tag_code=data["tag_code"],
            crop_type=data["crop_type"],
            acres_allocated=data["acres_allocated"],
            expected_harvest_date=data.get("expected_harvest_date", "TBD"),
            acquired_date=data.get("acquired_date"),
            notes=data.get("notes", ""),
        )