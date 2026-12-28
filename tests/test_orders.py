
from decimal import Decimal

from models.customers import Customer
from models.orders import SalesOrder, SalesOrderLine, OrderStatus
from services.order_service import OrderService


def test_orders():
    customer = Customer(
        1, "Ali", "Amrani", "ali.amrani@example.com", "0612345678"
    )

    order = SalesOrder(
        order_id=1,
        order_number="SO-001",
        customer=customer,
    )

    line1 = SalesOrderLine(1, 2, Decimal("100.00"))
    line2 = SalesOrderLine(2, 1, Decimal("50.00"))

    order.add_line(line1)
    order.add_line(line2)

    assert order.calculate_total() == Decimal("250.00")

    # Test OrderService
    service = OrderService()
    service.create_order(order)

    assert service.get_order(1) == order
    assert len(service.get_all_orders()) == 1

    # Test order confirmation
    service.confirm_order(1)
    assert order.status == OrderStatus.CONFIRMED

    # Test order cancellation
    service.cancel_order(1)
    assert order.status == OrderStatus.CANCELLED

    # Test total amount
    assert service.get_total_orders_amount() == Decimal("250.00")


def test_order_errors():
    service = OrderService()

    customer = Customer(
        2, "Youssef", "Amrani",
        "youssef@example.com", "0612345678"
    )

    order = SalesOrder(
        2, "SO-002", customer
    )

    # Test duplicate order
    service.create_order(order)

    try:
        service.create_order(order)
        assert False
    except ValueError:
        pass

    # Test order not found
    try:
        service.get_order(99)
        assert False
    except ValueError:
        pass

    print("All error tests passed successfully.")

def test_order_status_transitions():

    customer = Customer(
        1, "Ali", "Amrani",
        "ali@gmail.com", "0600000000"
    )

    order = SalesOrder(
        1, "ORD-001", customer
    )

    order.add_line(
        SalesOrderLine(1, 2, Decimal("100"))
    )

    order.confirm_order()
    assert order.status == OrderStatus.CONFIRMED

    order.update_status(OrderStatus.PROCESSING)
    assert order.status == OrderStatus.PROCESSING

    order.update_status(OrderStatus.SHIPPED)
    assert order.status == OrderStatus.SHIPPED

    order.update_status(OrderStatus.DELIVERED)
    assert order.status == OrderStatus.DELIVERED

    # Invalid transition
    try:
        order.update_status(OrderStatus.PROCESSING)
        assert False
    except ValueError:
        pass

    print("All order status transition tests passed!")


def test_order_service_methods():

    customer = Customer(
        10, "Sara", "Amrani",
        "sara@example.com", "0611111111"
    )

    order = SalesOrder(10, "SO-010", customer)
    service = OrderService()

    service.create_order(order)

    # Add order line
    line = SalesOrderLine(10, 2, Decimal("50"))
    service.add_order_line(10, line)

    assert order.total_amount == Decimal("100")

    # Get customer orders
    customer_orders = service.get_customer_orders(10)
    assert len(customer_orders) == 1

    # Get orders by status
    draft_orders = service.get_orders_by_status(OrderStatus.DRAFT)
    assert len(draft_orders) == 1

    # Remove order line
    assert service.remove_order_line(10, 10) is True
    assert order.total_amount == Decimal("0")

if __name__ == "__main__":
    test_orders()
    test_order_errors()
    test_order_status_transitions
    test_order_service_methods