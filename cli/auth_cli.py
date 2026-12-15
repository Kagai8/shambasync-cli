import uuid
from models.farmer import Farmer
from log.logger import get_logger
from cli.validators import prompt_email, prompt_non_empty, prompt_phone

logger = get_logger("shambasync.auth")


def register_farmer(farmers: list[Farmer], save_fn) -> Farmer:
    """Prompt for farmer details, create a Farmer object, and save."""
    print("\n--- Register Farmer ---")
    name = prompt_non_empty("Full Name: ")
    email = prompt_email("Email: ")
    phone = prompt_phone("Phone (e.g. +254712345678): ")

    farmer = Farmer(f"FRM-{uuid.uuid4().hex[:6].upper()}", name, email, phone)
    farmers.append(farmer)
    save_fn()
    logger.info("Registered farmer %s (%s)", farmer.name, farmer.farmer_id)
    print(f"Registered! Your ID is {farmer.farmer_id}")
    return farmer


def login_farmer(farmers: list[Farmer]) -> Farmer | None:
    """Look up a registered farmer by email."""
    email = prompt_email("\nEnter your registered email: ")
    for farmer in farmers:
        if farmer.email == email:
            logger.info("Farmer %s logged in", farmer.farmer_id)
            return farmer
    print("No farmer found with that email.")
    return None