
from typing import Dict, List

from models.finance import (
    Payment,
    Expense,
    Transaction,
    FinancialReport
)


class FinanceService:

    def __init__(self):
        # Store all payments, expenses, transactions and reports
        self.payments: Dict[int, Payment] = {}
        self.expenses: Dict[int, Expense] = {}
        self.transactions: Dict[int, Transaction] = {}
        self.reports: Dict[int, FinancialReport] = {}

    # PAYMENT MANAGEMENT

    # Add a new payment to the system
    def add_payment(self, payment: Payment) -> None:
        if payment.payment_id in self.payments:
            raise ValueError("Payment already exists.")

        self.payments[payment.payment_id] = payment

    # Find a payment using its ID
    def get_payment(self, payment_id: int) -> Payment:
        if payment_id not in self.payments:
            raise ValueError("Payment not found.")

        return self.payments[payment_id]

    # Mark a pending payment as completed
    def complete_payment(self, payment_id: int) -> None:
        payment = self.get_payment(payment_id)
        payment.mark_completed()

    # Mark a pending payment as failed
    def fail_payment(self, payment_id: int) -> None:
        payment = self.get_payment(payment_id)
        payment.mark_failed()

    # Refund a completed payment
    def refund_payment(self, payment_id: int) -> None:
        payment = self.get_payment(payment_id)
        payment.refund()

    # EXPENSE MANAGEMENT

    # Add a new expense to the system
    def add_expense(self, expense: Expense) -> None:
        if expense.expense_id in self.expenses:
            raise ValueError("Expense already exists.")

        self.expenses[expense.expense_id] = expense

    # Find an expense using its ID
    def get_expense(self, expense_id: int) -> Expense:
        if expense_id not in self.expenses:
            raise ValueError("Expense not found.")

        return self.expenses[expense_id]

    # Approve a pending expense
    def approve_expense(self, expense_id: int) -> None:
        expense = self.get_expense(expense_id)
        expense.approve()

    # Mark an approved expense as paid
    def pay_expense(self, expense_id: int) -> None:
        expense = self.get_expense(expense_id)
        expense.pay()

    # Reject a pending expense
    def reject_expense(self, expense_id: int) -> None:
        expense = self.get_expense(expense_id)
        expense.reject()

    # TRANSACTION MANAGEMENT

    # Add a new financial transaction
    def add_transaction(self, transaction: Transaction) -> None:
        if transaction.transaction_id in self.transactions:
            raise ValueError("Transaction already exists.")

        self.transactions[transaction.transaction_id] = transaction

    # Return all registered transactions
    def get_all_transactions(self) -> List[Transaction]:
        return list(self.transactions.values())

    # FINANCIAL REPORT MANAGEMENT

    # Create and store a financial report
    def create_report(self, report: FinancialReport) -> None:
        if report.report_id in self.reports:
            raise ValueError("Report already exists.")

        self.reports[report.report_id] = report

    # Find a financial report using its ID
    def get_report(self, report_id: int) -> FinancialReport:
        if report_id not in self.reports:
            raise ValueError("Report not found.")

        return self.reports[report_id]

    # Calculate total revenue of a report
    def get_revenue(self, report_id: int):
        report = self.get_report(report_id)
        return report.calculate_revenue()

    # Calculate total expenses of a report
    def get_expenses(self, report_id: int):
        report = self.get_report(report_id)
        return report.calculate_expenses()

    # Calculate net profit of a report
    def get_net_profit(self, report_id: int):
        report = self.get_report(report_id)
        return report.calculate_net_profit()
