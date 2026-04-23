def get_operand(prompt):
    return float(input(prompt))

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b
def modulus(a, b): return a % b
def exponent(a, b): return a ** b
def floor_division(a, b): return a // b
def average(a, b): return (a + b) / 2

def display(result):
    print("Result:", result)

def calculator():
    print("Choose an operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus")
    print("6. Exponent")
    print("7. Floor Division")
    print("8. Average")

    choice = input("Enter choice (1-8): ")
    a = get_operand("Enter first operand: ")
    b = get_operand("Enter second operand: ")
    result = None
    if choice == '1':
        result = add(a, b)
    elif choice == '2':
        result = subtract(a, b)
    elif choice == '3':
        result = multiply(a, b)
    elif choice == '4':
        result = divide(a, b)
    elif choice == '5':
        result = modulus(a, b)
    elif choice == '6':
        result = exponent(a, b)
    elif choice == '7':
        result = floor_division(a, b)
    elif choice == '8':
        result = average(a, b)
    else:
        print("Invalid choice.")
    if result is not None:
        display(result)
calculator()
