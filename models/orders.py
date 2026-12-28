from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Optional

from models.customers import Customer

class OrderStatus(Enum):
    DRAFT = "draft"
    CONFIRMED = "confirmed"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

@dataclass
class SalesOrderLine:
    line_id: int
    quantity: int
    unit_price: Decimal
    discount: Decimal = Decimal("0.00")
    subtotal: Decimal = field(
        default=Decimal("0.00"), init=False
    )

    def __post_init__(self) -> None:
        self.validate()
        self.calculate_subtotal()

    def validate(self) -> None:
        if self.line_id <= 0:
            raise ValueError("Line ID must be a positive.")
        
        if self.quantity <= 0:
            raise ValueError("Quantity must be a positive.")
        
        if self.unit_price < Decimal("0"):
            raise ValueError("Unit price cannot be a negative.")

        if self.discount < Decimal("0"):
            raise ValueError("Discount cannot be a negative.")

        if self.discount > self.quantity * self.unit_price:
            raise ValueError("Discount cannot exceed gross amount.")

    def calculate_subtotal(self) -> Decimal:
        self.validate()
        self.subtotal = (
            self.quantity * self.unit_price - self.discount
        )
        return self.subtotal

    def update_quantity(self, new_quantity: int) -> None:
        if new_quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if self.discount > new_quantity * self.unit_price:
            raise ValueError("Discount exceeds gross amount.")

        self.quantity = new_quantity
        self.calculate_subtotal()

@dataclass
class SalesOrder:
    order_id: int
    order_number: str
    customer: Customer
    order_date: datetime = field(default_factory=datetime.now)
    status: OrderStatus = OrderStatus.DRAFT
    total_amount: Decimal = Decimal("0.00")
    notes: str = ""
    lines: list[SalesOrderLine] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.validate()
        self.calculate_total()

    def validate(self) -> None:
        if self.order_id <= 0:
            raise ValueError("Order ID must be a positive.")
        
        if not self.order_number.strip():
            raise ValueError("Order number cannot be empty.")
        
        if not isinstance(self.customer, Customer):
            raise ValueError("A valid customer object is required.")

        line_ids = [line.line_id for line in self.lines]

        if len(line_ids) != len(set(line_ids)):
            raise ValueError("Duplicate order line IDs.")

    def add_line(self, line: SalesOrderLine) -> None:
        if self.status != OrderStatus.DRAFT:
            raise ValueError("Cannot modify a non-draft order.")
        
        if any(item.line_id == line.line_id for item in self.lines):
            raise ValueError("Order line already exists.")
        
        self.lines.append(line)
        self.calculate_total()

    def remove_line(self, line_id: int) -> bool:
        if self.status != OrderStatus.DRAFT:
            raise ValueError("Cannot modify a non-draft order.")
        
        for line in self.lines:
            if line.line_id == line_id:
                self.lines.remove(line)
                self.calculate_total()
                return True
            
        return False
    
    def calculate_total(self) -> Decimal:
        self.total_amount = sum(
            (line.calculate_subtotal() for line in self.lines),
            Decimal("0.00")
        )
        return self.total_amount

    def confirm_order(self) -> None:
        if not self.customer.can_place_order():
            raise ValueError("Inactive customer cannot place orders.")

        if self.status != OrderStatus.DRAFT:
            raise ValueError("Only draft orders can be confirmed.")

        if not self.lines:
            raise ValueError("Cannot confirm an empty order.")

        self.calculate_total()
        self.status = OrderStatus.CONFIRMED

    def cancel_order(self) -> None:
        if self.status in (
            OrderStatus.CANCELLED,
            OrderStatus.DELIVERED,
        ):
            raise ValueError("This order cannot be cancelled.")

        self.status = OrderStatus.CANCELLED

    def update_status(self, new_status: OrderStatus) -> None:
        if not isinstance(new_status, OrderStatus):
            raise ValueError("Invalid order status.")

        allowed_transitions = {
            OrderStatus.CONFIRMED: OrderStatus.PROCESSING,
            OrderStatus.PROCESSING: OrderStatus.SHIPPED,
            OrderStatus.SHIPPED: OrderStatus.DELIVERED
        }

        if self.status not in allowed_transitions:
            raise ValueError("Order status cannot be updated.")

        if allowed_transitions[self.status] != new_status:
            raise ValueError("Invalid order status transition.")

        self.status = new_status