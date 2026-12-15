from models.farm import Farm
from models.care_task import CareTask
from log.logger import get_logger
from cli.validators import prompt_date, prompt_int, prompt_non_empty

logger = get_logger("shambasync.tasks")

DEFAULT_TASKS = [
    ("FMD Vaccination", "Livestock"),
    ("Deworming", "Livestock"),
    ("Drip Irrigation Check", "Crop"),
    ("Newcastle Vaccine", "Poultry"),
]


def assign_care_task(farm: Farm | None, save_fn) -> None:
    if not farm or not farm.assets:
        print("\nAdd an asset first before assigning tasks.")
        return

    print("\n--- Select Asset ---")
    for idx, asset in enumerate(farm.assets, start=1):
        print(f"{idx}. {asset.describe()}")
    asset_idx = prompt_int("Asset number: ", min_value=1) - 1
    if asset_idx >= len(farm.assets):
        print("Invalid asset selection.")
        return

    print("\n--- Select Care Task ---")
    for idx, (title, category) in enumerate(DEFAULT_TASKS, start=1):
        print(f"{idx}. {title} [{category}]")
    print(f"{len(DEFAULT_TASKS) + 1}. Custom Care Task")

    task_choice = prompt_int("Task number: ", min_value=1)
    if 1 <= task_choice <= len(DEFAULT_TASKS):
        title, category = DEFAULT_TASKS[task_choice - 1]
    elif task_choice == len(DEFAULT_TASKS) + 1:
        title = prompt_non_empty("Task Title: ")
        category = prompt_non_empty("Category (Livestock / Crop / Poultry): ")
    else:
        print("Invalid task selection.")
        return

    scheduled_date = prompt_date("Scheduled Date (YYYY-MM-DD): ")
    selected_asset = farm.assets[asset_idx]

    task = CareTask(title=title, category=category, scheduled_date=scheduled_date)
    selected_asset.assign_task(task)
    save_fn()
    logger.info("Assigned %s to %s", task.title, selected_asset.name)
    print(f"Assigned '{task.title}' to '{selected_asset.name}' (Date: {scheduled_date}).")


def view_assignments(farm: Farm | None) -> None:
    if not farm or not farm.assets:
        print("\nNo farm assets found.")
        return

    found = False
    print("\n--- Scheduled Care Tasks ---")
    for asset in farm.assets:
        for task in asset.care_tasks:
            found = True
            print(f"- {task.title} [{task.category}] -> {asset.name} ({asset.tag_code}) | Date: {task.scheduled_date} | Status: {task.status}")

    if not found:
        print("No care tasks assigned yet.")