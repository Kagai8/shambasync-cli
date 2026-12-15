from models.farm_asset import FarmAsset


class Poultry(FarmAsset):
    """Child class representing a poultry flock inheriting from FarmAsset."""

    ASSET_TYPE = "POULTRY"

    def __init__(
        self,
        farm_id: str,
        name: str,
        tag_code: str,
        bird_type: str,
        flock_count: int,
        purpose: str = "Eggs",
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
        self.bird_type = bird_type.strip()
        self.flock_count = int(flock_count)
        self.purpose = purpose.strip()

    def describe(self) -> str:
        return (
            f"[{self.ASSET_TYPE}] {self.name} ({self.tag_code}) - "
            f"{self.flock_count} {self.bird_type} ({self.purpose})"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "bird_type": self.bird_type,
            "flock_count": self.flock_count,
            "purpose": self.purpose,
        })
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Poultry":
        return cls(
            asset_id=data["asset_id"],
            farm_id=data["farm_id"],
            name=data["name"],
            tag_code=data["tag_code"],
            bird_type=data["bird_type"],
            flock_count=data["flock_count"],
            purpose=data.get("purpose", "Eggs"),
            acquired_date=data.get("acquired_date"),
            notes=data.get("notes", ""),
        )