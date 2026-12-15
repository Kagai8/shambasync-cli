import uuid
from models.livestock import Livestock
from models.crop_plot import CropPlot
from models.poultry import Poultry


class Farm:
    """Child of Farmer (via farmer_id) and 1:N Parent of FarmAssets (via self.assets)."""

    def __init__(
        self,
        farmer_id: str,
        farm_name: str,
        owner_name: str,
        country: str,
        county: str,
        total_acres: float,
        water_source: str,
        sub_county: str = "",
        farm_id: str | None = None,
    ):
        self.farm_id = farm_id or f"SHB-{uuid.uuid4().hex[:6].upper()}"
        self.farmer_id = farmer_id  # <-- Foreign Key pointing to Farmer.farmer_id
        self.owner_name = owner_name.strip()
        self.farm_name = farm_name.strip()
        self.country = country.strip()
        self.county = county.strip()
        self.sub_county = sub_county.strip()
        self.total_acres = float(total_acres)
        self.water_source = water_source.strip()
        self.assets: list = []  # <-- 1:N list (One Farm -> Many FarmAssets)

    @property
    def farm_title(self) -> str:
        return self.farm_name or f"{self.owner_name.split()[0]}'s Shamba"

    @property
    def formatted_location(self) -> str:
        return ", ".join(p for p in (self.sub_county, self.county, self.country) if p)

    def add_asset(self, asset) -> None:
        """Attach a Livestock, CropPlot, or Poultry asset to this Farm (1:N)."""
        asset.farm_id = self.farm_id
        if asset not in self.assets:
            self.assets.append(asset)

    def summary(self) -> str:
        return (
            f"Farm: {self.farm_title} ({self.farm_id}) | Owner: {self.owner_name} | "
            f"Location: {self.formatted_location} | Size: {self.total_acres} acres | "
            f"Water: {self.water_source} | Assets: {len(self.assets)}"
        )

    def to_dict(self) -> dict:
        return {
            "farm_id": self.farm_id,
            "farmer_id": self.farmer_id,
            "farm_name": self.farm_name,
            "owner_name": self.owner_name,
            "country": self.country,
            "county": self.county,
            "sub_county": self.sub_county,
            "total_acres": self.total_acres,
            "water_source": self.water_source,
            "assets": [a.to_dict() for a in self.assets],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Farm":
        farm = cls(
            farm_id=data["farm_id"],
            farmer_id=data["farmer_id"],
            farm_name=data.get("farm_name", ""),
            owner_name=data["owner_name"],
            country=data["country"],
            county=data["county"],
            sub_county=data.get("sub_county", ""),
            total_acres=data["total_acres"],
            water_source=data["water_source"],
        )
        asset_types = {"LIVESTOCK": Livestock, "CROP_PLOT": CropPlot, "POULTRY": Poultry}
        for a_data in data.get("assets", []):
            asset_cls = asset_types.get(a_data.get("asset_type"))
            if asset_cls:
                farm.add_asset(asset_cls.from_dict(a_data))
        return farm