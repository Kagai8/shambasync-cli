from models.farmer import Farmer
from cli.validators import prompt_choice
from cli.auth_cli import register_farmer, login_farmer
from cli.farm_cli import manage_farms, add_livestock, add_crop_plot, add_poultry, view_assets
from cli.task_cli import assign_care_task, view_assignments


def run_dashboard(farmer: Farmer, save_fn) -> None:
    active_farm = farmer.farms[0] if farmer.farms else None

    while True:
        farm_label = active_farm.farm_title if active_farm else "None yet"
        print(f"\n=== Welcome, {farmer.full_name} (Active Farm: {farm_label}) ===")
        print("1. My Farms (View / Create / Switch)")
        print("2. Add Livestock")
        print("3. Add Crop Plot")
        print("4. Add Poultry")
        print("5. View Farm Assets & Summary")
        print("6. Assign Care Task to Asset")
        print("7. View Scheduled Care Tasks")
        print("8. Logout")
        choice = prompt_choice("Choose (1-8): ", ["1", "2", "3", "4", "5", "6", "7", "8"])

        if choice == "1":
            active_farm = manage_farms(farmer, active_farm, save_fn)
        elif choice == "2":
            add_livestock(active_farm, save_fn)
        elif choice == "3":
            add_crop_plot(active_farm, save_fn)
        elif choice == "4":
            add_poultry(active_farm, save_fn)
        elif choice == "5":
            view_assets(active_farm)
        elif choice == "6":
            assign_care_task(active_farm, save_fn)
        elif choice == "7":
            view_assignments(active_farm)
        elif choice == "8":
            print("Logged out.")
            break


def main() -> None:
    farmers = Farmer.load_all()

    def save_fn():
        Farmer.save_all(farmers)

    while True:
        print("\n=== SHAMBASYNC CLI ===")
        print("1. Register Farmer")
        print("2. Login")
        print("3. Exit")
        choice = prompt_choice("Choose (1-3): ", ["1", "2", "3"])

        if choice == "1":
            register_farmer(farmers, save_fn)
        elif choice == "2":
            farmer = login_farmer(farmers)
            if farmer:
                run_dashboard(farmer, save_fn)
        elif choice == "3":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()