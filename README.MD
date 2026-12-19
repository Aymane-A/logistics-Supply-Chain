# Logistics & Supply Chain Management System

## Overview

A Python-based Logistics and Supply Chain Management
System developed using Object-Oriented Programming (OOP).

The project aims to manage the main operations of a
logistics organization, including customers, products,
inventory, orders, finance, transportation and delivery.

## Project Objectives

- Manage customers and suppliers.
- Manage products and inventory.
- Handle purchase and sales orders.
- Generate and manage invoices.
- Track payments and financial transactions.
- Manage transportation and deliveries.
- Apply advanced Python OOP principles.

## Technologies

- Python
- Object-Oriented Programming (OOP)
- Dataclasses
- Enumerations (Enum)
- Type Hints
- Pytest
- Flask (planned for the web application phase)

## Project Architecture

```text
Logistics-Supply-Chain/
│
├── models/
│   ├── users.py
│   ├── products.py
│   ├── suppliers.py
│   ├── warehouse.py
│   ├── inventory.py
│   ├── purchases.py
│   ├── customers.py
│   ├── orders.py
│   ├── invoices.py
│   ├── finance.py
│   ├── transport.py
│   ├── delivery.py
│   └── notifications.py
│
├── services/
├── tests/
├── docs/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Team Organization

The project is divided into four modules:

| Member | Responsibility |
|---|---|
| Member 1 | User & Product Management |
| Member 2 | Warehouse & Inventory |
| Member 3 | Customer, Orders & Finance |
| Member 4 | Transport & Delivery |

## Installation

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

## Run Tests

```bash
python -m pytest -q
```

## Current Development Status

- UML class diagram: prepared.
- Project architecture: prepared.
- Customer and Address classes: implemented.
- SalesOrder and SalesOrderLine classes: implemented.
- Invoice and InvoiceLine classes: implemented.
- Finance module: implemented.
- Other modules: under development.

## Database

The initial version uses in-memory Python objects.
No database is currently implemented.

## Future Improvements

- Complete all domain modules.
- Integrate all team components.
- Develop a Flask web application.
- Implement persistent data storage.
- Add more comprehensive automated tests.

## Contributors

Developed collaboratively as an academic
Python Object-Oriented Programming project.