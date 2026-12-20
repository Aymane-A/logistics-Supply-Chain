from decimal import Decimal

import pytest

from models.products import Category, Product
from services.product_service import ProductService


def test_product_normalizes_sku_and_price() -> None:
    product = Product(" p-001 ", "Box", 12.5, Category("Packaging"))

    assert product.sku == "P-001"
    assert product.price == Decimal("12.5")
    assert product.label == "P-001 - Box"


def test_product_rejects_negative_price() -> None:
    with pytest.raises(ValueError):
        Product("P-001", "Box", -1, Category("Packaging"))

def test_product_service():
    category = Category("Packaging")
    product = Product("P-002", "Carton", 20, category)
    service = ProductService()

    service.add_product(product)

    assert service.get_product("P-002") == product
    assert len(service.get_all_products()) == 1

    service.update_product_price("P-002", 25)
    assert product.price == Decimal("25")

    service.deactivate_product("P-002")
    assert product.is_active is False
    assert service.get_active_products() == []

    service.activate_product("P-002")
    assert len(service.get_active_products()) == 1


def test_product_service_errors():
    product = Product("P-003", "Box", 10, Category("Packaging"))
    service = ProductService()
    service.add_product(product)

    with pytest.raises(ValueError):
        service.add_product(product)

    with pytest.raises(ValueError):
        service.get_product("UNKNOWN")