from models.farm_asset import FarmAsset
from models.care_task import CareTask


class Livestock(FarmAsset):
    ASSET_TYPE = "LIVESTOCK"

    def __init__(
        self,
        farm_id: str,
        name: str,
        tag_code: str,
        species: str,
        breed: str,
        weight_kg: float,
        health_status: str = "Healthy",
        acquired_date: str | None = None,
        notes: str = "",
        asset_id: str | None = None,
    ):
        super().__init__(farm_id, name, tag_code, acquired_date, notes, asset_id)
        self.species = species.strip()
        self.breed = breed.strip()
        self.weight_kg = float(weight_kg)
        self.health_status = health_status

    def describe(self) -> str:
        return (
            f"[{self.ASSET_TYPE}] {self.name} ({self.tag_code}) - "
            f"{self.breed} {self.species}, {self.weight_kg}kg [{self.health_status}]"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "species": self.species,
            "breed": self.breed,
            "weight_kg": self.weight_kg,
            "health_status": self.health_status,
        })
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Livestock":
        animal = cls(
            asset_id=data["asset_id"],
            farm_id=data["farm_id"],
            name=data["name"],
            tag_code=data["tag_code"],
            species=data["species"],
            breed=data["breed"],
            weight_kg=data["weight_kg"],
            health_status=data.get("health_status", "Healthy"),
            acquired_date=data.get("acquired_date"),
            notes=data.get("notes", ""),
        )
        for t in data.get("care_tasks", []):
            animal.assign_task(CareTask.from_dict(t))
        return animal