import pytest
from datetime import datetime
from models.inventory import (Inventory, MovementType, ReservationStatus, )
from services.inventory_service import InventoryService


@pytest.fixture
def service():
    return InventoryService()


@pytest.fixture
def inventory():
    return Inventory(
        id=1,
        product_id=100,
        storage_location_id=10,
        quantity=50,
        reserved_quantity=0,
        minimum_quantity=10,
    )


@pytest.fixture
def destination_inventory():
    return Inventory(
        id=2,
        product_id=100,
        storage_location_id=20,
        quantity=20,
        reserved_quantity=0,
        minimum_quantity=5,
    )

# INVENTORY MANAGEMENT
def test_add_inventory(service, inventory):
    service.add_inventory(inventory)

    assert service.get_inventory(1) == inventory
    assert len(service.get_all_inventories()) == 1


def test_add_duplicate_inventory(service, inventory):
    service.add_inventory(inventory)

    with pytest.raises(ValueError):
        service.add_inventory(inventory)


def test_add_inventory_with_invalid_quantity(service):
    invalid_inventory = Inventory(
        id=3,
        product_id=100,
        storage_location_id=10,
        quantity=-5,
        reserved_quantity=0,
        minimum_quantity=10,
    )

    with pytest.raises(ValueError):
        service.add_inventory(invalid_inventory)


def test_get_nonexistent_inventory(service):
    with pytest.raises(ValueError):
        service.get_inventory(999)


def test_get_product_inventory(service, inventory, destination_inventory):
    service.add_inventory(inventory)
    service.add_inventory(destination_inventory)

    result = service.get_product_inventory(100)

    assert len(result) == 2


def test_get_location_inventory(service, inventory, destination_inventory):
    service.add_inventory(inventory)
    service.add_inventory(destination_inventory)

    result = service.get_location_inventory(10)

    assert len(result) == 1
    assert result[0].id == 1

# STOCK MOVEMENTS
def test_receive_stock(service, inventory):
    service.add_inventory(inventory)

    movement = service.receive_stock(1, 30)

    assert inventory.quantity == 80
    assert movement.movement_type == MovementType.IN
    assert movement.quantity == 30
    assert len(service.get_movements()) == 1


def test_issue_stock(service, inventory):
    service.add_inventory(inventory)

    movement = service.issue_stock(1, 15)

    assert inventory.quantity == 35
    assert movement.movement_type == MovementType.OUT


def test_issue_stock_insufficient_quantity(service, inventory):
    service.add_inventory(inventory)

    with pytest.raises(ValueError):
        service.issue_stock(1, 60)

    assert inventory.quantity == 50
    assert len(service.get_movements()) == 0


def test_receive_invalid_quantity(service, inventory):
    service.add_inventory(inventory)

    with pytest.raises(ValueError):
        service.receive_stock(1, -5)

    assert inventory.quantity == 50
    assert len(service.get_movements()) == 0


def test_transfer_stock(
    service,
    inventory,
    destination_inventory,
):
    service.add_inventory(inventory)
    service.add_inventory(destination_inventory)

    movement = service.transfer_stock(1, 2, 10)

    assert inventory.quantity == 40
    assert destination_inventory.quantity == 30
    assert movement.movement_type == MovementType.TRANSFER
    assert len(service.get_movements()) == 1


def test_transfer_different_products(service, inventory):
    other_inventory = Inventory(
        id=2,
        product_id=200,
        storage_location_id=20,
        quantity=10,
        reserved_quantity=0,
        minimum_quantity=2,
    )

    service.add_inventory(inventory)
    service.add_inventory(other_inventory)

    with pytest.raises(ValueError):
        service.transfer_stock(1, 2, 5)

    assert inventory.quantity == 50
    assert other_inventory.quantity == 10


def test_transfer_insufficient_stock(
    service,
    inventory,
    destination_inventory,
):
    service.add_inventory(inventory)
    service.add_inventory(destination_inventory)

    with pytest.raises(ValueError):
        service.transfer_stock(1, 2, 100)

    assert inventory.quantity == 50
    assert destination_inventory.quantity == 20
    assert len(service.get_movements()) == 0

# STOCK RESERVATIONS
def test_create_reservation(service, inventory):
    service.add_inventory(inventory)

    reservation = service.create_reservation(1, 500, 10)

    assert reservation.quantity == 10
    assert reservation.status == ReservationStatus.PENDING
    assert inventory.reserved_quantity == 0


def test_confirm_reservation(service, inventory):
    service.add_inventory(inventory)

    reservation = service.create_reservation(1, 500, 10)
    service.confirm_reservation(reservation.id)

    assert reservation.status == ReservationStatus.CONFIRMED
    assert inventory.reserved_quantity == 10
    assert inventory.get_available_quantity() == 40


def test_cancel_pending_reservation(service, inventory):
    service.add_inventory(inventory)

    reservation = service.create_reservation(1, 500, 10)
    service.cancel_reservation(reservation.id)

    assert reservation.status == ReservationStatus.CANCELLED
    assert inventory.reserved_quantity == 0


def test_cancel_confirmed_reservation(service, inventory):
    service.add_inventory(inventory)

    reservation = service.create_reservation(1, 500, 10)
    service.confirm_reservation(reservation.id)
    service.cancel_reservation(reservation.id)

    assert reservation.status == ReservationStatus.CANCELLED
    assert inventory.reserved_quantity == 0


def test_release_reservation(service, inventory):
    service.add_inventory(inventory)

    reservation = service.create_reservation(1, 500, 10)
    service.confirm_reservation(reservation.id)
    service.release_reservation(reservation.id)

    assert reservation.status == ReservationStatus.RELEASED
    assert inventory.reserved_quantity == 0


def test_create_reservation_insufficient_stock(service, inventory):
    service.add_inventory(inventory)

    with pytest.raises(ValueError):
        service.create_reservation(1, 500, 100)

    assert inventory.reserved_quantity == 0


def test_get_nonexistent_reservation(service):
    with pytest.raises(ValueError):
        service.get_reservation(999)


# =========================
# STOCK ALERTS
# =========================

def test_get_low_stock(service):
    low_inventory = Inventory(
        id=1,
        product_id=100,
        storage_location_id=10,
        quantity=5,
        reserved_quantity=0,
        minimum_quantity=10,
    )

    normal_inventory = Inventory(
        id=2,
        product_id=200,
        storage_location_id=20,
        quantity=50,
        reserved_quantity=0,
        minimum_quantity=10,
    )

    service.add_inventory(low_inventory)
    service.add_inventory(normal_inventory)

    result = service.get_low_stock()

    assert len(result) == 1
    assert result[0].id == 1


def test_confirm_reservation_twice(service, inventory):
    service.add_inventory(inventory)

    reservation = service.create_reservation(1, 500, 10)

    service.confirm_reservation(reservation.id)

    with pytest.raises(ValueError):
        service.confirm_reservation(reservation.id)

    assert inventory.reserved_quantity == 10


def test_release_pending_reservation(service, inventory):
    service.add_inventory(inventory)

    reservation = service.create_reservation(1, 500, 10)

    with pytest.raises(ValueError):
        service.release_reservation(reservation.id)

    assert inventory.reserved_quantity == 0


def test_transfer_to_same_inventory(service, inventory):
    service.add_inventory(inventory)

    with pytest.raises(ValueError):
        service.transfer_stock(1, 1, 5)

    assert inventory.quantity == 50


def test_transfer_zero_quantity(
    service, inventory, destination_inventory
):
    service.add_inventory(inventory)
    service.add_inventory(destination_inventory)

    with pytest.raises(ValueError):
        service.transfer_stock(1, 2, 0)

    assert inventory.quantity == 50
    assert destination_inventory.quantity == 20
