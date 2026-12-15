from database.db_handler import DatabaseHandler
from cli.validators import prompt_choice
from cli.auth_cli import register_farmer, login_farmer
from cli.farm_cli import get_active_farm, manage_farm, add_livestock, add_crop_plot, add_poultry, view_assets
from cli.task_cli import assign_care_task, view_assignments


def run_dashboard(farmer, care_tasks, save_fn) -> None:
    while True:
        farm = get_active_farm(farmer)
        print(f"\n=== Welcome, {farmer.full_name} ===")
        print("1. Create / View My Farm")
        print("2. Add Livestock")
        print("3. Add Crop Plot")
        print("4. Add Poultry")
        print("5. View Farm Assets & Summary")
        print("6. Assign Care Task to Asset")
        print("7. View Scheduled Care Tasks")
        print("8. Logout")
        choice = prompt_choice("Choose (1-8): ", ["1", "2", "3", "4", "5", "6", "7", "8"])

        if choice == "1":
            manage_farm(farmer, save_fn)
        elif choice == "2":
            add_livestock(farm, save_fn)
        elif choice == "3":
            add_crop_plot(farm, save_fn)
        elif choice == "4":
            add_poultry(farm, save_fn)
        elif choice == "5":
            view_assets(farm)
        elif choice == "6":
            assign_care_task(farm, care_tasks, save_fn)
        elif choice == "7":
            view_assignments(farm, care_tasks)
        elif choice == "8":
            print("Logged out.")
            break


def main() -> None:
    db = DatabaseHandler()
    data = db.load_all()

    def save_fn():
        db.save_all(data["farmers"], data["care_tasks"])

    while True:
        print("\n=== SHAMBASYNC CLI ===")
        print("1. Register Farmer")
        print("2. Login")
        print("3. Exit")
        choice = prompt_choice("Choose (1-3): ", ["1", "2", "3"])

        if choice == "1":
            register_farmer(data["farmers"], save_fn)
        elif choice == "2":
            farmer = login_farmer(data["farmers"])
            if farmer:
                run_dashboard(farmer, data["care_tasks"], save_fn)
        elif choice == "3":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()