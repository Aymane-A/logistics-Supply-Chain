
from typing import Dict, List

from models.purchases import (
    PurchaseOrder,
    PurchaseOrderLine,
    PurchaseOrderStatus
)


class PurchaseService:

    def __init__(self):
        self.purchase_orders: Dict[int, PurchaseOrder] = {}

    # Add a new purchase order
    def add_purchase_order(self, order: PurchaseOrder) -> None:
        if order.id in self.purchase_orders:
            raise ValueError("Purchase order already exists.")

        self.purchase_orders[order.id] = order

    # Find a purchase order by ID
    def get_purchase_order(self, order_id: int) -> PurchaseOrder:
        if order_id not in self.purchase_orders:
            raise ValueError("Purchase order not found.")

        return self.purchase_orders[order_id]

    # Get all purchase orders
    def get_all_purchase_orders(self) -> List[PurchaseOrder]:
        return list(self.purchase_orders.values())

    # Add a line to a purchase order
    def add_order_line(
        self, order_id: int, line: PurchaseOrderLine
    ) -> None:
        order = self.get_purchase_order(order_id)
        order.add_line(line)

    # Remove a line from a purchase order
    def remove_order_line(self, order_id: int, line_id: int) -> None:
        order = self.get_purchase_order(order_id)
        order.remove_line(line_id)

    # Confirm a purchase order
    def confirm_purchase_order(self, order_id: int) -> None:
        order = self.get_purchase_order(order_id)
        order.confirm()

    # Register received products
    def receive_products(
        self, order_id: int, line_id: int, quantity: int
    ) -> None:
        order = self.get_purchase_order(order_id)

        if order.status not in (
            PurchaseOrderStatus.CONFIRMED,
            PurchaseOrderStatus.PARTIALLY_RECEIVED
        ):
            raise ValueError("Purchase order cannot receive products.")

        for line in order.lines:
            if line.id == line_id:
                line.register_receipt(quantity)
                order.update_status()
                return

        raise ValueError("Purchase order line not found.")

    # Cancel a purchase order
    def cancel_purchase_order(self, order_id: int) -> None:
        order = self.get_purchase_order(order_id)
        order.cancel()

    # Get purchase orders by status
    def get_orders_by_status(
        self, status: PurchaseOrderStatus
    ) -> List[PurchaseOrder]:
        result = []

        for order in self.purchase_orders.values():
            if order.status == status:
                result.append(order)

        return result
