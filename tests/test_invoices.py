from datetime import date
from decimal import Decimal

from models.invoices import (
    Invoice,
    InvoiceLine,
    InvoiceStatus
)
from services.invoice_service import InvoiceService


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

def test_invoice_service():

    service = InvoiceService()

    line = InvoiceLine(
        1, "Product A", 2, Decimal("100")
    )

    invoice = Invoice(
        1,
        "INV-002",
        2,
        date(2026, 12, 18),
        date(2027, 1, 18)
    )

    # Add invoice
    service.add_invoice(invoice)

    # Get invoice
    result = service.get_invoice(1)
    assert result == invoice

    # Get all invoices
    assert len(service.get_all_invoices()) == 1

    # Add invoice line
    service.add_invoice_line(1, line)
    assert invoice.calculate_total() == Decimal("200")

    # Issue invoice
    service.issue_invoice(1)
    assert invoice.status == InvoiceStatus.ISSUED

    # Register payment
    service.register_payment(1, Decimal("100"))
    assert invoice.calculate_balance() == Decimal("100")

    # Cancel invoice with payment should fail
    try:
        service.cancel_invoice(1)
        assert False
    except ValueError:
        pass

    print("All invoice service tests passed!")

def test_invoice_errors():

    service = InvoiceService()

    invoice = Invoice(
        1,
        "INV-003",
        1,
        date(2026, 12, 18),
        date(2027, 1, 18)
    )

    service.add_invoice(invoice)

    # Duplicate invoice
    try:
        service.add_invoice(invoice)
        assert False
    except ValueError:
        pass

    # Missing invoice
    try:
        service.get_invoice(99)
        assert False
    except ValueError:
        pass

    # Issue empty invoice
    try:
        service.issue_invoice(1)
        assert False
    except ValueError:
        pass

    # Add a line and issue invoice
    line = InvoiceLine(
        1, "Product A", 2, Decimal("100")
    )

    service.add_invoice_line(1, line)
    service.issue_invoice(1)

    # Payment greater than balance
    try:
        service.register_payment(1, Decimal("500"))
        assert False
    except ValueError:
        pass

    # Cancel invoice after payment
    service.register_payment(1, Decimal("50"))

    try:
        service.cancel_invoice(1)
        assert False
    except ValueError:
        pass

    print("All invoice error tests passed!")

if __name__ == "__main__":
    test_invoice()
    test_invoice_service
    test_invoice_errors