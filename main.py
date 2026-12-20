from flask import Flask, jsonify
from flask import request

from services.order_service import OrderService
from services.purchase_service import PurchaseService
from services.inventory_service import InventoryService
from services.warehouse_service import WarehouseService
from services.shipment_service import ShipmentService
from services.invoice_service import InvoiceService
from services.finance_service import FinanceService
from services.notification_service import NotificationService
from models.products import Product, Category
from services.product_service import ProductService
from models.users import User
from services.user_service import UserService
from models.suppliers import Supplier
from services.supplier_service import SupplierService
from services.transport_service import TransportService


# Create Flask application
app = Flask(__name__)

# Initialize services
order_service = OrderService()
purchase_service = PurchaseService()
inventory_service = InventoryService()
warehouse_service = WarehouseService()
shipment_service = ShipmentService()
invoice_service = InvoiceService()
finance_service = FinanceService()
notification_service = NotificationService()
product_service = ProductService()
user_service = UserService()
supplier_service = SupplierService()
transport_service = TransportService()


# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Logistics & Supply Chain Management System",
        "status": "Application is running"
    })


# Get application modules
@app.route("/api/modules")
def get_modules():
    return jsonify({
        "modules": [
            "Users",
            "Products",
            "Suppliers",
            "Customers",
            "Orders",
            "Purchases",
            "Inventory",
            "Warehouse",
            "Transport",
            "Delivery",
            "Invoices",
            "Finance",
            "Notifications"
        ]
    })


# Get all products
@app.route("/api/products", methods=["GET"])
def get_products():

    products = product_service.get_all_products()

    result = []

    for product in products:
        result.append({
            "sku": product.sku,
            "name": product.name,
            "price": float(product.price),
            "category": product.category.name
        })

    return jsonify(result)


# Add a new product

@app.route("/api/products", methods=["POST"])
def add_product():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    required_fields = ["sku", "name", "price", "category"]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"Missing field: {field}"
            }), 400

    try:
        category = Category(data["category"])

        product = Product(
            sku=data["sku"],
            name=data["name"],
            price=data["price"],
            category=category
        )

        product_service.add_product(product)

        return jsonify({
            "message": "Product added successfully"
        }), 201

    except (ValueError, TypeError) as error:
        return jsonify({"error": str(error)}), 400



# Get all users
@app.route("/api/users", methods=["GET"])
def get_users():

    users = user_service.get_all_users()

    result = []

    for user in users:
        result.append({
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
            "is_active": user.is_active
        })

    return jsonify(result)


# Add a new user
@app.route("/api/users", methods=["POST"])
def add_user():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON data is required"}), 400

    required_fields = ["first_name", "last_name", "email", "password"]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    try:
        user = User(
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
            password=data["password"]
        )

        user_service.add_user(user)

        return jsonify({
            "message": "User added successfully"
        }), 201

    except (ValueError, TypeError, AttributeError) as error:
        return jsonify({"error": str(error)}), 400


# Get all suppliers
@app.route("/api/suppliers", methods=["GET"])
def get_suppliers():

    suppliers = supplier_service.get_all_suppliers()

    result = []

    for supplier in suppliers:
        result.append({
            "name": supplier.name,
            "email": supplier.email,
            "phone": supplier.phone,
            "address": supplier.address,
            "is_active": supplier.is_active
        })

    return jsonify(result)


# Add a supplier
@app.route("/api/suppliers", methods=["POST"])
def add_supplier():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON data is required"}), 400

    if "name" not in data:
        return jsonify({"error": "Missing field: name"}), 400

    try:
        supplier = Supplier(
            name=data["name"],
            email=data.get("email", ""),
            phone=data.get("phone", ""),
            address=data.get("address", "")
        )

        supplier_service.add_supplier(supplier)

        return jsonify({
            "message": "Supplier added successfully"
        }), 201

    except (ValueError, TypeError, AttributeError) as error:
        return jsonify({"error": str(error)}), 400

# Get all vehicles
@app.route("/api/vehicles", methods=["GET"])
def get_vehicles():

    vehicles = transport_service.get_all_vehicles()

    result = []

    for vehicle in vehicles:
        result.append({
            "registration_number": vehicle.registration_number,
            "available": vehicle.available
        })

    return jsonify(result)

@app.route("/api/drivers", methods=["GET"])
def get_drivers():

    drivers = transport_service.get_all_drivers()

    result = []

    for driver in drivers:
        result.append({
            "license_number": driver.license_number
        })

    return jsonify(result)

@app.route("/api/routes", methods=["GET"])
def get_routes():

    routes = transport_service.get_all_routes()

    result = []

    for route in routes:
        result.append({
            "origin": route.origin,
            "destination": route.destination
        })

    return jsonify(result)


# Run application
if __name__ == "__main__":
    app.run(debug=True)
