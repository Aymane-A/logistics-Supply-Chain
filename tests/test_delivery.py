from datetime import datetime

from models.transport import (
    TransportCompany,
    Vehicle,
    Driver,
    Route,
    RouteStop,
)

from models.delivery import (
    Shipment,
    ShipmentItem,
    Delivery,
    TrackingEvent,
    DeliveryProof,
)


def test_transport_company():
    company = TransportCompany(
        name="Fast Transport",
        phone="0612345678",
        email="contact@fasttransport.com",
        address="Tetouan",
    )

    assert company.name == "Fast Transport"
    assert company.phone == "0612345678"

    company.update_contact(
        phone="0622222222",
        email="new@fasttransport.com",
    )

    assert company.phone == "0622222222"
    assert company.email == "new@fasttransport.com"
    assert company.address == "Tetouan"


def test_vehicle():
    vehicle = Vehicle(
        registration_number="12345-A-6",
        vehicle_type="Truck",
        capacity=5000.0,
    )

    assert vehicle.registration_number == "12345-A-6"
    assert vehicle.capacity == 5000.0
    assert vehicle.available is True

    vehicle.mark_unavailable()
    assert vehicle.available is False

    vehicle.mark_available()
    assert vehicle.available is True


def test_driver():
    driver = Driver(
        first_name="Ahmed",
        last_name="Ali",
        phone="0612345678",
        license_number="DL123",
    )

    assert driver.first_name == "Ahmed"
    assert driver.license_number == "DL123"
    assert driver.get_full_name() == "Ahmed Ali"


def test_route_and_route_stop():
    stop1 = RouteStop(
        location="Martil",
        stop_order=1,
    )

    stop2 = RouteStop(
        location="Mdiq",
        stop_order=2,
    )

    route = Route(
        origin="Tetouan",
        destination="Tangier",
        distance=60.0,
    )

    route.add_stop(stop1)
    route.add_stop(stop2)

    assert route.origin == "Tetouan"
    assert route.destination == "Tangier"
    assert route.distance == 60.0

    assert len(route.stops) == 2
    assert route.stops[0].location == "Martil"
    assert route.stops[1].location == "Mdiq"
    assert route.stops[1].stop_order == 2

    route.remove_stop(stop2)

    assert len(route.stops) == 1
    assert route.stops[0] is stop1


def test_route_stop():
    stop = RouteStop(
        location="Martil",
        stop_order=1,
        )
    
    assert stop.location == "Martil"
    assert stop.stop_order == 1

    stop.update_stop(
        location="Mdiq",
        stop_order=2,
    )

    assert stop.location == "Mdiq"
    assert stop.stop_order == 2


def test_shipment():
    company = TransportCompany(
        "Fast Transport", "0612345678",
        "contact@fasttransport.com", "Tetouan"
    )

    vehicle = Vehicle("12345-A-6", "Truck", 5000.0)
    driver = Driver("Ahmed", "Ali", "0612345678", "DL123")
    route = Route("Tetouan", "Tangier", 60.0)

    item = ShipmentItem("PROD001", 10)
    assert item.product_id == "PROD001"
    assert item.quantity == 10

    item.update_quantity(15)
    assert item.quantity == 15

    shipment = Shipment(
        reference="SHIP001",
        transport_company=company,
        vehicle=vehicle,
        driver=driver,
        route=route,
    )

    shipment.add_item(item)

    assert shipment.reference == "SHIP001"
    assert shipment.transport_company is company
    assert shipment.vehicle is vehicle
    assert shipment.driver is driver
    assert shipment.route is route
    assert shipment.items == [item]
    shipment.remove_item(item)
    assert shipment.items == []

    shipment.add_item(item)
    assert shipment.items == [item]
    assert shipment.status == "Pending"
    shipment.update_status("In Transit")
    assert shipment.status == "In Transit"

    shipment.update_status("Delivered")
    assert shipment.status == "Delivered"


def test_delivery():
    company = TransportCompany(
        "Fast Transport", "0612345678",
        "contact@fasttransport.com", "Tetouan"
    )
    vehicle = Vehicle("12345-A-6", "Truck", 5000.0)
    driver = Driver("Ahmed", "Ali", "0612345678", "DL123")
    route = Route("Tetouan", "Tangier", 60.0)

    shipment = Shipment(
        "SHIP001", company, vehicle, driver, route
    )

    delivery = Delivery(
        reference="DEL001",
        shipment=shipment,
        customer_id="CUST001",
        address_id="ADDR001",
    )

    assert delivery.reference == "DEL001"
    assert delivery.shipment is shipment
    assert delivery.customer_id == "CUST001"
    assert delivery.address_id == "ADDR001"
    assert delivery.status == "Pending"
    
    delivery.update_status("In Transit")
    assert delivery.status == "In Transit"

    delivery.update_status("Delivered")
    assert delivery.status == "Delivered"



def test_tracking_event():
    company = TransportCompany(
        "Fast Transport", "0612345678",
        "contact@fasttransport.com", "Tetouan"
    )
    vehicle = Vehicle("12345-A-6", "Truck", 5000.0)
    driver = Driver("Ahmed", "Ali", "0612345678", "DL123")
    route = Route("Tetouan", "Tangier", 60.0)

    shipment = Shipment("SHIP001", company, vehicle, driver, route)

    event = TrackingEvent(
        shipment=shipment,
        description="Shipment dispatched",
        location="Tetouan",
        event_date=datetime.now(),
    )

    shipment.add_tracking_event(event)

    assert event.shipment is shipment
    assert event.description == "Shipment dispatched"
    assert len(shipment.tracking_events) == 1
    assert shipment.tracking_events[0] is event


def test_delivery_proof():
    company = TransportCompany(
        "Fast Transport", "0612345678",
        "contact@fasttransport.com", "Tetouan"
    )
    vehicle = Vehicle("12345-A-6", "Truck", 5000.0)
    driver = Driver("Ahmed", "Ali", "0612345678", "DL123")
    route = Route("Tetouan", "Tangier", 60.0)

    shipment = Shipment("SHIP001", company, vehicle, driver, route)

    delivery = Delivery(
        "DEL001", shipment, "CUST001", "ADDR001"
    )

    proof = DeliveryProof(
        delivery=delivery,
        received_by="Mohamed",
        proof_description="Package received",
        proof_date=datetime.now(),
    )

    assert proof.delivery is delivery
    assert proof.received_by == "Mohamed"
    assert proof.proof_description == "Package received"
    assert isinstance(proof.proof_date, datetime)


if __name__ == "__main__":
    test_transport_company()
    test_vehicle()
    test_driver()
    test_route_and_route_stop()
    test_route_stop()
    test_shipment()
    test_delivery()
    test_tracking_event()
    test_delivery_proof()

    print("All delivery and transport tests passed!")
