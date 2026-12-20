from flask import Flask, jsonify

from services.order_service import OrderService
from services.purchase_service import PurchaseService
from services.inventory_service import InventoryService
from services.warehouse_service import WarehouseService
from services.shipment_service import ShipmentService
from services.invoice_service import InvoiceService
from services.finance_service import FinanceService
from services.notification_service import NotificationService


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


# Run application
if __name__ == "__main__":
    app.run(debug=True)
