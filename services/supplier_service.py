from models.suppliers import Supplier

class SupplierService:

    def __init__(self):
        self.suppliers = {}

    def add_supplier(self, supplier: Supplier):
        key = supplier.name.lower()

        if key in self.suppliers:
            raise ValueError("Supplier already exists")

        self.suppliers[key] = supplier

    def get_supplier(self, name: str):
        key = name.lower()

        if key not in self.suppliers:
            raise ValueError("Supplier not found")

        return self.suppliers[key]

    def get_all_suppliers(self):
        return list(self.suppliers.values())

    def deactivate_supplier(self, name: str):
        supplier = self.get_supplier(name)
        supplier.deactivate()

    def activate_supplier(self, name: str):
        supplier = self.get_supplier(name)
        supplier.activate()

    def get_active_suppliers(self):
        result = []

        for supplier in self.suppliers.values():
            if supplier.is_active:
                result.append(supplier)

        return result