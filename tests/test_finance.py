from datetime import date
from decimal import Decimal

from models.finance import (
    Payment,
    PaymentMethod,
    PaymentStatus,
    Transaction,
    TransactionType,
    Expense,
    ExpenseCategory,
    ExpenseStatus,
    FinancialReport
)


def test_finance():

    # Payment method
    method = PaymentMethod(1, "Cash")
    assert method.is_active is True

    method.deactivate()
    assert method.is_active is False

    # Payment
    payment = Payment(
        1, 1, 1,
        Decimal("500"),
        date(2026, 12, 19)
    )

    payment.mark_completed()
    assert payment.status == PaymentStatus.COMPLETED

    # Expense
    expense = Expense(
        1,
        "Transport cost",
        Decimal("150"),
        ExpenseCategory.TRANSPORT,
        date(2026, 12, 19)
    )

    expense.approve()
    assert expense.status == ExpenseStatus.APPROVED

    expense.pay()
    assert expense.status == ExpenseStatus.PAID

    # Transactions
    transaction1 = Transaction(
        1,
        Decimal("500"),
        date(2026, 12, 19),
        TransactionType.INCOME,
        payment_id=1
    )

    transaction2 = Transaction(
        2,
        Decimal("150"),
        date(2026, 12, 19),
        TransactionType.EXPENSE,
        expense_id=1
    )

    # Financial report
    report = FinancialReport(
        1,
        date(2026, 12, 1),
        date(2026, 12, 31),
        payments=[payment],
        expenses=[expense],
        transactions=[transaction1, transaction2]
    )

    assert report.calculate_revenue() == Decimal("500")
    assert report.calculate_expenses() == Decimal("150")
    assert report.calculate_net_profit() == Decimal("350")
    assert len(report.get_transactions()) == 2

    print("All finance tests passed successfully!")


if __name__ == "__main__":
    test_finance()