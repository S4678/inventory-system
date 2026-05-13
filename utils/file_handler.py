# utils/file_handler.py

import json
import os

PRODUCT_FILE = "data/products.json"
ORDER_FILE = "data/orders.json"

def load_products():

    if not os.path.exists(PRODUCT_FILE):
        return {}

    with open(PRODUCT_FILE, "r") as file:
        try:
            return json.load(file)
        except:
            return {}

def save_products(products):

    with open(PRODUCT_FILE, "w") as file:
        json.dump(products, file, indent=4)

def load_orders():

    if not os.path.exists(ORDER_FILE):
        return {}

    with open(ORDER_FILE, "r") as file:
        try:
            return json.load(file)
        except:
            return {}

def save_orders(orders):

    with open(ORDER_FILE, "w") as file:
        json.dump(orders, file, indent=4)