from typing import Dict, List

from models.warehouse import Warehouse, StorageLocation


class WarehouseService:

    def __init__(self):
        self.warehouses: Dict[int, Warehouse] = {}

    # Add a warehouse
    def add_warehouse(self, warehouse: Warehouse) -> None:
        if warehouse.id in self.warehouses:
            raise ValueError("Warehouse already exists.")

        self.warehouses[warehouse.id] = warehouse

    # Get a warehouse by ID
    def get_warehouse(self, warehouse_id: int) -> Warehouse:
        if warehouse_id not in self.warehouses:
            raise ValueError("Warehouse not found.")

        return self.warehouses[warehouse_id]

    # Get all warehouses
    def get_all_warehouses(self) -> List[Warehouse]:
        return list(self.warehouses.values())

    # Add a storage location
    def add_location(
        self, warehouse_id: int, location: StorageLocation
    ) -> None:
        warehouse = self.get_warehouse(warehouse_id)

        for item in warehouse.locations:
            if item.id == location.id:
                raise ValueError("Storage location already exists.")

        warehouse.add_location(location)

    # Remove a storage location
    def remove_location(self, warehouse_id: int, location_id: int) -> None:
        warehouse = self.get_warehouse(warehouse_id)

        for location in warehouse.locations:
            if location.id == location_id:
                warehouse.remove_location(location_id)
                return

        raise ValueError("Storage location not found.")

    # Get all locations of a warehouse
    def get_locations(self, warehouse_id: int) -> List[StorageLocation]:
        warehouse = self.get_warehouse(warehouse_id)
        return warehouse.get_inventory()