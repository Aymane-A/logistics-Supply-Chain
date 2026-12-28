from models.warehouse import Warehouse, StorageLocation
from services.warehouse_service import WarehouseService


def test_warehouse():

    warehouse = Warehouse(
        id=1,
        name="Main Warehouse",
        address="Tetouan",
        capacity=1000
    )

    location = StorageLocation(
        id=1,
        code="A1",
        description="Storage Area A1",
        capacity=100
    )

    warehouse.add_location(location)

    assert len(warehouse.get_inventory()) == 1
    assert warehouse.get_inventory()[0] == location


def test_warehouse_service():

    service = WarehouseService()

    warehouse = Warehouse(
        id=1,
        name="Main Warehouse",
        address="Tetouan",
        capacity=1000
    )

    service.add_warehouse(warehouse)

    assert service.get_warehouse(1) == warehouse
    assert len(service.get_all_warehouses()) == 1

    location = StorageLocation(
        id=1,
        code="A1",
        description="Storage Area A1",
        capacity=100
    )

    service.add_location(1, location)

    assert len(service.get_locations(1)) == 1

    service.remove_location(1, 1)

    assert len(service.get_locations(1)) == 0


def test_warehouse_errors():

    service = WarehouseService()

    try:
        service.get_warehouse(99)
        assert False
    except ValueError:
        assert True

    warehouse = Warehouse(
        id=1,
        name="Main Warehouse",
        address="Tetouan",
        capacity=1000
    )

    service.add_warehouse(warehouse)

    try:
        service.add_warehouse(warehouse)
        assert False
    except ValueError:
        assert True

    try:
        service.remove_location(1, 99)
        assert False
    except ValueError:
        assert True