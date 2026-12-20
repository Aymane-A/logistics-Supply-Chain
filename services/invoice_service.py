from typing import Dict, List
from models.invoices import Invoice, InvoiceLine
from decimal import Decimal


class InvoiceService:

    def __init__(self):
        self.invoices: Dict[int, Invoice] = {}

    # Add a new invoice
    def add_invoice(self, invoice: Invoice) -> None:
        if invoice.invoice_id in self.invoices:
            raise ValueError("Invoice already exists.")

        self.invoices[invoice.invoice_id] = invoice

    # Find an invoice by ID
    def get_invoice(self, invoice_id: int) -> Invoice:
        if invoice_id not in self.invoices:
            raise ValueError("Invoice not found.")

        return self.invoices[invoice_id]

    # Get all invoices
    def get_all_invoices(self) -> List[Invoice]:
        return list(self.invoices.values())

    # Add a line to an invoice
    def add_invoice_line(self, invoice_id: int, line: InvoiceLine) -> None:
        invoice = self.get_invoice(invoice_id)
        invoice.add_line(line)

    # Issue an invoice
    def issue_invoice(self, invoice_id: int) -> None:
        invoice = self.get_invoice(invoice_id)
        invoice.issue()

    # Register a payment
    def register_payment(self, invoice_id: int, amount: Decimal) -> None:
        invoice = self.get_invoice(invoice_id)
        invoice.register_payment(amount)

    # Cancel an invoice
    def cancel_invoice(self, invoice_id: int) -> None:
        invoice = self.get_invoice(invoice_id)
        invoice.cancel()