class MathOperations:
    # Method to simulate overloading using *args
    def add(self, *args):
        # If no arguments are passed
        if not args:
            return 0
        
        # If one argument is a list or tuple
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            return sum(args[0])
        
        # Otherwise, add all numbers directly
        return sum(args)


# --- Main Program ---
math_op = MathOperations()

while True:
    print("\n--- Math Operations Menu ---")
    print("1. Add Two Numbers")
    print("2. Add Three Numbers")
    print("3. Add List of Numbers")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print(f"Result = {math_op.add(a, b)}")

    elif choice == '2':
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        c = float(input("Enter third number: "))
        print(f"Result = {math_op.add(a, b, c)}")

    elif choice == '3':
        nums = input("Enter numbers separated by spaces: ")
        num_list = [float(n) for n in nums.split()]
        print(f"Result = {math_op.add(num_list)}")

    elif choice == '4':
        print("Exiting Math Operations Program. Goodbye! 👋")
        break

    else:
        print("Invalid choice. Please try again.")
