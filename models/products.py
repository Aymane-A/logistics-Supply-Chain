"""Product and category models."""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class Category:
    name: str
    description: str = ""
    parent: Category | None = None

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        if not self.name:
            raise ValueError("Category name cannot be empty")
        if self.parent is self:
            raise ValueError("A category cannot be its own parent")


@dataclass
class Product:
    sku: str
    name: str
    price: Decimal | float | int
    category: Category
    description: str = ""
    unit: str = "unit"
    is_active: bool = True

    def __post_init__(self) -> None:
        self.sku = self.sku.strip().upper()
        self.name = self.name.strip()
        self.unit = self.unit.strip() or "unit"
        self.price = Decimal(str(self.price))
        if not self.sku:
            raise ValueError("Product SKU cannot be empty")
        if not self.name:
            raise ValueError("Product name cannot be empty")
        if self.price < 0:
            raise ValueError("Product price cannot be negative")

    @property
    def label(self) -> str:
        """Readable product label calculated from the product attributes."""

        return f"{self.sku} - {self.name}"

    def update_price(self, price: Decimal | float | int) -> None:
        new_price = Decimal(str(price))
        if new_price < 0:
            raise ValueError("Product price cannot be negative")
        self.price = new_price

    def deactivate(self) -> None:
        self.is_active = False

    def activate(self) -> None:
        self.is_active = True
