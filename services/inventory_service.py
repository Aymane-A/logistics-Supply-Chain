
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

from models.inventory import (
    Inventory,
    StockMovement,
    StockReservation,
    MovementType,
    ReservationStatus,
)


class InventoryService:
    def __init__(self, data_file=None):
        self.inventories: Dict[int, Inventory] = {}
        self.movements: List[StockMovement] = []
        self.reservations: Dict[int, StockReservation] = {}

        self._next_movement_id = 1
        self._next_reservation_id = 1

        self.data_file = Path(data_file) if data_file else None

        if self.data_file:
            self.data_file.parent.mkdir(parents=True, exist_ok=True)
            self.load_data()

    # JSON PERSISTENCE
    def _save_data(self) -> None:
        if self.data_file is None:
            return

        data = {
            "inventories": [
                {
                    "id": item.id,
                    "product_id": item.product_id,
                    "storage_location_id": item.storage_location_id,
                    "quantity": item.quantity,
                    "reserved_quantity": item.reserved_quantity,
                    "minimum_quantity": item.minimum_quantity,
                    "last_updated": item.last_updated.isoformat(),
                }
                for item in self.inventories.values()
            ],
            "movements": [
                {
                    "id": item.id,
                    "product_id": item.product_id,
                    "movement_type": item.movement_type.value,
                    "quantity": item.quantity,
                    "movement_date": item.movement_date.isoformat(),
                    "description": item.description,
                    "source_location_id": item.source_location_id,
                    "destination_location_id": item.destination_location_id,
                    "purchase_order_line_id": item.purchase_order_line_id,
                }
                for item in self.movements
            ],
            "reservations": [
                {
                    "id": item.id,
                    "inventory_id": item.inventory_id,
                    "sales_order_id": item.sales_order_id,
                    "quantity": item.quantity,
                    "reservation_date": item.reservation_date.isoformat(),
                    "expiration_date": (
                        item.expiration_date.isoformat()
                        if item.expiration_date else None
                    ),
                    "status": item.status.value,
                }
                for item in self.reservations.values()
            ],
            "next_movement_id": self._next_movement_id,
            "next_reservation_id": self._next_reservation_id,
        }

        temp_file = self.data_file.with_suffix(".tmp")

        temp_file.write_text(
            json.dumps(data, indent=4),
            encoding="utf-8",
        )

        temp_file.replace(self.data_file)

    def load_data(self) -> None:
        if self.data_file is None or not self.data_file.exists():
            return

        data = json.loads(
            self.data_file.read_text(encoding="utf-8")
        )

        for item in data.get("inventories", []):
            inventory = Inventory(
                id=item["id"],
                product_id=item["product_id"],
                storage_location_id=item["storage_location_id"],
                quantity=item["quantity"],
                reserved_quantity=item["reserved_quantity"],
                minimum_quantity=item["minimum_quantity"],
                last_updated=datetime.fromisoformat(
                    item["last_updated"]
                ),
            )

            self.inventories[inventory.id] = inventory

        for item in data.get("movements", []):
            movement = StockMovement(
                id=item["id"],
                product_id=item["product_id"],
                movement_type=MovementType(item["movement_type"]),
                quantity=item["quantity"],
                movement_date=datetime.fromisoformat(
                    item["movement_date"]
                ),
                description=item["description"],
                source_location_id=item["source_location_id"],
                destination_location_id=item["destination_location_id"],
                purchase_order_line_id=item["purchase_order_line_id"],
            )

            self.movements.append(movement)

        for item in data.get("reservations", []):
            reservation = StockReservation(
                id=item["id"],
                inventory_id=item["inventory_id"],
                sales_order_id=item["sales_order_id"],
                quantity=item["quantity"],
                reservation_date=datetime.fromisoformat(
                    item["reservation_date"]
                ),
                expiration_date=(
                    datetime.fromisoformat(item["expiration_date"])
                    if item["expiration_date"] else None
                ),
                status=ReservationStatus(item["status"]),
            )

            self.reservations[reservation.id] = reservation

        self._next_movement_id = data.get(
            "next_movement_id",
            max((m.id for m in self.movements), default=0) + 1,
        )

        self._next_reservation_id = data.get(
            "next_reservation_id",
            max(self.reservations, default=0) + 1,
        )

    # INVENTORY MANAGEMENT
    def add_inventory(self, inventory: Inventory) -> None:
        if inventory.id in self.inventories:
            raise ValueError("Cet inventaire existe déjà.")

        if inventory.quantity < 0:
            raise ValueError("La quantité ne peut pas être négative.")

        if inventory.reserved_quantity < 0:
            raise ValueError("La quantité réservée est invalide.")

        if inventory.reserved_quantity > inventory.quantity:
            raise ValueError("La quantité réservée dépasse le stock.")

        if inventory.minimum_quantity < 0:
            raise ValueError("Le stock minimum est invalide.")

        self.inventories[inventory.id] = inventory
        self._save_data()

    def get_inventory(self, inventory_id: int) -> Inventory:
        inventory = self.inventories.get(inventory_id)

        if inventory is None:
            raise ValueError("Inventaire introuvable.")

        return inventory

    def get_all_inventories(self) -> List[Inventory]:
        return list(self.inventories.values())

    def get_product_inventory(self, product_id: int) -> List[Inventory]:
        return [
            item
            for item in self.inventories.values()
            if item.product_id == product_id
        ]

    def get_location_inventory(
        self, storage_location_id: int
    ) -> List[Inventory]:
        return [
            item
            for item in self.inventories.values()
            if item.storage_location_id == storage_location_id
        ]

    # STOCK MOVEMENTS
    def _create_movement(
        self,
        product_id: int,
        movement_type: MovementType,
        quantity: int,
        description: str = "",
        source_location_id: Optional[int] = None,
        destination_location_id: Optional[int] = None,
    ) -> StockMovement:

        movement = StockMovement(
            id=self._next_movement_id,
            product_id=product_id,
            movement_type=movement_type,
            quantity=quantity,
            description=description,
            source_location_id=source_location_id,
            destination_location_id=destination_location_id,
        )

        self._next_movement_id += 1
        return movement

    def receive_stock(
        self,
        inventory_id: int,
        quantity: int,
        description: str = "Stock received",
    ) -> StockMovement:

        inventory = self.get_inventory(inventory_id)

        movement = self._create_movement(
            product_id=inventory.product_id,
            movement_type=MovementType.IN,
            quantity=quantity,
            description=description,
            destination_location_id=inventory.storage_location_id,
        )

        movement.execute(destination_inventory=inventory)
        self.movements.append(movement)
        self._save_data()

        return movement

    def issue_stock(
        self,
        inventory_id: int,
        quantity: int,
        description: str = "Stock issued",
    ) -> StockMovement:

        inventory = self.get_inventory(inventory_id)

        movement = self._create_movement(
            product_id=inventory.product_id,
            movement_type=MovementType.OUT,
            quantity=quantity,
            description=description,
            source_location_id=inventory.storage_location_id,
        )

        movement.execute(source_inventory=inventory)
        self.movements.append(movement)
        self._save_data()

        return movement

    def transfer_stock(
        self,
        source_inventory_id: int,
        destination_inventory_id: int,
        quantity: int,
        description: str = "Stock transfer",
    ) -> StockMovement:

        source = self.get_inventory(source_inventory_id)
        destination = self.get_inventory(destination_inventory_id)

        if source.id == destination.id:
            raise ValueError("Les deux inventaires doivent être différents.")

        if source.product_id != destination.product_id:
            raise ValueError("Les produits doivent être identiques.")

        movement = self._create_movement(
            product_id=source.product_id,
            movement_type=MovementType.TRANSFER,
            quantity=quantity,
            description=description,
            source_location_id=source.storage_location_id,
            destination_location_id=destination.storage_location_id,
        )

        movement.execute(
            source_inventory=source,
            destination_inventory=destination,
        )

        self.movements.append(movement)
        self._save_data()

        return movement

    def get_movements(self) -> List[StockMovement]:
        return list(self.movements)

    # STOCK RESERVATIONS
    def create_reservation(
        self,
        inventory_id: int,
        sales_order_id: int,
        quantity: int,
    ) -> StockReservation:

        inventory = self.get_inventory(inventory_id)

        if quantity <= 0:
            raise ValueError("La quantité doit être positive.")

        if quantity > inventory.get_available_quantity():
            raise ValueError("Stock disponible insuffisant.")

        reservation = StockReservation(
            id=self._next_reservation_id,
            inventory_id=inventory_id,
            sales_order_id=sales_order_id,
            quantity=quantity,
        )

        self.reservations[reservation.id] = reservation
        self._next_reservation_id += 1
        self._save_data()

        return reservation

    def confirm_reservation(self, reservation_id: int) -> StockReservation:
        reservation = self.get_reservation(reservation_id)
        inventory = self.get_inventory(reservation.inventory_id)

        reservation.confirm(inventory)
        self._save_data()

        return reservation

    def cancel_reservation(self, reservation_id: int) -> StockReservation:
        reservation = self.get_reservation(reservation_id)
        inventory = self.get_inventory(reservation.inventory_id)

        reservation.cancel(inventory)
        self._save_data()

        return reservation

    def release_reservation(self, reservation_id: int) -> StockReservation:
        reservation = self.get_reservation(reservation_id)
        inventory = self.get_inventory(reservation.inventory_id)

        reservation.release(inventory)
        self._save_data()

        return reservation

    def get_reservation(self, reservation_id: int) -> StockReservation:
        reservation = self.reservations.get(reservation_id)

        if reservation is None:
            raise ValueError("Réservation introuvable.")

        return reservation

    def get_all_reservations(self) -> List[StockReservation]:
        return list(self.reservations.values())

    # STOCK ALERTS
    def get_low_stock(self) -> List[Inventory]:
        return [
            item
            for item in self.inventories.values()
            if item.is_below_minimum()
        ]
