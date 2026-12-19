from decimal import Decimal

from models.customers import Customer
from models.orders import SalesOrder, SalesOrderLine, OrderStatus

def test_orders():
    customer = Customer(
        1, "Ali", "Amrani", "ali.amrani@example.com", "0612345678"
    )
    order = SalesOrder(
        order_id=1,
        order_number="SO-001",
        customer=customer,
    )
    line1 = SalesOrderLine(
        1, 2, Decimal("100.00")
    )
    line2 = SalesOrderLine(
        2, 1, Decimal("50.00")
    )
    order.add_line(line1)
    order.add_line(line2)

    assert order.calculate_total() == Decimal("250.00")

    order.confirm_order()
    assert order.status == OrderStatus.CONFIRMED

    order.cancel_order()
    assert order.status == OrderStatus.CANCELLED

    print("All tests passed successfully.")

if __name__ == "__main__":
    test_orders()