from dataclasses import dataclass, field


@dataclass
class TransportCompany:
    name: str
    phone: str
    email: str
    address: str

    def update_contact(self, phone: str, email: str) -> None:
        self.phone = phone
        self.email = email


@dataclass
class Vehicle:
    registration_number: str
    vehicle_type: str
    capacity: float
    available: bool = True

    def mark_unavailable(self) -> None:
        self.available = False

    def mark_available(self) -> None:
        self.available = True


@dataclass
class Driver:
    first_name: str
    last_name: str
    phone: str
    license_number: str

    def get_full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


@dataclass
class Route:
    origin: str
    destination: str
    distance: float
    stops: list["RouteStop"] = field(default_factory=list)

    def add_stop(self, stop: "RouteStop") -> None:
        if stop not in self.stops:
            self.stops.append(stop)

    def remove_stop(self, stop: "RouteStop") -> None:
        if stop in self.stops:
            self.stops.remove(stop)


@dataclass
class RouteStop:
    location: str
    stop_order: int

    def update_stop(self, location: str, stop_order: int) -> None:
        self.location = location
        self.stop_order = stop_order
