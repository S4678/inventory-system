# services/order_service.py

from models.order import Order
from utils.file_handler import load_orders, save_orders

class OrderService:

    def __init__(self, inventory_service):
        self.orders = load_orders()
        self.inventory_service = inventory_service

    def create_order(self, customer_name, products):
        pass

    def view_orders(self):
        pass

    def update_order_status(self, order_id, status):
        pass

    def cancel_order(self, order_id):
        pass

    def calculate_total(self, products):
        pass