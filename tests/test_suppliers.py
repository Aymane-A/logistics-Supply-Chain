from models.suppliers import Supplier, SupplierContact


def test_supplier_manages_contacts() -> None:
    supplier = Supplier("Atlas Supplies")
    contact = SupplierContact("Nadia", "Idrissi", "NADIA@ATLAS.COM", phone="0600000000")

    supplier.add_contact(contact)

    assert supplier.contacts == [contact]
    assert contact.full_name == "Nadia Idrissi"

    supplier.remove_contact(contact)
    assert supplier.contacts == []
