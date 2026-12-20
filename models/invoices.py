from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from enum import Enum
from typing import Optional

class InvoiceStatus(Enum):
    DRAFT = "draft"
    ISSUED = "issued"
    PARTIALLY_PAID = "partially_paid"
    PAID = "paid"
    OVERDUE = "overdue"
    CANCELLED = "cancelled"

@dataclass
class InvoiceLine:
    line_id: int 
    description: str
    quantity: int
    unit_price: Decimal

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        if self.line_id <= 0:
            raise ValueError("Line ID must be positive.")

        if not self.description.strip():
            raise ValueError("Description cannot be empty.")

        if self.quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if self.unit_price < Decimal("0"):
            raise ValueError("Unit price cannot be negative.")

    def calculate_total(self) -> Decimal:
        return self.unit_price * self.quantity

@dataclass
class Invoice:
    invoice_id: int
    invoice_number: str
    order_id: int 
    issue_date: date
    due_date: date

    lines: list[InvoiceLine] = field(default_factory=list)
    paid_amount: Decimal = Decimal("0")
    status: InvoiceStatus = InvoiceStatus.DRAFT

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        if self.invoice_id <= 0:
            raise ValueError("Invoice ID must be positive.")

        if not self.invoice_number.strip():
            raise ValueError("Invoice number cannot be empty.")

        if self.order_id <= 0:
            raise ValueError("Order ID must be positive.")

        if self.due_date < self.issue_date:
            raise ValueError("Due date cannot be before issue date.")

        if self.paid_amount < Decimal("0"):
            raise ValueError("Paid amount cannot be negative.")

        if self.paid_amount > self.calculate_total():
            raise ValueError("Paid amount cannot exceed invoice total.")

        line_ids = [line.line_id for line in self.lines]
        if len(line_ids) != len(set(line_ids)):
            raise ValueError("Duplicate invoice line IDs.")

    def calculate_total(self) -> Decimal:
        return sum(
            (line.calculate_total() for line in self.lines), 
            Decimal("0")
        )

    def calculate_balance(self) -> Decimal:
        return self.calculate_total() - self.paid_amount

    def add_line(self, line: InvoiceLine) -> None:
        if any(item.line_id == line.line_id for item in self.lines):
            raise ValueError("Invoice line already exists.")

        self.lines.append(line)

        try:
            self.validate()
        except ValueError:
            self.lines.remove(line)
            raise

    def register_payment(self, amount: Decimal) -> None:
        if amount <= Decimal("0"):
            raise ValueError("Payment amount must be positive.")

        if amount > self.calculate_balance():
            raise ValueError("Payment exceeds remaining balance.")

        self.paid_amount += amount

        if self.calculate_balance() == Decimal("0"):
            self.status = InvoiceStatus.PAID
        else:
            self.status = InvoiceStatus.PARTIALLY_PAID

    def issue(self) -> None:
        if not self.lines:
            raise ValueError("Cannot issue an empty invoice.")
        
        if self.status != InvoiceStatus.DRAFT:
            raise ValueError("Only draft invoices can be issued.")

        self.status = InvoiceStatus.ISSUED

    def cancel(self) -> None:
        if self.paid_amount > Decimal("0"):
            raise ValueError("Cannot cancel an invoice with payments.")

        if self.status == InvoiceStatus.CANCELLED:
            raise ValueError("Invoice is already cancelled.")

        self.status = InvoiceStatus.CANCELLED