# services/inventory_service.py

from models.product import Product
from utils.file_handler import load_products, save_products

class InventoryService:

    def __init__(self):
        self.products = load_products()

    def add_product(self, name, category, price, quantity):
        pass

    def view_products(self):
        pass

    def update_product(self, product_id):
        pass

    def delete_product(self, product_id):
        pass

    def search_product(self, keyword):
        pass

    def sort_products(self):
        pass

    def low_stock_products(self):
        pass