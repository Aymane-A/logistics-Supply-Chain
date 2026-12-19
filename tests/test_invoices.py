from datetime import date
from decimal import Decimal

from models.invoices import (
    Invoice,
    InvoiceLine,
    InvoiceStatus
)


def test_invoice():

    line1 = InvoiceLine(
        1, "Product A", 2, Decimal("100")
    )

    line2 = InvoiceLine(
        2, "Product B", 1, Decimal("50")
    )

    invoice = Invoice(
        invoice_id=1,
        invoice_number="INV-001",
        order_id=1,
        issue_date=date(2026, 12, 18),
        due_date=date(2027, 1, 18),
        lines=[line1, line2]
    )

    assert invoice.calculate_total() == Decimal("250")

    invoice.issue()
    assert invoice.status == InvoiceStatus.ISSUED

    invoice.register_payment(Decimal("100"))
    assert invoice.calculate_balance() == Decimal("150")
    assert invoice.status == InvoiceStatus.PARTIALLY_PAID

    invoice.register_payment(Decimal("150"))
    assert invoice.calculate_balance() == Decimal("0")
    assert invoice.status == InvoiceStatus.PAID

    print("All invoice tests passed successfully!")


if __name__ == "__main__":
    test_invoice()