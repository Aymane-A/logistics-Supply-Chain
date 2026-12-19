from models.customers import Customer, Address, AddressType

def test_customer():
    customer = Customer(
        1, "Ali", "Amrani", "ali.amrani@example.com", "0612345678"
    )

    address = Address(
        1, "123 Main St", "Casablanca", "20000", "Morocco", AddressType.BOTH,
    )

    customer.addresses.append(address)

    assert customer.full_name == "Ali Amrani"
    assert customer.remove_address(1) is True

    customer.deactivate()
    assert customer.can_place_order() is False

    customer.activate()
    assert customer.can_place_order() is True

    print("All tests passed successfully.")

if __name__ == "__main__":
    test_customer()