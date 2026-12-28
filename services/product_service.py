from models.products import Product

class ProductService:

    def __init__(self):
        self.products = {}

    def add_product(self, product: Product):
        if product.sku in self.products:
            raise ValueError("Product already exists")

        self.products[product.sku] = product

    def get_product(self, sku: str):
        if sku not in self.products:
            raise ValueError("Product not found")

        return self.products[sku]

    def get_all_products(self):
        return list(self.products.values())

    def update_product_price(self, sku: str, new_price):
        product = self.get_product(sku)
        product.update_price(new_price)

    def deactivate_product(self, sku: str):
        product = self.get_product(sku)
        product.deactivate()

    def activate_product(self, sku: str):
        product = self.get_product(sku)
        product.activate()

    def get_active_products(self):
        result = []

        for product in self.products.values():
            if product.is_active:
                result.append(product)

        return result
