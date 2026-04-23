products = {
    "P101": 1200,
    "P102": 850,
    "P103": 600,
    "P104": 1500
}

def update_price():
    pid = input("Enter Product ID to update: ")
    if pid in products:
        new_price = float(input("Enter new price: "))
        products[pid] = new_price
        print(f"Price of {pid} updated to ₹{new_price}\n")
    else:
        print("Product not found!\n")

def total_value():
    total = sum(products.values())
    print(f"Total Inventory Value = ₹{total}\n")

def show_all():
    print("📋 Current Products and Prices:")
    for pid, price in products.items():
        print(f"{pid} -> ₹{price}")
    print()

while True:
    print("1. Show Products")
    print("2. Update Price")
    print("3. Total Inventory Value")
    print("4. Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        show_all()
    elif ch == "2":
        update_price()
    elif ch == "3":
        total_value()
    elif ch == "4":
        print("👋 Exiting Program...")
        break
    else:
        print("Invalid choice! Try again.\n")
