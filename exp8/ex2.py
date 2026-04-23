# Base class: Account
class Account:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited ₹{amount}. Current balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew ₹{amount}. Current balance: ₹{self.balance}")
        else:
            print("Insufficient balance!")


# Derived class: SavingsAccount
class SavingsAccount(Account):
    def __init__(self, account_number, balance=0, interest_rate=0.05):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest added: ₹{interest:.2f}. New balance: ₹{self.balance:.2f}")


# --- Main Program ---
account_number = input("Enter your account number: ")
savings = SavingsAccount(account_number, 0)

while True:
    print("\n--- Banking Menu ---")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Add Interest")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        amount = float(input("Enter amount to deposit: "))
        savings.deposit(amount)

    elif choice == '2':
        amount = float(input("Enter amount to withdraw: "))
        savings.withdraw(amount)

    elif choice == '3':
        savings.add_interest()

    elif choice == '4':
        print(f"Current balance: ₹{savings.balance}")

    elif choice == '5':
        print("Thank you for banking with us! 😊")
        break

    else:
        print("Invalid choice. Please try again.")
