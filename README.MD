# Logistics & Supply Chain Management System

## 1. Project Overview

A Python-based Logistics & Supply Chain Management System developed as an academic project using Object-Oriented Programming (OOP).

The application represents the main operations of a logistics organization, including customer management, products, inventory, orders, purchases, transportation, delivery and financial operations.

The project focuses on applying Python OOP concepts and building a simple REST API using Flask.

## 2. Project Objectives

- Manage users, customers and suppliers.
- Manage products and inventory.
- Handle purchase and sales orders.
- Manage warehouses and deliveries.
- Generate and manage invoices.
- Track payments and financial transactions.
- Manage transportation resources.
- Apply Object-Oriented Programming principles.

## 3. Technologies

- Python 3
- Object-Oriented Programming (OOP)
- Dataclasses
- Enumerations (Enum)
- Type Hints
- Flask
- REST API
- Pytest

## 4. Project Architecture

The project is organized into three main parts:

### Models

The `models/` directory contains the main classes representing the system entities.

Examples:
- Product
- User
- Supplier
- Customer
- SalesOrder
- Invoice
- Vehicle
- Warehouse

### Services

The `services/` directory contains the classes responsible for managing operations on these objects.

Examples:
- ProductService
- UserService
- SupplierService
- InventoryService
- OrderService
- FinanceService

### Tests

The `tests/` directory contains automated tests used to verify the behavior of models, services and Flask API endpoints.

### Project Structure

```text
Logistics-Supply-Chain/
│
├── models/
│   ├── users.py
│   ├── products.py
│   ├── suppliers.py
│   ├── customers.py
│   ├── warehouse.py
│   ├── inventory.py
│   ├── purchases.py
│   ├── orders.py
│   ├── invoices.py
│   ├── finance.py
│   ├── transport.py
│   ├── delivery.py
│   └── notifications.py
│
├── services/
│   ├── product_service.py
│   ├── user_service.py
│   ├── supplier_service.py
│   ├── inventory_service.py
│   ├── order_service.py
│   ├── purchase_service.py
│   ├── warehouse_service.py
│   ├── shipment_service.py
│   ├── invoice_service.py
│   ├── finance_service.py
│   ├── notification_service.py
│   └── transport_service.py
│
├── tests/
│   ├── test_products.py
│   ├── test_users.py
│   ├── test_suppliers.py
│   ├── test_transport.py
│   └── ...
│
├── docs/
│   └── UML class diagrams
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Main OOP Concepts

The project demonstrates several Python concepts:

- **Classes and Objects:** Represent real-world entities such as products, customers and orders.
- **Dataclasses:** Simplify the creation of classes used to store data.
- **Encapsulation:** Organize data and related methods inside classes.
- **Inheritance:** Reuse common attributes and methods where appropriate.
- **Enums:** Define fixed values such as order statuses and payment methods.
- **Type Hints:** Make the code easier to understand and maintain.

## 6. Flask API

Flask is used to expose some application operations through HTTP endpoints.

### Available Routes

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application status |
| GET | `/api/modules` | List application modules |
| GET | `/api/products` | Get all products |
| POST | `/api/products` | Add a product |
| GET | `/api/users` | Get all users |
| POST | `/api/users` | Add a user |
| GET | `/api/suppliers` | Get all suppliers |
| POST | `/api/suppliers` | Add a supplier |
| GET | `/api/vehicles` | Get all vehicles |
| GET | `/api/drivers` | Get all drivers |
| GET | `/api/routes` | Get all routes |

### Example: Add a Product

Request:

```json
{
    "sku": "P001",
    "name": "Laptop",
    "price": 7500,
    "category": "Electronics"
}
```

Endpoint:

```text
POST /api/products
```

## 7. Installation

Clone the repository:

```bash
git clone https://github.com/Aymane-A/logistics-Supply-Chain.git
cd Logistics-Supply-Chain
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 8. Run the Application

Start the Flask application:

```bash
python main.py
```

The application will be available at:

```text
http://127.0.0.1:5000
```

## 9. Run Tests

Run all automated tests:

```bash
python -m pytest -v
```

Run API tests only:

```bash
python -m pytest tests/test_api.py -v
```

**Current test status:** 78 tests passed.

## 10. Database

The current implementation uses in-memory Python objects for storing application data.

No persistent database is currently implemented. Data stored in memory is reset when the application restarts.

## 11. Team Organization

The project is divided into four modules:

| Member | Responsibility |
|---|---|
| Member 1 | User & Product Management |
| Member 2 | Warehouse & Inventory |
| Member 3 | Customer, Orders & Finance |
| Member 4 | Transport & Delivery |

## 12. Current Development Status

- Project architecture: implemented.
- UML class diagrams: prepared.
- Domain models: implemented.
- Service classes: implemented.
- Unit tests: implemented.
- Flask application: implemented.
- Basic REST API endpoints: implemented.
- Automated tests: 78 passing.

## 13. Future Improvements

- Add more Flask API endpoints.
- Improve API input validation and error handling.
- Implement persistent data storage.
- Extend automated API testing.
- Improve application integration across all modules.

## Contributors

Developed collaboratively as an academic Python Object-Oriented Programming project.