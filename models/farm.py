import uuid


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
        letterhead: dict | None = None,
        farm_id: str | None = None,
    ):
        self.farm_id = farm_id or f"SHB-{uuid.uuid4().hex[:6].upper()}"
        self.farmer_id = farmer_id  # <-- Foreign Key pointing to Farmer.farmer_id
        self.owner_name = owner_name.strip()
        self.farm_name = farm_name
        self.country = country.strip()
        self.county = county.strip()
        self.sub_county = sub_county.strip()
        self.total_acres = total_acres
        self.water_source = water_source.strip()
        self.letterhead = letterhead or {
            "business_header": self.farm_title,
            "tagline_address": self.formatted_location,
        }
        self.assets: list = []  # <-- 1:N list (One Farm -> Many FarmAssets)

    @property
    def farm_name(self) -> str:
        return self._farm_name

    @farm_name.setter
    def farm_name(self, value: str) -> None:
        self._farm_name = value.strip()

    @property
    def farm_title(self) -> str:
        if self._farm_name:
            return self._farm_name
        first_name = self.owner_name.split()[0] if self.owner_name else "Farmer"
        return f"{first_name}'s Shamba"

    @property
    def total_acres(self) -> float:
        return self._total_acres

    @total_acres.setter
    def total_acres(self, value: float) -> None:
        acres = float(value)
        if acres <= 0:
            raise ValueError("Total farm size must be greater than 0 acres.")
        self._total_acres = acres

    @property
    def formatted_location(self) -> str:
        parts = [p for p in (self.sub_county, self.county, self.country) if p]
        return ", ".join(parts)

    def add_asset(self, asset) -> None:
        """Attach a Livestock, CropPlot, or Poultry asset to this Farm (1:N)."""
        asset.farm_id = self.farm_id
        if asset not in self.assets:
            self.assets.append(asset)

    def allocated_crop_acres(self) -> float:
        return sum(getattr(a, "acres_allocated", 0.0) for a in self.assets)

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
            "letterhead": self.letterhead,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Farm":
        return cls(
            farm_id=data["farm_id"],
            farmer_id=data["farmer_id"],
            farm_name=data.get("farm_name", ""),
            owner_name=data["owner_name"],
            country=data["country"],
            county=data["county"],
            sub_county=data.get("sub_county", ""),
            total_acres=data["total_acres"],
            water_source=data["water_source"],
            letterhead=data.get("letterhead"),
        )

    def __repr__(self) -> str:
        return f"Farm(id={self.farm_id!r}, title={self.farm_title!r}, assets={len(self.assets)})"