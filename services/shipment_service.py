from typing import Dict, List

from models.delivery import Shipment, Delivery, ShipmentItem


class ShipmentService:

    def __init__(self):
        self.shipments: Dict[str, Shipment] = {}
        self.deliveries: Dict[str, Delivery] = {}

    # Add a shipment
    def add_shipment(self, shipment: Shipment) -> None:
        if shipment.reference in self.shipments:
            raise ValueError("Shipment already exists.")

        self.shipments[shipment.reference] = shipment

    # Get a shipment
    def get_shipment(self, reference: str) -> Shipment:
        if reference not in self.shipments:
            raise ValueError("Shipment not found.")

        return self.shipments[reference]

    # Get all shipments
    def get_all_shipments(self) -> List[Shipment]:
        return list(self.shipments.values())

    # Add an item to a shipment
    def add_item(self, reference: str, item: ShipmentItem) -> None:
        shipment = self.get_shipment(reference)
        shipment.add_item(item)

    # Update shipment status
    def update_shipment_status(self, reference: str, status: str) -> None:
        shipment = self.get_shipment(reference)
        shipment.update_status(status)

    # Add a delivery
    def add_delivery(self, delivery: Delivery) -> None:
        if delivery.reference in self.deliveries:
            raise ValueError("Delivery already exists.")

        self.get_shipment(delivery.shipment.reference)
        self.deliveries[delivery.reference] = delivery

    # Get a delivery
    def get_delivery(self, reference: str) -> Delivery:
        if reference not in self.deliveries:
            raise ValueError("Delivery not found.")

        return self.deliveries[reference]

    # Update delivery status
    def update_delivery_status(self, reference: str, status: str) -> None:
        delivery = self.get_delivery(reference)
        delivery.update_status(status)

    # Get all deliveries
    def get_all_deliveries(self) -> List[Delivery]:
        return list(self.deliveries.values())