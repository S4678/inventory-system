# main.py

from services.inventory_service import InventoryService
from services.order_service import OrderService

inventory_service = InventoryService()
order_service = OrderService(inventory_service)

def display_menu():
    print("\n===== Inventory & Order Management System =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Search Product")
    print("6. Create Order")
    print("7. View Orders")
    print("8. Analytics")
    print("9. Exit")

while True:
    display_menu()

    choice = input("Enter choice: ")

    if choice == "1":
        # Add product logic
        name = input("Enter product name: ")
        category = input("Enter category: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        product_id = inventory_service.add_product(name, category, price, quantity)
        print("Product added successfully!")
        print(f"Product ID: {product_id}")


    elif choice == "2":
        # View products logic
        products = inventory_service.view_products()
        if not products:
            print("No products available.")
        else:
            for product in products.values():
                print(f"ID: {product['product_id']}")
                print(f"Name: {product['name']}")
                print(f"Category: {product['category']}")
                print(f"Price: {product['price']}")
                print(f"Quantity: {product['quantity']}")

    elif choice == "3":
        # Update product logic
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter updated quantity: "))
        result = inventory_service.update_product(product_id, quantity)
        if result:
            print("Product updated successfully!")
        else:
            print("Error: Product not found!")

    elif choice == "4":
        # Delete product logic
        product_id = int(input("Enter product ID: "))
        result = inventory_service.delete_product(product_id)
        if result:
            print("Product deleted successfully!")
        else:
            print("Error: Product not found!")

    elif choice == "5":
        # Search product logic
        keyword = input("Enter keyword: ")
        results = inventory_service.search_product(keyword)
        if not results:
            print("No products found.")
        else:
            for product in results:
                print(f"ID: {product['product_id']}")
                print(f"Name: {product['name']}")
                print(f"Category: {product['category']}")
                print(f"Price: {product['price']}")
                print(f"Quantity: {product['quantity']}")

    elif choice == "6":
        # Create order logic
        customer_name = input("Enter customer name: ")
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity: "))
        result = order_service.create_order(customer_name, product_id, quantity)
        if result == "NOT_FOUND":
            print("Error: Product not found!")
        elif result == "INSUFFICIENT_STOCK":
            print("Error: Insufficient stock available!")
        else:
            order_id, total_price = result
            print("Order created successfully!")
            print(f"Order ID: {order_id}")
            print(f"Total Price: {total_price}")

    elif choice == "7":
        # View orders logic
        orders = order_service.view_orders()
        if not orders:
            print("No orders available.")
        else:
            for order in orders.values():
                print(f"Order ID: {order['order_id']}")
                print(f"Customer Name: {order['customer_name']}")
                print(f"Products: {order['products']}")
                print(f"Quantity: {order['quantity']}")
                print(f"Total Price: {order['total_price']}")
                print(f"Status: {order['status']}")

    elif choice == "8":
        # Analytics logic
        products = inventory_service.view_products()
        orders = order_service.view_orders()
        total_products = len(products)
        total_orders = len(orders)
        total_revenue = sum(order["total_price"] for order in orders.values() if order["status"] != "Cancelled")
        low_stock = inventory_service.low_stock_products()
        print(f"Total Products: {total_products}")
        print(f"Total Orders: {total_orders}")
        print(f"Total Revenue: {total_revenue}")
        print(f"Low Stock Products: {len(low_stock)}")


    elif choice == "9":
        print("Exiting application...")
        break

    else:
        print("Invalid choice! Please try again.")
