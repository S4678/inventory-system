# utils/helpers.py

def generate_product_id(products):

    if not products:
        return 1

    return max(int(pid) for pid in products.keys()) + 1


def generate_order_id(orders):

    if not orders:
        return 1

    return max(int(oid) for oid in orders.keys()) + 1