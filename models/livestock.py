from models.farm_asset import FarmAsset


class Livestock(FarmAsset):
    """Child class representing an individual farm animal inheriting from FarmAsset."""

    ASSET_TYPE = "LIVESTOCK"

    def __init__(
        self,
        farm_id: str,
        name: str,
        tag_code: str,
        species: str,
        breed: str = "Mixed",
        weight_kg: float = 0.0,
        health_status: str = "Healthy",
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
        self.species = species.strip().title()
        self.breed = breed.strip().title()
        self.weight_kg = weight_kg
        self.health_status = health_status.strip().title()

    @property
    def weight_kg(self) -> float:
        return self._weight_kg

    @weight_kg.setter
    def weight_kg(self, value: float) -> None:
        weight = float(value)
        if weight < 0:
            raise ValueError("Weight cannot be negative.")
        self._weight_kg = weight

    def summary(self) -> str:
        return (
            f"[{self.tag_code}] {self.name} — {self.species} ({self.breed}) | "
            f"{self.weight_kg} kg | Status: {self.health_status}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update(
            {
                "species": self.species,
                "breed": self.breed,
                "weight_kg": self.weight_kg,
                "health_status": self.health_status,
            }
        )
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Livestock":
        return cls(
            asset_id=data["asset_id"],
            farm_id=data["farm_id"],
            name=data["name"],
            tag_code=data["tag_code"],
            species=data["species"],
            breed=data.get("breed", "Mixed"),
            weight_kg=data.get("weight_kg", 0.0),
            health_status=data.get("health_status", "Healthy"),
            acquired_date=data.get("acquired_date"),
            notes=data.get("notes", ""),
        )