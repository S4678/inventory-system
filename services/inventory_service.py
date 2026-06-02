# services/inventory_service.py

from models.product import Product
from utils.file_handler import load_products, save_products
from utils.helpers import generate_product_id

class InventoryService:

    def __init__(self):
        self.products = load_products()

    def add_product(self, name, category, price, quantity):
        product_id = generate_product_id(self.products)
        product = Product(product_id, name, category, price, quantity)
        self.products[product_id] = product.to_dict()
        save_products(self.products)
        return product_id

    def view_products(self):
        return self.products

    def update_product(self, product_id, quantity):
        if product_id not in self.products:
          return False
        self.products[product_id]["quantity"] = quantity
        save_products(self.products)
        return True

    def delete_product(self, product_id):
        if product_id not in self.products:
          return False
        del self.products[product_id]
        save_products(self.products)
        return True

    def search_product(self, keyword):
        results = []
        keyword_lower = keyword.lower()
        for product in self.products.values():
          if (keyword_lower in product["name"].lower()
             or keyword_lower in product["category"].lower()
             or keyword_lower == str(product["product_id"])):
             results.append(product)
        return results

    def sort_products(self, sort_by):
        if sort_by not in ["name", "quantity", "price"]:
          return None
        return sorted(list(self.products.values()), key=lambda item: item[sort_by])


    def low_stock_products(self):
        results = []
        for product in self.products.values():
            if product["quantity"] < 5:
                results.append(product)
        return results
