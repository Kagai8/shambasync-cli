import re


def prompt_non_empty(prompt_text: str, allow_default: str | None = None) -> str:
    """Prompt until a non-empty string is entered."""
    while True:
        suffix = f" [{allow_default}]" if allow_default else ""
        value = input(f"{prompt_text}{suffix}: ").strip()
        if not value and allow_default is not None:
            return allow_default
        if value:
            return value
        print("  ! This field is required. Please try again.")


def prompt_email(prompt_text: str = "Email address") -> str:
    """Validate email format using regex."""
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    while True:
        email = input(f"{prompt_text}: ").strip().lower()
        if re.match(pattern, email):
            return email
        print("  ! Invalid email format (example: farmer@shamba.co.ke).")


def prompt_phone(prompt_text: str = "Phone number", allow_default: str | None = None) -> str:
    """Validate phone number (7 to 15 digits)."""
    pattern = r"^\+?\d{7,15}$"
    while True:
        suffix = f" [{allow_default}]" if allow_default else ""
        raw = input(f"{prompt_text}{suffix}: ").strip().replace(" ", "")
        if not raw and allow_default is not None:
            return allow_default
        if re.match(pattern, raw):
            return raw
        print("  ! Enter a valid phone number (7-15 digits, e.g. 0722678456).")


def prompt_positive_float(prompt_text: str, allow_zero: bool = False) -> float:
    """Prompt until a valid positive number is entered."""
    while True:
        raw = input(f"{prompt_text}: ").strip()
        try:
            value = float(raw)
            if (allow_zero and value >= 0) or (not allow_zero and value > 0):
                return value
            print("  ! Number must be greater than 0." if not allow_zero else "  ! Number cannot be negative.")
        except ValueError:
            print("  ! Please enter a valid numeric value.")


def prompt_yes_no(prompt_text: str) -> bool:
    """Prompt for a Yes/No confirmation."""
    while True:
        choice = input(f"{prompt_text} (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("  ! Please enter 'y' or 'n'.")


def prompt_date(prompt_text: str, allow_default: str | None = None) -> str:
    """Validate YYYY-MM-DD date format."""
    pattern = r"^\d{4}-\d{2}-\d{2}$"
    while True:
        suffix = f" [{allow_default}]" if allow_default else ""
        value = input(f"{prompt_text} (YYYY-MM-DD){suffix}: ").strip()
        if not value and allow_default is not None:
            return allow_default
        if re.match(pattern, value):
            return value
        print("  ! Use YYYY-MM-DD format (example: 2026-08-15).")