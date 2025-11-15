# inventory_system.py
from hash_table import HashTable
from product import Product
import time

def main():
    hash_table = HashTable(10)
    
    # Predefined products
    products = [
        Product(1, "Baby Bottle", 12.5, 20),
        Product(2, "Diapers Pack", 25.0, 50),
        Product(3, "Baby Lotion", 8.0, 30),
    ]
    
    for p in products:
        hash_table.insert(p.product_id, p)

    while True:
        print("\nInventory System")
        print("1. Insert Product")
        print("2. Search Product")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            pid = int(input("Enter product ID: "))
            name = input("Enter product name: ")
            price = float(input("Enter product price: "))
            qty = int(input("Enter quantity: "))
            hash_table.insert(pid, Product(pid, name, price, qty))
            print("Product inserted successfully.")
        elif choice == '2':
            pid = int(input("Enter product ID to search: "))
            result = hash_table.search(pid)
            if result:
                print("Product found:")
                print(result)
            else:
                print("Product not found.")
        elif choice == '3':
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
