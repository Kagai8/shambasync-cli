from models.farmer import Farmer
from models.farm import Farm
from models.livestock import Livestock
from models.crop_plot import CropPlot
from models.poultry import Poultry
from log.logger import get_logger
from cli.validators import prompt_choice, prompt_date, prompt_float, prompt_int, prompt_non_empty

logger = get_logger("shambasync.farm")


def create_farm(farmer: Farmer, save_fn) -> Farm:
    print("\n--- Create a Farm ---")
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
    farmer.add_farm(new_farm)
    save_fn()
    logger.info("Created farm %s for farmer %s", new_farm.farm_id, farmer.farmer_id)
    print(f"Farm '{farm_name}' ({new_farm.farm_id}) created!")
    return new_farm


def manage_farms(farmer: Farmer, active_farm: Farm | None, save_fn) -> Farm | None:
    if not farmer.farms:
        return create_farm(farmer, save_fn)

    print("\n--- My Farms ---")
    for idx, farm in enumerate(farmer.farms, start=1):
        marker = " [ACTIVE]" if active_farm and farm.farm_id == active_farm.farm_id else ""
        print(f"{idx}. {farm.summary()}{marker}")

    print("\nOptions: [C] Create another farm | [S] Switch active farm | [B] Back")
    action = prompt_choice("Choose (C/S/B): ", ["C", "S", "B"])

    if action == "C":
        return create_farm(farmer, save_fn)
    if action == "S":
        idx = prompt_int("Enter farm number to activate: ", min_value=1) - 1
        if idx < len(farmer.farms):
            chosen = farmer.farms[idx]
            print(f"Switched active farm to '{chosen.farm_title}'.")
            return chosen
        print("Invalid farm number.")
    return active_farm


def add_livestock(farm: Farm | None, save_fn) -> None:
    if not farm:
        print("Create a farm first (Option 1).")
        return

    print("\n--- Add Livestock ---")
    name = prompt_non_empty("Animal Name (e.g. Bella): ")
    tag_code = prompt_non_empty("Ear Tag Code (e.g. COW-001): ")
    species = prompt_non_empty("Species (e.g. Cattle, Goat): ")
    breed = prompt_non_empty("Breed (e.g. Friesian): ")
    weight_kg = prompt_float("Weight in kg (e.g. 420): ", min_value=0.1)

    animal = Livestock(farm.farm_id, name, tag_code, species, breed, weight_kg)
    farm.add_asset(animal)
    save_fn()
    logger.info("Added livestock %s to farm %s", animal.asset_id, farm.farm_id)
    print(f"Added {animal.describe()}")


def add_crop_plot(farm: Farm | None, save_fn) -> None:
    if not farm:
        print("Create a farm first (Option 1).")
        return

    print("\n--- Add Crop Plot ---")
    name = prompt_non_empty("Plot Name (e.g. North Field): ")
    tag_code = prompt_non_empty("Plot Code (e.g. PLT-001): ")
    crop_type = prompt_non_empty("Crop Type (e.g. Maize, Tea): ")
    acres = prompt_float("Acres Allocated: ", min_value=0.1)
    harvest_date = prompt_date("Expected Harvest Date (YYYY-MM-DD): ")

    plot = CropPlot(farm.farm_id, name, tag_code, crop_type, acres, harvest_date)
    farm.add_asset(plot)
    save_fn()
    logger.info("Added crop plot %s to farm %s", plot.asset_id, farm.farm_id)
    print(f"Added {plot.describe()}")


def add_poultry(farm: Farm | None, save_fn) -> None:
    if not farm:
        print("Create a farm first (Option 1).")
        return

    print("\n--- Add Poultry Flock ---")
    name = prompt_non_empty("Flock Name (e.g. Coop A Layers): ")
    tag_code = prompt_non_empty("Flock Tag Code (e.g. PLY-001): ")
    bird_type = prompt_non_empty("Bird Type (e.g. Layers, Broilers, Kienyeji): ")
    flock_count = prompt_int("Number of Birds: ", min_value=1)
    purpose = prompt_non_empty("Purpose (Eggs / Meat): ")

    flock = Poultry(farm.farm_id, name, tag_code, bird_type, flock_count, purpose)
    farm.add_asset(flock)
    save_fn()
    logger.info("Added poultry %s to farm %s", flock.asset_id, farm.farm_id)
    print(f"Added {flock.describe()}")


def view_assets(farm: Farm | None) -> None:
    if not farm or not farm.assets:
        print("\nNo assets recorded on this farm yet.")
        return

    print(f"\n{farm.summary()}")
    for idx, asset in enumerate(farm.assets, start=1):
        print(f"{idx}. {asset.describe()}")