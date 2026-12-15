import re
from datetime import datetime

EMAIL_REGEX = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")
PHONE_REGEX = re.compile(r"^\+?\d{10,15}$")


def prompt_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")


def prompt_choice(prompt: str, valid_choices: list[str]) -> str:
    while True:
        value = input(prompt).strip()
        if value in valid_choices:
            return value
        print(f"Please choose one of: {', '.join(valid_choices)}")


def prompt_email(prompt: str) -> str:
    while True:
        value = input(prompt).strip().lower()
        if EMAIL_REGEX.match(value):
            return value
        print("Invalid email format (e.g. name@example.com).")


def prompt_phone(prompt: str) -> str:
    while True:
        value = input(prompt).strip().replace(" ", "")
        if PHONE_REGEX.match(value):
            return value
        print("Invalid phone number (use 10-15 digits, e.g. +254712345678).")


def prompt_int(prompt: str, min_value: int = 1) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            num = int(raw)
            if num >= min_value:
                return num
            print(f"Enter a whole number >= {min_value}.")
        except ValueError:
            print("Please enter a valid whole number.")


def prompt_float(prompt: str, min_value: float = 0.0) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            num = float(raw)
            if num >= min_value:
                return num
            print(f"Enter a number >= {min_value}.")
        except ValueError:
            print("Please enter a valid number.")


def prompt_date(prompt: str) -> str:
    while True:
        raw = input(prompt).strip()
        try:
            datetime.strptime(raw, "%Y-%m-%d")
            return raw
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD (e.g. 2026-12-15).")