class Vehicle:
    def __init__(self, brand, model, rent):
        self.brand = brand
        self.model = model
        self.rent = rent
        self.available = True

    def show(self):
        status = "Available" if self.available else "Rented"
        print(f"{self.brand} {self.model} - ₹{self.rent}/day - {status}")


class Car(Vehicle):
    def __init__(self, brand, model, rent, seats):
        super().__init__(brand, model, rent)
        self.seats = seats

    def show(self):
        super().show()
        print(f"Type: Car | Seats: {self.seats}")


class Bike(Vehicle):
    def __init__(self, brand, model, rent, cc):
        super().__init__(brand, model, rent)
        self.cc = cc

    def show(self):
        super().show()
        print(f"Type: Bike | Engine: {self.cc}cc")


# --- Main ---
vehicles = []

while True:
    print("\n--- Vehicle Rental System ---")
    print("1. Add Car")
    print("2. Add Bike")
    print("3. Show Vehicles")
    print("4. Rent Vehicle")
    print("5. Return Vehicle")
    print("6. Exit")

    ch = input("Enter choice: ")

    if ch == '1':
        b = input("Brand: ")
        m = input("Model: ")
        r = float(input("Rent per day: "))
        s = int(input("Seats: "))
        vehicles.append(Car(b, m, r, s))
        print("✅ Car added!")

    elif ch == '2':
        b = input("Brand: ")
        m = input("Model: ")
        r = float(input("Rent per day: "))
        cc = int(input("Engine CC: "))
        vehicles.append(Bike(b, m, r, cc))
        print("✅ Bike added!")

    elif ch == '3':
        if not vehicles:
            print("No vehicles available.")
        else:
            for v in vehicles:
                v.show()
                print("-" * 25)

    elif ch == '4':
        m = input("Enter model to rent: ")
        for v in vehicles:
            if v.model.lower() == m.lower() and v.available:
                v.available = False
                print(f"🚗 {v.model} rented successfully!")
                break
        else:
            print("❌ Vehicle not found or already rented.")

    elif ch == '5':
        m = input("Enter model to return: ")
        for v in vehicles:
            if v.model.lower() == m.lower() and not v.available:
                v.available = True
                print(f"✅ {v.model} returned successfully!")
                break
        else:
            print("❌ Vehicle not found or not rented.")

    elif ch == '6':
        print("👋 Exiting system. Goodbye!")
        break

    else:
        print("❌ Invalid choice, try again!")

