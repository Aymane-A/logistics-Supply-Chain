from datetime import datetime

from models.transport import (
    TransportCompany, Vehicle, Driver, Route, RouteStop
)
from models.delivery import (
    Shipment, ShipmentItem, Delivery, TrackingEvent, DeliveryProof
)
from services.shipment_service import ShipmentService

from services.transport_service import TransportService


def create_shipment():

    company = TransportCompany(
        "Transport Maroc", "0600000000",
        "transport@test.com", "Tetouan"
    )

    vehicle = Vehicle("12345-A-1", "Truck", 1000)

    driver = Driver("Ali", "Amrani", "0600000000", "LIC123")

    route = Route("Tetouan", "Tangier", 60)

    return Shipment("SH001", company, vehicle, driver, route)


def test_transport_models():

    company = TransportCompany(
        "Transport Maroc", "0600000000",
        "transport@test.com", "Tetouan"
    )

    company.update_contact("0611111111", "new@test.com")
    assert company.phone == "0611111111"

    vehicle = Vehicle("12345-A-1", "Truck", 1000)
    vehicle.mark_unavailable()
    assert vehicle.available is False

    vehicle.mark_available()
    assert vehicle.available is True

    driver = Driver("Ali", "Amrani", "0600000000", "LIC123")
    assert driver.get_full_name() == "Ali Amrani"

    route = Route("Tetouan", "Tangier", 60)
    stop = RouteStop("Martil", 1)

    route.add_stop(stop)
    assert len(route.stops) == 1

    route.remove_stop(stop)
    assert len(route.stops) == 0


def test_delivery_models():

    shipment = create_shipment()

    item = ShipmentItem("P001", 10)
    shipment.add_item(item)

    assert len(shipment.items) == 1

    item.update_quantity(15)
    assert item.quantity == 15

    shipment.update_status("In Transit")
    assert shipment.status == "In Transit"

    event = TrackingEvent(
        shipment, "Shipment started", "Tetouan", datetime.now()
    )

    shipment.add_tracking_event(event)
    assert len(shipment.tracking_events) == 1

    delivery = Delivery("DEL001", shipment, "C001", "A001")
    delivery.update_status("Delivered")

    assert delivery.status == "Delivered"

    proof = DeliveryProof(
        delivery, "Ali", "Package received", datetime.now()
    )

    assert proof.received_by == "Ali"


def test_shipment_service():

    service = ShipmentService()
    shipment = create_shipment()

    service.add_shipment(shipment)

    assert service.get_shipment("SH001") == shipment
    assert len(service.get_all_shipments()) == 1

    item = ShipmentItem("P001", 5)
    service.add_item("SH001", item)

    assert len(shipment.items) == 1

    service.update_shipment_status("SH001", "In Transit")
    assert shipment.status == "In Transit"

    delivery = Delivery("DEL001", shipment, "C001", "A001")
    service.add_delivery(delivery)

    assert service.get_delivery("DEL001") == delivery
    assert len(service.get_all_deliveries()) == 1

    service.update_delivery_status("DEL001", "Delivered")
    assert delivery.status == "Delivered"


def test_shipment_service_errors():

    service = ShipmentService()

    try:
        service.get_shipment("UNKNOWN")
        assert False
    except ValueError:
        assert True

    try:
        service.get_delivery("UNKNOWN")
        assert False
    except ValueError:
        assert True

    shipment = create_shipment()
    service.add_shipment(shipment)

    try:
        service.add_shipment(shipment)
        assert False
    except ValueError:
        assert True

def test_transport_service():

    service = TransportService()

    company = TransportCompany(
        "Transport Maroc",
        "0600000000",
        "transport@test.com",
        "Tetouan"
    )

    vehicle = Vehicle("12345-A-1", "Truck", 1000)
    driver = Driver("Ali", "Amrani", "0600000000", "LIC123")
    route = Route("Tetouan", "Tangier", 60)

    service.add_company(company)
    service.add_vehicle(vehicle)
    service.add_driver(driver)
    service.add_route(route)

    assert len(service.companies) == 1
    assert len(service.get_all_vehicles()) == 1
    assert len(service.get_all_drivers()) == 1
    assert len(service.get_all_routes()) == 1

    vehicle.mark_unavailable()

    assert len(service.get_available_vehicles()) == 0