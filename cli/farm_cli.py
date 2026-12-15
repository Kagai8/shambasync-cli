from models.farmer import Farmer
from models.farm import Farm
from models.livestock import Livestock
from models.crop_plot import CropPlot
from log.logger import get_logger
from cli.validators import prompt_date, prompt_float, prompt_non_empty

logger = get_logger("shambasync.farm")


def get_farmer_farm(farmer: Farmer, farms: list[Farm]) -> Farm | None:
    """Return the farm owned by the logged-in farmer, or None."""
    for farm in farms:
        if farm.farmer_id == farmer.farmer_id:
            return farm
    return None


def manage_farm(farmer: Farmer, farms: list[Farm], save_fn) -> Farm:
    """Display existing farm summary or create a new farm for the farmer."""
    existing = get_farmer_farm(farmer, farms)
    if existing:
        print(f"\n{existing.summary()}")
        return existing

    print("\n--- Create Your Farm ---")
    farm_name = prompt_non_empty("Farm Name: ")
    country = prompt_non_empty("Country (e.g. Kenya): ")
    county = prompt_non_empty("County: ")
    total_acres = prompt_float("Total Acreage: ", min_value=0.1)
    water_source = prompt_non_empty("Water Source (e.g. Borehole, River, Rain-fed): ")

    new_farm = Farm(
        farmer_id=farmer.farmer_id,
        farm_name=farm_name,
        owner_name=farmer.full_name,
        country=country,
        county=county,
        total_acres=total_acres,
        water_source=water_source,
    )
    farms.append(new_farm)
    save_fn()
    logger.info("Created farm %s for farmer %s", new_farm.farm_id, farmer.farmer_id)
    print(f"Farm '{farm_name}' ({new_farm.farm_id}) created!")
    return new_farm


def add_livestock(farm: Farm | None, assets: list, save_fn) -> None:
    """Create a Livestock asset and attach it to the farm."""
    if not farm:
        print("Create your farm first (Option 1).")
        return

    print("\n--- Add Livestock ---")
    name = prompt_non_empty("Animal Name (e.g. Bella): ")
    tag_code = prompt_non_empty("Ear Tag Code (e.g. COW-001): ")
    species = prompt_non_empty("Species (e.g. Cattle, Goat): ")
    breed = prompt_non_empty("Breed (e.g. Friesian): ")
    weight_kg = prompt_float("Weight in kg (e.g. 420): ", min_value=0.1)

    animal = Livestock(
        farm_id=farm.farm_id,
        name=name,
        tag_code=tag_code,
        species=species,
        breed=breed,
        weight_kg=weight_kg,
    )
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
    tag_code = prompt_non_empty("Plot Code (e.g. PLT-001): ")
    crop_type = prompt_non_empty("Crop Type (e.g. Maize, Tea): ")
    acres = prompt_float("Acres Allocated: ", min_value=0.1)
    harvest_date = prompt_date("Expected Harvest Date (YYYY-MM-DD): ")

    plot = CropPlot(
        farm_id=farm.farm_id,
        name=name,
        tag_code=tag_code,
        crop_type=crop_type,
        acres_allocated=acres,
        expected_harvest_date=harvest_date,
    )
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