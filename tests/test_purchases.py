from datetime import date
from decimal import Decimal

from models.purchases import (
    PurchaseOrder,
    PurchaseOrderLine,
    PurchaseOrderStatus
)

from services.purchase_service import PurchaseService


def test_purchase_order():

    order = PurchaseOrder(
        id=1,
        supplier_id=1,
        warehouse_id=1,
        order_date=date.today(),
        expected_delivery_date=date.today()
    )

    line = PurchaseOrderLine(
        id=1,
        product_id=1,
        quantity=10,
        unit_price=Decimal("20.00")
    )

    order.add_line(line)

    assert order.calculate_total() == Decimal("200.00")

    order.confirm()

    assert order.status == PurchaseOrderStatus.CONFIRMED


def test_purchase_service():

    service = PurchaseService()

    order = PurchaseOrder(
        id=1,
        supplier_id=1,
        warehouse_id=1,
        order_date=date.today(),
        expected_delivery_date=date.today()
    )

    service.add_purchase_order(order)

    assert service.get_purchase_order(1) == order
    assert len(service.get_all_purchase_orders()) == 1

    line = PurchaseOrderLine(
        id=1,
        product_id=1,
        quantity=10,
        unit_price=Decimal("15.00")
    )

    service.add_order_line(1, line)
    service.confirm_purchase_order(1)

    service.receive_products(1, 1, 4)

    assert order.status == PurchaseOrderStatus.PARTIALLY_RECEIVED

    service.receive_products(1, 1, 6)

    assert order.status == PurchaseOrderStatus.RECEIVED


def test_purchase_errors():

    service = PurchaseService()

    try:
        service.get_purchase_order(99)
        assert False
    except ValueError:
        assert True

    order = PurchaseOrder(
        id=1,
        supplier_id=1,
        warehouse_id=1,
        order_date=date.today(),
        expected_delivery_date=date.today()
    )

    service.add_purchase_order(order)

    try:
        service.add_purchase_order(order)
        assert False
    except ValueError:
        assert True

    try:
        order.confirm()
        assert False
    except ValueError:
        assert True