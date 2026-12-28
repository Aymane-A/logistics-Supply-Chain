
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from enum import Enum
from typing import List


class PurchaseOrderStatus(Enum):
    DRAFT = "DRAFT"
    CONFIRMED = "CONFIRMED"
    PARTIALLY_RECEIVED = "PARTIALLY_RECEIVED"
    RECEIVED = "RECEIVED"
    CANCELLED = "CANCELLED"


@dataclass
class PurchaseOrderLine:
    id: int
    product_id: int
    quantity: int
    unit_price: Decimal
    received_quantity: int = 0

    def calculate_subtotal(self) -> Decimal:
        return self.unit_price * self.quantity

    def get_remaining_quantity(self) -> int:
        return self.quantity - self.received_quantity

    def register_receipt(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("La quantité doit être positive.")

        if quantity > self.get_remaining_quantity():
            raise ValueError("La quantité reçue dépasse la quantité commandée.")

        self.received_quantity += quantity


@dataclass
class PurchaseOrder:
    id: int
    supplier_id: int
    warehouse_id: int
    order_date: date
    expected_delivery_date: date
    lines: List[PurchaseOrderLine] = field(default_factory=list)
    status: PurchaseOrderStatus = PurchaseOrderStatus.DRAFT
    total_amount: Decimal = Decimal("0.00")

    def add_line(self, line: PurchaseOrderLine) -> None:
        if self.status != PurchaseOrderStatus.DRAFT:
            raise ValueError("Impossible de modifier une commande confirmée.")

        self.lines.append(line)
        self.calculate_total()

    def remove_line(self, line_id: int) -> None:
        if self.status != PurchaseOrderStatus.DRAFT:
            raise ValueError("Impossible de modifier une commande confirmée.")

        self.lines = [
            line for line in self.lines
            if line.id != line_id
        ]

        self.calculate_total()

    def calculate_total(self) -> Decimal:
        self.total_amount = sum(
            (line.calculate_subtotal() for line in self.lines),
            Decimal("0.00")
        )

        return self.total_amount

    def confirm(self) -> None:
        if not self.lines:
            raise ValueError("La commande doit contenir au moins une ligne.")

        if self.status != PurchaseOrderStatus.DRAFT:
            raise ValueError("Cette commande ne peut pas être confirmée.")

        self.calculate_total()
        self.status = PurchaseOrderStatus.CONFIRMED

    def cancel(self) -> None:
        if self.status in (
            PurchaseOrderStatus.RECEIVED,
            PurchaseOrderStatus.CANCELLED
        ):
            raise ValueError("Cette commande ne peut pas être annulée.")

        self.status = PurchaseOrderStatus.CANCELLED

    def update_status(self) -> None:
        if not self.lines:
            return

        total_ordered = sum(line.quantity for line in self.lines)
        total_received = sum(line.received_quantity for line in self.lines)

        if total_received == 0:
            self.status = PurchaseOrderStatus.CONFIRMED

        elif total_received < total_ordered:
            self.status = PurchaseOrderStatus.PARTIALLY_RECEIVED

        else:
            self.status = PurchaseOrderStatus.RECEIVED
