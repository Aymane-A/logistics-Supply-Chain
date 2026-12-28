from typing import Dict, List
from models.customers import Customer


class CustomerService:

    def __init__(self):
        self.customers: Dict[int, Customer] = {}

    def add_customer(self, customer: Customer) -> None:
        if customer.customer_id in self.customers:
            raise ValueError("Customer already exists.")

        self.customers[customer.customer_id] = customer

    def get_customer(self, customer_id: int) -> Customer:
        if customer_id not in self.customers:
            raise ValueError("Customer not found.")

        return self.customers[customer_id]

    def get_all_customers(self) -> List[Customer]:
        return list(self.customers.values())