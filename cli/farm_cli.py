import uuid
from models.farmer import Farmer
from models.farm import Farm
from models.livestock import Livestock
from models.crop_plot import CropPlot
from log.logger import get_logger
from cli.validators import prompt_date, prompt_float, prompt_int, prompt_non_empty

logger = get_logger("shambasync.farm")


def get_farmer_farm(farmer: Farmer, farms: list[Farm]) -> Farm | None:
    """Return the farm owned by the logged-in farmer, or None."""
    for farm in farms:
        if farm.owner_id == farmer.farmer_id:
            return farm
    return None


def manage_farm(farmer: Farmer, farms: list[Farm], save_fn) -> Farm:
    """Display existing farm summary or create a new farm for the farmer."""
    existing = get_farmer_farm(farmer, farms)
    if existing:
        print(f"\n{existing.summary()}")
        return existing

    print("\n--- Create Your Farm ---")
    name = prompt_non_empty("Farm Name: ")
    county = prompt_non_empty("County: ")
    acreage = prompt_float("Total Acreage: ", min_value=0.1)

    new_farm = Farm(f"FARM-{uuid.uuid4().hex[:6].upper()}", farmer.farmer_id, name, county, acreage)
    farms.append(new_farm)
    save_fn()
    logger.info("Created farm %s for farmer %s", new_farm.farm_id, farmer.farmer_id)
    print(f"Farm '{name}' created!")
    return new_farm


def add_livestock(farm: Farm | None, assets: list, save_fn) -> None:
    """Create a Livestock asset and attach it to the farm."""
    if not farm:
        print("Create your farm first (Option 1).")
        return

    print("\n--- Add Livestock ---")
    name = prompt_non_empty("Animal Name / Tag: ")
    species = prompt_non_empty("Species (e.g. Cattle, Goat): ")
    breed = prompt_non_empty("Breed: ")
    head_count = prompt_int("Head Count: ", min_value=1)

    animal = Livestock(f"AST-{uuid.uuid4().hex[:6].upper()}", farm.farm_id, name, species, breed, head_count)
    farm.add_asset(animal)
    assets.append(animal)
    save_fn()
    logger.info("Added livestock %s to farm %s", animal.asset_id, farm.farm_id)
    print(f"Added {animal.describe()}")


def add_crop_plot(farm: Farm | None, assets: list, save_fn) -> None:
    """Create a CropPlot asset and attach it to the farm."""
    if not farm:
        print("Create your farm first (Option 1).")
        return

    print("\n--- Add Crop Plot ---")
    name = prompt_non_empty("Plot Name (e.g. North Field): ")
    crop_type = prompt_non_empty("Crop Type (e.g. Maize, Tea): ")
    acres = prompt_float("Plot Size (Acres): ", min_value=0.1)
    planted = prompt_date("Planting Date (YYYY-MM-DD): ")

    plot = CropPlot(f"AST-{uuid.uuid4().hex[:6].upper()}", farm.farm_id, name, crop_type, acres, planted)
    farm.add_asset(plot)
    assets.append(plot)
    save_fn()
    logger.info("Added crop plot %s to farm %s", plot.asset_id, farm.farm_id)
    print(f"Added {plot.describe()}")


def view_assets(farm: Farm | None) -> None:
    """Print farm summary and polymorphic descriptions of every asset."""
    if not farm or not farm.assets:
        print("\nNo assets recorded yet.")
        return

    print(f"\n{farm.summary()}")
    for idx, asset in enumerate(farm.assets, start=1):
        print(f"{idx}. {asset.describe()}")