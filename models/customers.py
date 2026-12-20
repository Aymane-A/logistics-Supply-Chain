from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional
import re 

class AddressType(Enum):
    BILLING = "billing"
    SHIPPING = "shipping"
    BOTH = "both"

@dataclass
class Address:
    address_id: int
    street: str
    city: str
    postal_code: str
    country: str
    address_type: AddressType = AddressType.BOTH
    is_default: bool = False

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        if self.address_id <= 0:
            raise ValueError("Address ID must be a positive.")

        for field_name in ("street", "city", "postal_code", "country"):
            if not getattr(self, field_name).strip():
                raise ValueError(f"{field_name} cannot be empty.")

    def update_address(self,
                   street: Optional[str] = None,
                   city: Optional[str] = None,
                   postal_code: Optional[str] = None,
                   country: Optional[str] = None) -> None:

        old_values = (
            self.street,
            self.city,
            self.postal_code,
            self.country
        )

        if street is not None:
            self.street = street
        if city is not None:
            self.city = city
        if postal_code is not None:
            self.postal_code = postal_code
        if country is not None:
            self.country = country

        try:
            self.validate()
        except ValueError:
            (
                self.street,
                self.city,
                self.postal_code,
                self.country
            ) = old_values
            raise

    def get_full_address(self) -> str:
        return (
            f"{self.street}, {self.city}, "
            f"{self.postal_code}, {self.country}"
        )

@dataclass
class Customer:
    customer_id: int
    first_name: str
    last_name: str
    email: str
    phone: str
    addresses: list[Address] = field(default_factory=list)
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        if self.customer_id <= 0:
            raise ValueError("Customer ID must be a positive.")

        if not self.first_name.strip() or not self.last_name.strip():
            raise ValueError("Customer name cannot be empty.")

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", self.email):
            raise ValueError("Invalid email address.")

        if not self.phone.strip():
            raise ValueError("Phone number cannot be empty.")

        address_ids = [address.address_id for address in self.addresses]
        if len(address_ids) != len(set(address_ids)):
            raise ValueError("Duplicate address IDs found in addresses.")

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def add_address(self, address: Address) -> None:
        if any(a.address_id == address.address_id for a in self.addresses):
            raise ValueError(f"Address already exists.")

        self.addresses.append(address)

    def remove_address(self, address_id: int) -> bool:
        for address in self.addresses:
            if address.address_id == address_id:
                self.addresses.remove(address)
                return True
        return False

    def update_contact(
            self,
            email: Optional[str] = None,
            phone: Optional[str] = None
    ) -> None:
        if email is not None:
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                raise ValueError("Invalid email address.")
            self.email = email

        if phone is not None:
            if not phone.strip():
                raise ValueError("Phone cannot be empty.")
            self.phone = phone

    def activate(self) -> None:
        self.is_active = True

    def deactivate(self) -> None:
        self.is_active = False

    def can_place_order(self) -> bool:
        return self.is_active 