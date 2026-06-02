# services/order_service.py

from models.order import Order
from utils.file_handler import load_orders, save_orders, save_products
from utils.helpers import generate_order_id

class OrderService:

    def __init__(self, inventory_service):
        self.orders = load_orders()
        self.inventory_service = inventory_service

    def create_order(self, customer_name, product_id, quantity):
        if product_id not in self.inventory_service.products:
            return "NOT_FOUND"
        product = self.inventory_service.products[product_id]
        if product["quantity"] < quantity:
            return "INSUFFICIENT_STOCK"
        total_price = product["price"] * quantity
        product["quantity"] -= quantity
        save_products(self.inventory_service.products)
        order_id = generate_order_id(self.orders)
        order = Order(order_id, customer_name, product["name"], quantity, total_price)
        self.orders[order_id] = order.to_dict()
        save_orders(self.orders)
        return order_id, total_price

    def view_orders(self):
        return self.orders

    def update_order_status(self, order_id, status):
        if order_id not in self.orders:
          return "NOT_FOUND"
        if status not in ["Pending", "Processing", "Completed", "Cancelled"]:
          return "INVALID_STATUS"
        self.orders[order_id]["status"] = status
        save_orders(self.orders)
        return True

    def cancel_order(self, order_id):
        if order_id not in self.orders:
          return "NOT_FOUND"
        self.orders[order_id]["status"] = "Cancelled"
        save_orders(self.orders)
        return True

    def calculate_total(self, product, quantity):
        return product["price"] * quantity
