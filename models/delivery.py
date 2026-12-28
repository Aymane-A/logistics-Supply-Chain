from dataclasses import dataclass, field
from datetime import datetime

from .transport import TransportCompany, Vehicle, Driver, Route


@dataclass
class ShipmentItem:
    product_id: str
    quantity: int

    def update_quantity(self, quantity: int) -> None:
        self.quantity = quantity


@dataclass
class Shipment:
    reference: str
    transport_company: TransportCompany
    vehicle: Vehicle
    driver: Driver
    route: Route
    items: list[ShipmentItem] = field(default_factory=list)
    tracking_events: list["TrackingEvent"] = field(default_factory=list)
    status: str = "Pending"
    
    def add_item(self, item: ShipmentItem) -> None:
        self.items.append(item)
        
    def remove_item(self, item: ShipmentItem) -> None:
        if item in self.items:
            self.items.remove(item)
            
    def add_tracking_event(self, event: "TrackingEvent") -> None:
        self.tracking_events.append(event)
    
    def update_status(self, status: str) -> None:
        self.status = status


@dataclass
class Delivery:
    reference: str
    shipment: Shipment
    customer_id: str
    address_id: str
    status: str = "Pending"
    
    def update_status(self, status: str) -> None:
        self.status = status


@dataclass
class TrackingEvent:
    shipment: Shipment
    description: str
    location: str
    event_date: datetime


@dataclass
class DeliveryProof:
    delivery: Delivery
    received_by: str
    proof_description: str
    proof_date: datetime
