
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class MovementType(Enum):
    IN = "IN"
    OUT = "OUT"
    TRANSFER = "TRANSFER"
    ADJUSTMENT = "ADJUSTMENT"


class ReservationStatus(Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"
    EXPIRED = "EXPIRED"
    RELEASED = "RELEASED"


@dataclass
class Inventory:
    id: int
    product_id: int
    storage_location_id: int
    quantity: int
    reserved_quantity: int
    minimum_quantity: int
    last_updated: datetime = field(default_factory=datetime.now)

    def get_available_quantity(self) -> int:
        return self.quantity - self.reserved_quantity

    def add_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("La quantité doit être positive.")

        self.quantity += quantity
        self.last_updated = datetime.now()

    def remove_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("La quantité doit être positive.")

        if quantity > self.get_available_quantity():
            raise ValueError("Stock disponible insuffisant.")

        self.quantity -= quantity
        self.last_updated = datetime.now()

    def is_below_minimum(self) -> bool:
        return self.quantity < self.minimum_quantity

    def reserve_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("La quantité doit être positive.")

        if quantity > self.get_available_quantity():
            raise ValueError("Stock disponible insuffisant.")

        self.reserved_quantity += quantity
        self.last_updated = datetime.now()

    def release_reserved_stock(self, quantity: int) -> None:
        if quantity <= 0 or quantity > self.reserved_quantity:
            raise ValueError("Quantité réservée invalide.")

        self.reserved_quantity -= quantity
        self.last_updated = datetime.now()


@dataclass
class StockMovement:
    id: int
    product_id: int
    movement_type: MovementType
    quantity: int
    movement_date: datetime = field(default_factory=datetime.now)
    description: str = ""
    source_location_id: int = None
    destination_location_id: int = None
    purchase_order_line_id: int = None

    def execute(self, source_inventory=None, destination_inventory=None) -> None:
        if self.quantity <= 0:
            raise ValueError("La quantité doit être positive.")

        if self.movement_type == MovementType.IN:
            if destination_inventory is None:
                raise ValueError("Emplacement de destination obligatoire.")

            destination_inventory.add_stock(self.quantity)

        elif self.movement_type == MovementType.OUT:
            if source_inventory is None:
                raise ValueError("Emplacement source obligatoire.")

            source_inventory.remove_stock(self.quantity)

        elif self.movement_type == MovementType.TRANSFER:
            if source_inventory is None or destination_inventory is None:
                raise ValueError("Les deux emplacements sont obligatoires.")

            source_inventory.remove_stock(self.quantity)
            destination_inventory.add_stock(self.quantity)

        elif self.movement_type == MovementType.ADJUSTMENT:
            if destination_inventory is None:
                raise ValueError("Inventaire obligatoire pour l'ajustement.")

            destination_inventory.add_stock(self.quantity)

    def cancel(self) -> None:
        raise NotImplementedError(
            "L'annulation doit être effectuée par un mouvement inverse."
        )


@dataclass
class StockReservation:
    id: int
    inventory_id: int
    sales_order_id: int
    quantity: int
    reservation_date: datetime = field(default_factory=datetime.now)
    expiration_date: datetime = None
    status: ReservationStatus = ReservationStatus.PENDING

    def confirm(self, inventory: Inventory) -> None:
        if self.status != ReservationStatus.PENDING:
            raise ValueError("Cette réservation ne peut pas être confirmée.")

        if inventory.id != self.inventory_id:
            raise ValueError("Inventaire incorrect.")

        inventory.reserve_stock(self.quantity)
        self.status = ReservationStatus.CONFIRMED

    def cancel(self, inventory: Inventory) -> None:
        if self.status == ReservationStatus.CONFIRMED:
            inventory.release_reserved_stock(self.quantity)

        if self.status not in (
            ReservationStatus.PENDING,
            ReservationStatus.CONFIRMED
        ):
            raise ValueError("Cette réservation ne peut pas être annulée.")

        self.status = ReservationStatus.CANCELLED

    def release(self, inventory: Inventory) -> None:
        if self.status != ReservationStatus.CONFIRMED:
            raise ValueError("La réservation n'est pas confirmée.")

        inventory.release_reserved_stock(self.quantity)
        self.status = ReservationStatus.RELEASED
