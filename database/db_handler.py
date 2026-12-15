import json
from pathlib import Path
from models.farmer import Farmer
from models.farm import Farm
from models.livestock import Livestock
from models.crop_plot import CropPlot
from models.poultry import Poultry
from models.care_task import CareTask
from models.asset_task_assignment import AssetTaskAssignment


class DatabaseHandler:
    """Persists models to JSON and rebuilds their OOP relationships on load."""

    def __init__(self, db_path: str = "database/db.json"):
        self.db_path = Path(db_path)
        self._ensure_db_exists()

    def _ensure_db_exists(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.db_path.exists():
            default_tasks = [
                CareTask("FMD Vaccination", "Livestock", "Foot-and-mouth vaccine dose").to_dict(),
                CareTask("Deworming", "Livestock", "Routine broad-spectrum dewormer").to_dict(),
                CareTask("Drip Irrigation Check", "Crop", "Inspect lines and soil moisture").to_dict(),
                CareTask("Newcastle Vaccine", "Poultry", "Drinking-water flock immunization").to_dict(),
            ]
            self.db_path.write_text(
                json.dumps(
                    {"farmers": [], "farms": [], "assets": [], "care_tasks": default_tasks, "assignments": []},
                    indent=2,
                )
            )

    def save_all(self, farmers: list[Farmer], care_tasks: list[CareTask]) -> None:
        """Traverse the object graph (Farmer -> Farm -> Asset -> Assignment) and save."""
        farms = [farm for farmer in farmers for farm in farmer.farms]
        assets = [asset for farm in farms for asset in farm.assets]
        assignments = [asn for asset in assets for asn in asset.assignments]

        payload = {
            "farmers": [f.to_dict() for f in farmers],
            "farms": [fm.to_dict() for fm in farms],
            "assets": [a.to_dict() for a in assets],
            "care_tasks": [t.to_dict() for t in care_tasks],
            "assignments": [asn.to_dict() for asn in assignments],
        }
        self.db_path.write_text(json.dumps(payload, indent=2))

    def load_all(self) -> dict:
        raw = json.loads(self.db_path.read_text())

        farmers = [Farmer.from_dict(item) for item in raw.get("farmers", [])]
        farms = [Farm.from_dict(item) for item in raw.get("farms", [])]
        care_tasks = [CareTask.from_dict(item) for item in raw.get("care_tasks", [])]
        assignments = [AssetTaskAssignment.from_dict(item) for item in raw.get("assignments", [])]

        asset_classes = {"LIVESTOCK": Livestock, "CROP_PLOT": CropPlot, "POULTRY": Poultry}
        assets = []
        for item in raw.get("assets", []):
            cls = asset_classes.get(item.get("asset_type"))
            if cls:
                assets.append(cls.from_dict(item))

        # 1. Rebuild Farmer (1) -> Farm (Many)
        farmers_by_id = {f.farmer_id: f for f in farmers}
        for farm in farms:
            owner = farmers_by_id.get(farm.farmer_id)
            if owner:
                owner.add_farm(farm)

        # 2. Rebuild Farm (1) -> FarmAsset (Many)
        farms_by_id = {fm.farm_id: fm for fm in farms}
        for asset in assets:
            parent_farm = farms_by_id.get(asset.farm_id)
            if parent_farm:
                parent_farm.add_asset(asset)

        # 3. Rebuild FarmAsset (Many) <-> CareTask (Many) via AssetTaskAssignment
        assets_by_id = {a.asset_id: a for a in assets}
        tasks_by_id = {t.task_id: t for t in care_tasks}
        for asn in assignments:
            asset = assets_by_id.get(asn.asset_id)
            task = tasks_by_id.get(asn.task_id)
            if asset:
                asset.add_assignment(asn)
            if task:
                task.add_assignment(asn)

        return {"farmers": farmers, "care_tasks": care_tasks}