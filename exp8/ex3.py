import math

# Base class
class Shape:
    def area(self):
        pass  # To be overridden by derived classes


# Derived class for Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


# Derived class for Rectangle
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


# --- Main Program ---
while True:
    print("\n--- Shape Area Calculator ---")
    print("1. Circle")
    print("2. Rectangle")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        radius = float(input("Enter radius of the circle: "))
        circle = Circle(radius)
        print(f"Area of Circle = {circle.area():.2f}")

    elif choice == '2':
        length = float(input("Enter length of the rectangle: "))
        width = float(input("Enter width of the rectangle: "))
        rectangle = Rectangle(length, width)
        print(f"Area of Rectangle = {rectangle.area():.2f}")

    elif choice == '3':
        print("Exiting program. Goodbye! 👋")
        break

    else:
        print("Invalid choice. Please try again.")
