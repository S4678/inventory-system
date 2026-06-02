# models/order.py

class Order:
    def __init__(self, order_id, customer_name, products, quantity, total_price, status="Pending"):
        self.order_id = order_id
        self.customer_name = customer_name
        self.products = products
        self.total_price = total_price
        self.status = status
        self.quantity = quantity

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_name": self.customer_name,
            "products": self.products,
            "total_price": self.total_price,
            "status": self.status,
            "quantity": self.quantity
        }
