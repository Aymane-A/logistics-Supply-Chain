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
from services.finance_service import FinanceService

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


def test_finance_service():

    service = FinanceService()

    # Test payment management
    payment = Payment(
        2, 1, 1,
        Decimal("300"),
        date(2026, 12, 19)
    )

    service.add_payment(payment)

    assert service.get_payment(2) == payment

    service.complete_payment(2)
    assert payment.status == PaymentStatus.COMPLETED

    # Test expense management
    expense = Expense(
        2,
        "Storage cost",
        Decimal("100"),
        ExpenseCategory.STORAGE,
        date(2026, 12, 19)
    )

    service.add_expense(expense)

    assert service.get_expense(2) == expense

    service.approve_expense(2)
    service.pay_expense(2)

    assert expense.status == ExpenseStatus.PAID

    # Test transaction management
    transaction = Transaction(
        3,
        Decimal("300"),
        date(2026, 12, 19),
        TransactionType.INCOME,
        payment_id=2
    )

    service.add_transaction(transaction)

    assert len(service.get_all_transactions()) == 1

    # Test financial report
    report = FinancialReport(
        2,
        date(2026, 12, 1),
        date(2026, 12, 31),
        payments=[payment],
        expenses=[expense],
        transactions=[transaction]
    )

    service.create_report(report)

    assert service.get_report(2) == report
    assert service.get_revenue(2) == Decimal("300")
    assert service.get_expenses(2) == Decimal("100")
    assert service.get_net_profit(2) == Decimal("200")

    print("All finance service tests passed successfully!")


def test_finance_errors():

    service = FinanceService()

    # Create a payment
    payment = Payment(
        1, 1, 1,
        Decimal("200"),
        date(2026, 12, 19)
    )

    service.add_payment(payment)

    # Test duplicate payment
    try:
        service.add_payment(payment)
        assert False
    except ValueError:
        pass

    # Test payment not found
    try:
        service.get_payment(99)
        assert False
    except ValueError:
        pass

    # Create an expense
    expense = Expense(
        1,
        "Transport",
        Decimal("100"),
        ExpenseCategory.TRANSPORT,
        date(2026, 12, 19)
    )

    service.add_expense(expense)

    # Test duplicate expense
    try:
        service.add_expense(expense)
        assert False
    except ValueError:
        pass

    # Test expense not found
    try:
        service.get_expense(99)
        assert False
    except ValueError:
        pass

    # Create a transaction
    transaction = Transaction(
        1,
        Decimal("200"),
        date(2026, 12, 19),
        TransactionType.INCOME,
        payment_id=1
    )

    service.add_transaction(transaction)

    # Test duplicate transaction
    try:
        service.add_transaction(transaction)
        assert False
    except ValueError:
        pass

    # Test report not found
    try:
        service.get_report(99)
        assert False
    except ValueError:
        pass

    print("All finance error tests passed!")


if __name__ == "__main__":
    test_finance()
    test_finance_service
    test_finance_errors