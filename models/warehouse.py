
from dataclasses import dataclass, field
from typing import List


@dataclass
class StorageLocation:
    id: int
    code: str
    description: str
    capacity: float

    def get_available_capacity(self, used_capacity: float = 0) -> float:
        return self.capacity - used_capacity

    def is_available(self, used_capacity: float = 0) -> bool:
        return self.get_available_capacity(used_capacity) > 0


@dataclass
class Warehouse:
    id: int
    name: str
    address: str
    capacity: float
    locations: List[StorageLocation] = field(default_factory=list)

    def add_location(self, location: StorageLocation) -> None:
        self.locations.append(location)

    def remove_location(self, location_id: int) -> None:
        self.locations = [
            location for location in self.locations
            if location.id != location_id
        ]

    def get_inventory(self) -> list:
        return self.locations
