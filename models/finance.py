from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from enum import Enum


# =========================
# ENUMS
# =========================

class PaymentStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"


class TransactionType(Enum):
    INCOME = "income"
    EXPENSE = "expense"


class ExpenseCategory(Enum):
    TRANSPORT = "transport"
    STORAGE = "storage"
    MAINTENANCE = "maintenance"
    SALARIES = "salaries"
    EQUIPMENT = "equipment"
    OTHER = "other"


class ExpenseStatus(Enum):
    PENDING = "pending"
    APPROVED = "approved"
    PAID = "paid"
    REJECTED = "rejected"


# =========================
# PAYMENT METHOD
# =========================

@dataclass
class PaymentMethod:
    method_id: int
    name: str
    description: str = ""
    is_active: bool = True

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        if self.method_id <= 0:
            raise ValueError("Method ID must be positive.")

        if not self.name.strip():
            raise ValueError("Payment method name cannot be empty.")

    def activate(self) -> None:
        self.is_active = True

    def deactivate(self) -> None:
        self.is_active = False


# =========================
# PAYMENT
# =========================

@dataclass
class Payment:
    payment_id: int
    invoice_id: int
    method_id: int
    amount: Decimal
    payment_date: date
    status: PaymentStatus = PaymentStatus.PENDING

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        if self.payment_id <= 0 or self.invoice_id <= 0:
            raise ValueError("IDs must be positive.")

        if self.method_id <= 0:
            raise ValueError("Payment method ID must be positive.")

        if self.amount <= Decimal("0"):
            raise ValueError("Payment amount must be positive.")

    def mark_completed(self) -> None:
        if self.status != PaymentStatus.PENDING:
            raise ValueError("Only pending payments can be completed.")

        self.status = PaymentStatus.COMPLETED

    def mark_failed(self) -> None:
        if self.status != PaymentStatus.PENDING:
            raise ValueError("Only pending payments can fail.")

        self.status = PaymentStatus.FAILED

    def refund(self) -> None:
        if self.status != PaymentStatus.COMPLETED:
            raise ValueError("Only completed payments can be refunded.")

        self.status = PaymentStatus.REFUNDED


# =========================
# TRANSACTION
# =========================

@dataclass
class Transaction:
    transaction_id: int
    amount: Decimal
    transaction_date: date
    transaction_type: TransactionType
    description: str = ""
    payment_id: int | None = None
    expense_id: int | None = None

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        if self.transaction_id <= 0:
            raise ValueError("Transaction ID must be positive.")

        if self.amount <= Decimal("0"):
            raise ValueError("Transaction amount must be positive.")

        # A transaction must have exactly one source.
        if (self.payment_id is None) == (self.expense_id is None):
            raise ValueError(
                "Transaction must reference either a payment or an expense."
            )

        if self.payment_id is not None:
            if self.payment_id <= 0:
                raise ValueError("Payment ID must be positive.")

            if self.transaction_type != TransactionType.INCOME:
                raise ValueError("Payment transaction must be income.")

        if self.expense_id is not None:
            if self.expense_id <= 0:
                raise ValueError("Expense ID must be positive.")

            if self.transaction_type != TransactionType.EXPENSE:
                raise ValueError("Expense transaction must be an expense.")


# =========================
# EXPENSE
# =========================

@dataclass
class Expense:
    expense_id: int
    description: str
    amount: Decimal
    category: ExpenseCategory
    expense_date: date
    status: ExpenseStatus = ExpenseStatus.PENDING

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        if self.expense_id <= 0:
            raise ValueError("Expense ID must be positive.")

        if not self.description.strip():
            raise ValueError("Description cannot be empty.")

        if self.amount <= Decimal("0"):
            raise ValueError("Expense amount must be positive.")

    def approve(self) -> None:
        if self.status != ExpenseStatus.PENDING:
            raise ValueError("Only pending expenses can be approved.")

        self.status = ExpenseStatus.APPROVED

    def pay(self) -> None:
        if self.status != ExpenseStatus.APPROVED:
            raise ValueError("Only approved expenses can be paid.")

        self.status = ExpenseStatus.PAID

    def reject(self) -> None:
        if self.status != ExpenseStatus.PENDING:
            raise ValueError("Only pending expenses can be rejected.")

        self.status = ExpenseStatus.REJECTED


# =========================
# FINANCIAL REPORT
# =========================

@dataclass
class FinancialReport:
    report_id: int
    start_date: date
    end_date: date
    payments: list[Payment] = field(default_factory=list)
    expenses: list[Expense] = field(default_factory=list)
    transactions: list[Transaction] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        if self.report_id <= 0:
            raise ValueError("Report ID must be positive.")

        if self.end_date < self.start_date:
            raise ValueError("End date cannot be before start date.")

    def calculate_revenue(self) -> Decimal:
        return sum(
            (
                payment.amount
                for payment in self.payments
                if payment.status == PaymentStatus.COMPLETED
                and self.start_date <= payment.payment_date <= self.end_date
            ),
            Decimal("0")
        )

    def calculate_expenses(self) -> Decimal:
        return sum(
            (
                expense.amount
                for expense in self.expenses
                if expense.status == ExpenseStatus.PAID
                and self.start_date <= expense.expense_date <= self.end_date
            ),
            Decimal("0")
        )

    def calculate_net_profit(self) -> Decimal:
        return self.calculate_revenue() - self.calculate_expenses()

    def get_transactions(self) -> list[Transaction]:
        return [
            transaction
            for transaction in self.transactions
            if self.start_date <= transaction.transaction_date <= self.end_date
        ]