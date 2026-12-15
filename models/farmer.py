import uuid


class Farmer:
    """1:N Parent -> owns many Farm objects in self.farms."""

    def __init__(self, full_name: str, email: str, phone: str, password: str, farmer_id: str | None = None):
        self.farmer_id = farmer_id or f"FRM-{uuid.uuid4().hex[:6].upper()}"
        self.full_name = full_name
        self.email = email
        self.phone = phone
        self.password = password
        self.farms: list = []  # <-- 1:N list (One Farmer -> Many Farms)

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

    def add_farm(self, farm) -> None:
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
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Farmer":
        return cls(
            farmer_id=data["farmer_id"],
            full_name=data["full_name"],
            email=data["email"],
            phone=data.get("phone", ""),
            password=data["password"],
        )

    def __repr__(self) -> str:
        return f"Farmer(id={self.farmer_id!r}, name={self.full_name!r}, farms={len(self.farms)})"