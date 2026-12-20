from models.transport import TransportCompany, Vehicle, Driver, Route

class TransportService:

    def __init__(self):
        self.companies = {}
        self.vehicles = {}
        self.drivers = {}
        self.routes = {}

    def add_company(self, company: TransportCompany):
        self.companies[company.name] = company

    def add_vehicle(self, vehicle: Vehicle):
        self.vehicles[vehicle.registration_number] = vehicle

    def add_driver(self, driver: Driver):
        self.drivers[driver.license_number] = driver

    def add_route(self, route: Route):
        key = route.origin + "-" + route.destination
        self.routes[key] = route

    def get_all_vehicles(self):
        return list(self.vehicles.values())

    def get_available_vehicles(self):
        result = []

        for vehicle in self.vehicles.values():
            if vehicle.available:
                result.append(vehicle)

        return result

    def get_all_drivers(self):
        return list(self.drivers.values())

    def get_all_routes(self):
        return list(self.routes.values())