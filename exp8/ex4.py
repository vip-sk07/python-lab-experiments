# Base class
class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display_details(self):
        print(f"ID: {self.emp_id}, Name: {self.name}, Salary: ₹{self.salary}")


# Derived class for Manager
class Manager(Employee):
    def __init__(self, name, emp_id, salary, department):
        super().__init__(name, emp_id, salary)
        self.department = department

    def display_details(self):
        super().display_details()
        print(f"Role: Manager, Department: {self.department}")


# Derived class for Developer
class Developer(Employee):
    def __init__(self, name, emp_id, salary, programming_language):
        super().__init__(name, emp_id, salary)
        self.programming_language = programming_language

    def display_details(self):
        super().display_details()
        print(f"Role: Developer, Language: {self.programming_language}")


# --- Main Program ---
employees = []

while True:
    print("\n--- Employee Management System ---")
    print("1. Add Manager")
    print("2. Add Developer")
    print("3. Display All Employees")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter Manager Name: ")
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        dept = input("Enter Department: ")
        manager = Manager(name, emp_id, salary, dept)
        employees.append(manager)
        print("Manager added successfully!")

    elif choice == '2':
        name = input("Enter Developer Name: ")
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        lang = input("Enter Programming Language: ")
        developer = Developer(name, emp_id, salary, lang)
        employees.append(developer)
        print("Developer added successfully!")

    elif choice == '3':
        if not employees:
            print("No employees added yet.")
        else:
            print("\n--- Employee Details ---")
            for emp in employees:
                emp.display_details()
                print("-" * 30)

    elif choice == '4':
        print("Exiting Employee Management System. Goodbye! 👋")
        break

    else:
        print("Invalid choice. Please try again.")

