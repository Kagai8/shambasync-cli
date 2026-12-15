from database.db_handler import DatabaseHandler
from cli.validators import prompt_choice
from cli.auth_cli import login_farmer, register_farmer
from cli.farm_cli import (
    add_crop_plot,
    add_livestock,
    get_farmer_farm,
    manage_farm,
    view_assets,
)
from cli.task_cli import assign_care_task, view_assignments


def run_dashboard(farmer, data: dict, save_fn) -> None:
    """Display the logged-in farmer's menu loop."""
    while True:
        farm = get_farmer_farm(farmer, data["farms"])
        print(f"\n=== Welcome, {farmer.full_name} ===")
        print("1. Create / View My Farm")
        print("2. Add Livestock")
        print("3. Add Crop Plot")
        print("4. View Farm Assets & Summary")
        print("5. Assign Care Task to Asset")
        print("6. View Scheduled Care Tasks")
        print("7. Logout")
        choice = prompt_choice("Choose (1-7): ", ["1", "2", "3", "4", "5", "6", "7"])

        if choice == "1":
            manage_farm(farmer, data["farms"], save_fn)
        elif choice == "2":
            add_livestock(farm, data["assets"], save_fn)
        elif choice == "3":
            add_crop_plot(farm, data["assets"], save_fn)
        elif choice == "4":
            view_assets(farm)
        elif choice == "5":
            assign_care_task(farm, data["care_tasks"], data["assignments"], save_fn)
        elif choice == "6":
            view_assignments(farm, data["care_tasks"], data["assignments"])
        elif choice == "7":
            break


def main() -> None:
    db = DatabaseHandler()
    data = db.load_all()

    def save_fn() -> None:
        db.save_all(
            data["farmers"],
            data["farms"],
            data["assets"],
            data["care_tasks"],
            data["assignments"],
        )

    while True:
        print("\n=== SHAMBASYNC CLI ===")
        print("1. Register( Farmer/Owner)")
        print("2. Login")
        print("3. Exit")
        choice = prompt_choice("Choose (1-3): ", ["1", "2", "3"])

        if choice == "1":
            register_farmer(data["farmers"], save_fn)
        elif choice == "2":
            farmer = login_farmer(data["farmers"])
            if farmer:
                run_dashboard(farmer, data, save_fn)
        elif choice == "3":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()