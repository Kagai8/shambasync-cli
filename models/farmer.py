import json
import uuid
from pathlib import Path
from models.farm import Farm


class Farmer:
    """1:N Parent -> owns many Farm objects in self.farms and handles JSON storage."""

    def __init__(self, full_name: str, email: str, phone: str, password: str, farmer_id: str | None = None):
        self.farmer_id = farmer_id or f"FRM-{uuid.uuid4().hex[:6].upper()}"
        self.full_name = full_name
        self.email = email
        self.phone = phone
        self.password = password
        self.farms: list[Farm] = []  # <-- 1:N list (One Farmer -> Many Farms)

    @property
    def full_name(self) -> str:
        return self._full_name

    @full_name.setter
    def full_name(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Full name cannot be empty.")
        self._full_name = cleaned

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        cleaned = value.strip().lower()
        if "@" not in cleaned or "." not in cleaned:
            raise ValueError("Please enter a valid email address.")
        self._email = cleaned

    @property
    def password(self) -> str:
        return self._password

    @password.setter
    def password(self, value: str) -> None:
        if len(value) < 6:
            raise ValueError("Password must be at least 6 characters long.")
        self._password = value

    def verify_password(self, candidate: str) -> bool:
        return self._password == candidate

    def add_farm(self, farm: Farm) -> None:
        """Attach a Farm to this Farmer (1:N)."""
        farm.farmer_id = self.farmer_id
        if farm not in self.farms:
            self.farms.append(farm)

    def to_dict(self) -> dict:
        return {
            "farmer_id": self.farmer_id,
            "full_name": self.full_name,
            "email": self.email,
            "phone": self.phone.strip(),
            "password": self._password,
            "farms": [f.to_dict() for f in self.farms],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Farmer":
        farmer = cls(
            farmer_id=data["farmer_id"],
            full_name=data["full_name"],
            email=data["email"],
            phone=data.get("phone", ""),
            password=data["password"],
        )
        for f_data in data.get("farms", []):
            farmer.add_farm(Farm.from_dict(f_data))
        return farmer

    @classmethod
    def save_all(cls, farmers: list["Farmer"], filepath: str = "database/db.json") -> None:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps([f.to_dict() for f in farmers], indent=2))

    @classmethod
    def load_all(cls, filepath: str = "database/db.json") -> list["Farmer"]:
        path = Path(filepath)
        if not path.exists():
            return []
        raw = json.loads(path.read_text())
        if isinstance(raw, list):
            return [cls.from_dict(item) for item in raw]
        return []