from typing import Dict, List
from decimal import Decimal
from models.orders import SalesOrder, SalesOrderLine, OrderStatus

class OrderService:

    def __init__(self):
        self.orders: Dict[int, SalesOrder] = {}

    # Create a new order
    def create_order(self, order: SalesOrder) -> None:
        if order.order_id in self.orders:
            raise ValueError("Cette commande existe déjà.")

        self.orders[order.order_id] = order

    # Get an order by ID
    def get_order(self, order_id: int) -> SalesOrder:
        if order_id not in self.orders:
            raise ValueError("Commande introuvable.")

        return self.orders[order_id]

    # Get all orders
    def get_all_orders(self) -> List[SalesOrder]:
        return list(self.orders.values())

    # Get orders of a specific customer
    def get_customer_orders(self, customer_id: int) -> List[SalesOrder]:
        result = []

        for order in self.orders.values():
            if order.customer.customer_id == customer_id:
                result.append(order)

        return result

    # Add a line to an order
    def add_order_line(self, order_id: int, line: SalesOrderLine) -> None:
        order = self.get_order(order_id)
        order.add_line(line)

    # Remove a line from an order
    def remove_order_line(self, order_id: int, line_id: int) -> bool:
        order = self.get_order(order_id)
        return order.remove_line(line_id)

    # Confirm an order
    def confirm_order(self, order_id: int) -> None:
        order = self.get_order(order_id)
        order.confirm_order()

    # Cancel an order
    def cancel_order(self, order_id: int) -> None:
        order = self.get_order(order_id)
        order.cancel_order()

    # Update order status
    def update_order_status(
        self, order_id: int, new_status: OrderStatus
    ) -> None:
        order = self.get_order(order_id)
        order.update_status(new_status)

    # Get orders by status
    def get_orders_by_status(self, status: OrderStatus) -> List[SalesOrder]:
        if not isinstance(status, OrderStatus):
            raise ValueError("Statut invalide.")

        result = []

        for order in self.orders.values():
            if order.status == status:
                result.append(order)

        return result

    # Calculate total amount of all orders
    def get_total_orders_amount(self) -> Decimal:
        total = Decimal("0.00")

        for order in self.orders.values():
            total += order.total_amount

        return total
