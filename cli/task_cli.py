from models.farm import Farm
from models.care_task import CareTask
from models.asset_task_assignment import AssetTaskAssignment
from log.logger import get_logger
from cli.validators import prompt_date, prompt_int

logger = get_logger("shambasync.tasks")


def assign_care_task(
    farm: Farm | None,
    care_tasks: list[CareTask],
    assignments: list[AssetTaskAssignment],
    save_fn,
) -> None:
    """Link a CareTask to a selected FarmAsset via AssetTaskAssignment."""
    if not farm or not farm.assets:
        print("\nAdd an asset first before assigning tasks.")
        return

    print("\n--- Select Asset ---")
    for idx, asset in enumerate(farm.assets, start=1):
        print(f"{idx}. {asset.name} [{asset.tag_code}] ({asset.ASSET_TYPE})")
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

    assignment = AssetTaskAssignment(
        asset_id=selected_asset.asset_id,
        task_id=selected_task.task_id,
        scheduled_date=scheduled_date,
    )
    assignments.append(assignment)
    save_fn()
    logger.info("Assigned %s to %s", selected_task.title, selected_asset.name)
    print(f"Assigned '{selected_task.title}' to '{selected_asset.name}' (Date: {scheduled_date}).")


def view_assignments(
    farm: Farm | None,
    care_tasks: list[CareTask],
    assignments: list[AssetTaskAssignment],
) -> None:
    """Display all care task assignments for the farmer's assets."""
    if not farm or not farm.assets:
        print("\nNo farm assets found.")
        return

    asset_map = {a.asset_id: a.name for a in farm.assets}
    task_map = {t.task_id: t.title for t in care_tasks}
    farm_assignments = [a for a in assignments if a.asset_id in asset_map]

    if not farm_assignments:
        print("\nNo care tasks assigned yet.")
        return

    print("\n--- Scheduled Care Tasks ---")
    for idx, asn in enumerate(farm_assignments, start=1):
        asset_name = asset_map.get(asn.asset_id, "Unknown")
        task_title = task_map.get(asn.task_id, "Unknown")
        print(f"{idx}. {task_title} -> {asset_name} | Date: {asn.scheduled_date} | Status: {asn.status}")