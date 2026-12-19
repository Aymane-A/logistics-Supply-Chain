from decimal import Decimal

import pytest

from models.products import Category, Product


def test_product_normalizes_sku_and_price() -> None:
    product = Product(" p-001 ", "Box", 12.5, Category("Packaging"))

    assert product.sku == "P-001"
    assert product.price == Decimal("12.5")
    assert product.label == "P-001 - Box"


def test_product_rejects_negative_price() -> None:
    with pytest.raises(ValueError):
        Product("P-001", "Box", -1, Category("Packaging"))
