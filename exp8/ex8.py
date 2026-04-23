class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(f"Name: {self.name}, Price: ₹{self.price}")


class Electronic(Product):
    def __init__(self, name, price, warranty):
        super().__init__(name, price)
        self.warranty = warranty

    def show(self):
        super().show()
        print(f"Category: Electronic | Warranty: {self.warranty} year(s)")


class Clothing(Product):
    def __init__(self, name, price, size, color):
        super().__init__(name, price)
        self.size = size
        self.color = color

    def show(self):
        super().show()
        print(f"Category: Clothing | Size: {self.size} | Color: {self.color}")


# --- Main Program ---
items = []

while True:
    print("\n--- E-Commerce Menu ---")
    print("1. Add Electronic Product")
    print("2. Add Clothing Product")
    print("3. Show All Products")
    print("4. Exit")

    ch = input("Enter choice: ")

    if ch == '1':
        n = input("Name: ")
        p = float(input("Price: "))
        w = int(input("Warranty (years): "))
        items.append(Electronic(n, p, w))
        print("Electronic Product Added!")

    elif ch == '2':
        n = input("Name: ")
        p = float(input("Price: "))
        s = input("Size: ")
        c = input("Color: ")
        items.append(Clothing(n, p, s, c))
        print("Clothing Product Added!")

    elif ch == '3':
        if not items:
            print("No products yet.")
        else:
            for i in items:
                i.show()
                print("-" * 25)

    elif ch == '4':
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice!")
