from models.farmer import Farmer
from log.logger import get_logger
from cli.validators import prompt_email, prompt_non_empty, prompt_phone

logger = get_logger("shambasync.auth")


def prompt_password(prompt: str = "Password (min 6 chars): ") -> str:
    while True:
        pwd = input(prompt).strip()
        if len(pwd) >= 6:
            return pwd
        print("Password must be at least 6 characters long.")


def register_farmer(farmers: list[Farmer], save_fn) -> Farmer:
    """Prompt for farmer details, create a Farmer object, and save."""
    print("\n--- Register Farmer ---")
    full_name = prompt_non_empty("Full Name: ")
    email = prompt_email("Email: ")
    phone = prompt_phone("Phone (e.g. 0712345678): ")
    password = prompt_password()

    farmer = Farmer(full_name=full_name, email=email, phone=phone, password=password)
    farmers.append(farmer)
    save_fn()
    logger.info("Registered farmer %s (%s)", farmer.full_name, farmer.farmer_id)
    print(f"Registered! Your ID is {farmer.farmer_id}")
    return farmer


def login_farmer(farmers: list[Farmer]) -> Farmer | None:
    """Authenticate a registered farmer by email and password."""
    email = prompt_email("\nEnter your registered email: ")
    password = input("Password: ").strip()
    for farmer in farmers:
        if farmer.email == email and farmer.verify_password(password):
            logger.info("Farmer %s logged in", farmer.farmer_id)
            return farmer
    print("Invalid email or password.")
    return None