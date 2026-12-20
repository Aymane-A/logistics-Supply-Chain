from models.suppliers import Supplier, SupplierContact
from services.supplier_service import SupplierService


def test_supplier_manages_contacts() -> None:
    supplier = Supplier("Atlas Supplies")
    contact = SupplierContact("Nadia", "Idrissi", "NADIA@ATLAS.COM", phone="0600000000")

    supplier.add_contact(contact)

    assert supplier.contacts == [contact]
    assert contact.full_name == "Nadia Idrissi"

    supplier.remove_contact(contact)
    assert supplier.contacts == []

def test_supplier_service():
    supplier = Supplier("Atlas Supplies")
    service = SupplierService()

    service.add_supplier(supplier)

    assert service.get_supplier("Atlas Supplies") == supplier
    assert len(service.get_all_suppliers()) == 1

    service.deactivate_supplier("Atlas Supplies")
    assert supplier.is_active is False
    assert service.get_active_suppliers() == []

    service.activate_supplier("Atlas Supplies")
    assert len(service.get_active_suppliers()) == 1


def test_supplier_service_errors():
    supplier = Supplier("Atlas Supplies")
    service = SupplierService()

    service.add_supplier(supplier)

    import pytest

    with pytest.raises(ValueError):
        service.add_supplier(supplier)

    with pytest.raises(ValueError):
        service.get_supplier("Unknown Supplier")
