"""Supplier and supplier contact models."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SupplierContact:
    first_name: str
    last_name: str
    email: str
    phone: str = ""
    job_title: str = ""

    def __post_init__(self) -> None:
        self.first_name = self.first_name.strip()
        self.last_name = self.last_name.strip()
        self.email = self.email.strip().lower()
        if not self.first_name or not self.last_name:
            raise ValueError("Contact first and last names cannot be empty")
        if "@" not in self.email:
            raise ValueError("A valid contact email address is required")

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


@dataclass
class Supplier:
    name: str
    email: str = ""
    phone: str = ""
    address: str = ""
    contacts: list[SupplierContact] = field(default_factory=list)
    is_active: bool = True

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        self.email = self.email.strip().lower()
        if not self.name:
            raise ValueError("Supplier name cannot be empty")
        if self.email and "@" not in self.email:
            raise ValueError("A valid supplier email address is required")

    def add_contact(self, contact: SupplierContact) -> None:
        if contact not in self.contacts:
            self.contacts.append(contact)

    def remove_contact(self, contact: SupplierContact) -> None:
        if contact in self.contacts:
            self.contacts.remove(contact)

    def deactivate(self) -> None:
        self.is_active = False

    def activate(self) -> None:
        self.is_active = True
