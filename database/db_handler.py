import json
from pathlib import Path
from models.farmer import Farmer
from models.farm import Farm
from models.livestock import Livestock
from models.crop_plot import CropPlot
from models.care_task import CareTask
from models.asset_task_assignment import AssetTaskAssignment
from utils.logger import get_logger

DEFAULT_DB_PATH = Path(__file__).resolve().parent / "db.json"
logger = get_logger("shambasync.database")


class DatabaseHandler:
    """Manages saving and loading ShambaSync OOP objects in database/db.json."""

    def __init__(self, db_path: Path | str = DEFAULT_DB_PATH):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.db_path.exists():
            self._write_raw(self._default_schema())

    @staticmethod
    def _default_schema() -> dict:
        return {
            "farmers": [],
            "farms": [],
            "assets": [],
            "care_tasks": [
                {
                    "task_id": "TASK-001",
                    "title": "Foot & Mouth Vaccination",
                    "category": "Veterinary",
                    "description": "Routine semi-annual livestock immunization.",
                },
                {
                    "task_id": "TASK-002",
                    "title": "Deworming & Mineral Drench",
                    "category": "Veterinary",
                    "description": "Broad-spectrum parasite control and mineral supplement.",
                },
                {
                    "task_id": "TASK-003",
                    "title": "Top-Dress NPK Fertilizer",
                    "category": "Agronomy",
                    "description": "Apply nitrogen-rich fertilizer during vegetative growth.",
                },
            ],
            "assignments": [],
        }

    def _write_raw(self, payload: dict) -> None:
        with self.db_path.open("w", encoding="utf-8") as file:
            json.dump(payload, file, indent=2)

    def _read_raw(self) -> dict:
        try:
            with self.db_path.open("r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError) as exc:
            logger.error("Error reading %s (%s). Resetting schema.", self.db_path, exc)
            schema = self._default_schema()
            self._write_raw(schema)
            return schema

    def load_all(self) -> dict:
        """Load JSON records and rebuild OOP instances with 1:N relationships."""
        raw = self._read_raw()

        farmers = [Farmer.from_dict(item) for item in raw.get("farmers", [])]
        farms = [Farm.from_dict(item) for item in raw.get("farms", [])]

        assets = []
        for item in raw.get("assets", []):
            asset_type = item.get("asset_type")
            if asset_type == Livestock.ASSET_TYPE:
                assets.append(Livestock.from_dict(item))
            elif asset_type == CropPlot.ASSET_TYPE:
                assets.append(CropPlot.from_dict(item))

        # Re-link One-to-Many relationship: Farm -> FarmAssets
        farm_lookup = {farm.farm_id: farm for farm in farms}
        for asset in assets:
            parent_farm = farm_lookup.get(asset.farm_id)
            if parent_farm:
                parent_farm.add_asset(asset)

        care_tasks = [CareTask.from_dict(item) for item in raw.get("care_tasks", [])]
        assignments = [AssetTaskAssignment.from_dict(item) for item in raw.get("assignments", [])]

        logger.info(
            "Loaded %d farmers, %d farms, %d assets, %d tasks, %d assignments.",
            len(farmers),
            len(farms),
            len(assets),
            len(care_tasks),
            len(assignments),
        )

        return {
            "farmers": farmers,
            "farms": farms,
            "assets": assets,
            "care_tasks": care_tasks,
            "assignments": assignments,
        }

    def save_all(
        self,
        farmers: list[Farmer],
        farms: list[Farm],
        assets: list,
        care_tasks: list[CareTask],
        assignments: list[AssetTaskAssignment],
    ) -> None:
        """Serialize all OOP instances into JSON and write to database/db.json."""
        payload = {
            "farmers": [f.to_dict() for f in farmers],
            "farms": [fm.to_dict() for fm in farms],
            "assets": [a.to_dict() for a in assets],
            "care_tasks": [t.to_dict() for t in care_tasks],
            "assignments": [asn.to_dict() for asn in assignments],
        }
        self._write_raw(payload)
        logger.info("Saved database snapshot to %s", self.db_path)