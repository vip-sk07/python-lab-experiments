import math

class AreaCalculator:
    def area(self, *args):
        if len(args) == 1:
            r = args[0]
            print(f"Circle Area = {math.pi * r * r:.2f}")
        elif len(args) == 2:
            l, w = args
            print(f"Rectangle Area = {l * w:.2f}")
        elif len(args) == 3:
            b, h, _ = args
            print(f"Triangle Area = {0.5 * b * h:.2f}")
        else:
            print("Invalid input!")

# --- Main Program ---
calc = AreaCalculator()

while True:
    print("\n--- Area Menu ---")
    print("1. Circle")
    print("2. Rectangle")
    print("3. Triangle")
    print("4. Exit")

    ch = input("Enter your choice: ")

    if ch == '1':
        r = float(input("Enter radius: "))
        calc.area(r)

    elif ch == '2':
        l = float(input("Enter length: "))
        w = float(input("Enter width: "))
        calc.area(l, w)

    elif ch == '3':
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        calc.area(b, h, 0)

    elif ch == '4':
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice!")
