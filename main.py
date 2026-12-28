from flask import Flask, jsonify, request, render_template, redirect, url_for
from decimal import Decimal

from models.customers import Customer
from models.orders import SalesOrder, SalesOrderLine
from services.customer_service import CustomerService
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
from models.inventory import Inventory
from demo_data import (
    DEMO_STATS,
    MONTHLY_ORDERS,
    INVENTORY_CATEGORIES,
    RECENT_ORDERS
)

# Create Flask application
app = Flask(__name__)

# Initialize services
order_service = OrderService()
customer_service = CustomerService()
purchase_service = PurchaseService()
inventory_service = InventoryService(
    data_file="data/inventory.json"
)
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


# =========================
# WEB INTERFACE
# =========================

# Dashboard page
@app.route("/dashboard")
def dashboard():
    return render_template(
        "dashboard.html",
        products_count=len(product_service.get_all_products()),
        suppliers_count=len(supplier_service.get_all_suppliers()),
        users_count=len(user_service.get_all_users()),
        demo_stats=DEMO_STATS,
        monthly_orders=MONTHLY_ORDERS,
        inventory_categories=INVENTORY_CATEGORIES,
        recent_orders=RECENT_ORDERS
    )


# Products page
@app.route("/products", methods=["GET", "POST"])
def products_page():

    if request.method == "POST":
        try:
            category = Category(request.form.get("category", ""))

            product = Product(
                sku=request.form.get("sku", ""),
                name=request.form.get("name", ""),
                price=request.form.get("price", ""),
                category=category
            )

            product_service.add_product(product)

            return redirect(url_for(
                "products_page",
                message="Product added successfully"
            ))

        except (ValueError, TypeError, AttributeError) as error:
            return render_template(
                "products.html",
                products=product_service.get_all_products(),
                error=str(error),
                message=None
            )

    return render_template(
        "products.html",
        products=product_service.get_all_products(),
        message=request.args.get("message"),
        error=None
    )


# Suppliers page
@app.route("/suppliers", methods=["GET", "POST"])
def suppliers_page():

    if request.method == "POST":
        try:
            supplier = Supplier(
                name=request.form.get("name", ""),
                email=request.form.get("email", ""),
                phone=request.form.get("phone", ""),
                address=request.form.get("address", "")
            )

            supplier_service.add_supplier(supplier)

            return redirect(url_for(
                "suppliers_page",
                message="Supplier added successfully"
            ))

        except (ValueError, TypeError, AttributeError) as error:
            return render_template(
                "suppliers.html",
                suppliers=supplier_service.get_all_suppliers(),
                error=str(error),
                message=None
            )

    return render_template(
        "suppliers.html",
        suppliers=supplier_service.get_all_suppliers(),
        message=request.args.get("message"),
        error=None
    )


# Users page
@app.route("/users")
def users_page():
    return render_template(
        "users.html",
        users=user_service.get_all_users()
    )

@app.route("/orders", methods=["GET", "POST"])
def orders_page():

    if request.method == "POST":
        try:
            first_name = request.form.get("first_name", "").strip()
            last_name = request.form.get("last_name", "").strip()
            email = request.form.get("email", "").strip()
            phone = request.form.get("phone", "").strip()

            quantity = int(request.form.get("quantity", 0))
            unit_price = Decimal(request.form.get("unit_price", "0"))

            customer_id = len(customer_service.get_all_customers()) + 1
            order_id = len(order_service.get_all_orders()) + 1

            customer = Customer(
                customer_id=customer_id,
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone
            )

            line = SalesOrderLine(
                line_id=1,
                quantity=quantity,
                unit_price=unit_price
            )

            order = SalesOrder(
                order_id=order_id,
                order_number=f"ORD-{order_id:04d}",
                customer=customer,
                notes=request.form.get("notes", ""),
                lines=[line]
            )

            customer_service.add_customer(customer)
            order_service.create_order(order)

            return redirect(
                url_for(
                    "orders_page",
                    message="Order created successfully."
                )
            )

        except (ValueError, TypeError, ArithmeticError) as error:
            return render_template(
                "orders.html",
                orders=order_service.get_all_orders(),
                error=str(error),
                message=None
            )

    return render_template(
        "orders.html",
        orders=order_service.get_all_orders(),
        message=request.args.get("message"),
        error=None
    )

@app.route("/orders/<int:order_id>/confirm", methods=["POST"])
def confirm_order_page(order_id):
    try:
        order_service.confirm_order(order_id)

        return redirect(
            url_for(
                "orders_page",
                message="Order confirmed successfully."
            )
        )

    except ValueError as error:
        return render_template(
            "orders.html",
            orders=order_service.get_all_orders(),
            error=str(error),
            message=None
        )


@app.route("/orders/<int:order_id>/cancel", methods=["POST"])
def cancel_order_page(order_id):
    try:
        order_service.cancel_order(order_id)

        return redirect(
            url_for(
                "orders_page",
                message="Order cancelled successfully."
            )
        )

    except ValueError as error:
        return render_template(
            "orders.html",
            orders=order_service.get_all_orders(),
            error=str(error),
            message=None
        )

@app.route("/customers", methods=["GET", "POST"])
def customers_page():

    if request.method == "POST":
        try:
            customer = Customer(
                customer_id=len(customer_service.get_all_customers()) + 1,
                first_name=request.form.get("first_name", ""),
                last_name=request.form.get("last_name", ""),
                email=request.form.get("email", ""),
                phone=request.form.get("phone", "")
            )

            customer_service.add_customer(customer)

            return redirect(
                url_for(
                    "customers_page",
                    message="Customer added successfully."
                )
            )

        except (ValueError, TypeError) as error:
            return render_template(
                "customers.html",
                customers=customer_service.get_all_customers(),
                error=str(error),
                message=None
            )

    return render_template(
        "customers.html",
        customers=customer_service.get_all_customers(),
        message=request.args.get("message"),
        error=None
    )

@app.route("/inventory", methods=["GET", "POST"])
def inventory_page():

    if request.method == "POST":
        try:
            inventories = inventory_service.get_all_inventories()

            inventory = Inventory(
                id=max((item.id for item in inventories), default=0) + 1,
                product_id=int(request.form["product_id"]),
                storage_location_id=int(request.form["location_id"]),
                quantity=int(request.form["quantity"]),
                reserved_quantity=0,
                minimum_quantity=int(request.form["minimum_quantity"])
            )

            inventory_service.add_inventory(inventory)

            return redirect(
                url_for(
                    "inventory_page",
                    message="Inventory added successfully."
                )
            )

        except (ValueError, TypeError, KeyError) as error:
            return render_template(
                "inventory.html",
                inventories=inventory_service.get_all_inventories(),
                low_stock=inventory_service.get_low_stock(),
                total_stock=sum(
                    item.quantity
                    for item in inventory_service.get_all_inventories()
                ),
                error=str(error),
                message=None
            )

    inventories = inventory_service.get_all_inventories()

    return render_template(
        "inventory.html",
        inventories=inventories,
        low_stock=inventory_service.get_low_stock(),
        total_stock=sum(item.quantity for item in inventories),
        message=request.args.get("message"),
        error=None
    )

@app.route("/movements")
def movements_page():
    return render_template(
        "movements.html",
        movements=inventory_service.get_movements(),
        message=request.args.get("message"),
        error=None
    )


@app.route("/movements/receive", methods=["POST"])
def receive_stock_page():
    try:
        inventory_service.receive_stock(
            inventory_id=int(request.form["inventory_id"]),
            quantity=int(request.form["quantity"])
        )

        return redirect(url_for(
            "movements_page",
            message="Stock received successfully."
        ))

    except (ValueError, TypeError, KeyError) as error:
        return render_template(
            "movements.html",
            movements=inventory_service.get_movements(),
            error=str(error),
            message=None
        )


@app.route("/movements/issue", methods=["POST"])
def issue_stock_page():
    try:
        inventory_service.issue_stock(
            inventory_id=int(request.form["inventory_id"]),
            quantity=int(request.form["quantity"])
        )

        return redirect(url_for(
            "movements_page",
            message="Stock issued successfully."
        ))

    except (ValueError, TypeError, KeyError) as error:
        return render_template(
            "movements.html",
            movements=inventory_service.get_movements(),
            error=str(error),
            message=None
        )


@app.route("/movements/transfer", methods=["POST"])
def transfer_stock_page():
    try:
        inventory_service.transfer_stock(
            source_inventory_id=int(request.form["source_id"]),
            destination_inventory_id=int(request.form["destination_id"]),
            quantity=int(request.form["quantity"])
        )

        return redirect(url_for(
            "movements_page",
            message="Stock transferred successfully."
        ))

    except (ValueError, TypeError, KeyError) as error:
        return render_template(
            "movements.html",
            movements=inventory_service.get_movements(),
            error=str(error),
            message=None
        )

# Run application
if __name__ == "__main__":
    app.run(debug=True)
