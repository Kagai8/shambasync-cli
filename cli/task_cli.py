from models.farm import Farm
from models.care_task import CareTask
from log.logger import get_logger
from cli.validators import prompt_date, prompt_int

logger = get_logger("shambasync.tasks")


def assign_care_task(farm: Farm | None, care_tasks: list[CareTask], save_fn) -> None:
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
    for idx, task in enumerate(care_tasks, start=1):
        print(f"{idx}. {task.title} [{task.category}]")
    task_idx = prompt_int("Task number: ", min_value=1) - 1
    if task_idx >= len(care_tasks):
        print("Invalid task selection.")
        return

    scheduled_date = prompt_date("Scheduled Date (YYYY-MM-DD): ")
    selected_asset = farm.assets[asset_idx]
    selected_task = care_tasks[task_idx]

    selected_asset.assign_task(selected_task, scheduled_date)
    save_fn()
    logger.info("Assigned %s to %s", selected_task.title, selected_asset.name)
    print(f"Assigned '{selected_task.title}' to '{selected_asset.name}' (Date: {scheduled_date}).")


def view_assignments(farm: Farm | None, care_tasks: list[CareTask]) -> None:
    if not farm or not farm.assets:
        print("\nNo farm assets found.")
        return

    task_titles = {t.task_id: t.title for t in care_tasks}
    found = False

    print("\n--- Scheduled Care Tasks ---")
    for asset in farm.assets:
        for asn in asset.assignments:
            found = True
            title = task_titles.get(asn.task_id, "Unknown Task")
            print(f"- {title} -> {asset.name} [{asset.tag_code}] | Date: {asn.scheduled_date} | Status: {asn.status}")

    if not found:
        print("No care tasks assigned yet.")