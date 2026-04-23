directory = {}

def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Name: ")
    contact = input("Enter Contact Number: ")
    directory[emp_id] = {"Name": name, "Contact": contact}
    print(f"Employee {name} added successfully!\n")

def get_employee():
    emp_id = input("Enter Employee ID to search: ")
    if emp_id in directory:
        print(f"\n Employee Details:")
        print(f"ID: {emp_id}")
        print(f"Name: {directory[emp_id]['Name']}")
        print(f"Contact: {directory[emp_id]['Contact']}\n")
    else:
        print("Employee not found!\n")

def remove_employee():
    emp_id = input("Enter Employee ID to remove: ")
    if emp_id in directory:
        removed = directory.pop(emp_id)
        print(f" Employee {removed['Name']} removed successfully!\n")
    else:
        print("Employee not found!\n")

def show_all():
    if not directory:
        print("\n Directory is empty!\n")
    else:
        print("\n All Employees:")
        for eid, info in directory.items():
            print(f"{eid} -> {info['Name']} ({info['Contact']})")
        print()

while True:
    print("1. Add Employee")
    print("2. Retrieve Employee")
    print("3. Remove Employee")
    print("4. Show All Employees")
    print("5. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        add_employee()
    elif choice == "2":
        get_employee()
    elif choice == "3":
        remove_employee()
    elif choice == "4":
        show_all()
    elif choice == "5":
        print(" Exiting Directory...")
        break
    else:
        print("Invalid choice! Try again.\n")