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
        pass

    elif choice == "2":
        # View products logic
        pass

    elif choice == "3":
        # Update product logic
        pass

    elif choice == "4":
        # Delete product logic
        pass

    elif choice == "5":
        # Search product logic
        pass

    elif choice == "6":
        # Create order logic
        pass

    elif choice == "7":
        # View orders logic
        pass

    elif choice == "8":
        # Analytics logic
        pass

    elif choice == "9":
        print("Exiting application...")
        break

    else:
        print("Invalid choice!")