stock = {}
n = int(input("Enter number of items to add in inventory: "))

for i in range(n):
    item = input(f"Enter item {i+1} name: ")
    qty = int(input(f"Enter quantity of {item}: "))
    stock[item] = qty

def sell():
    item = input("Enter item to sell: ")
    qty = int(input("Enter quantity to sell: "))
    if item in stock:
        if stock[item] >= qty:
            stock[item] -= qty
            print(f"✅ Sold {qty} {item}.")
        else:
            print(f" Not enough {item} in stock!")
    else:
        print(f" {item} not found!")

def restock():
    item = input("Enter item to restock: ")
    qty = int(input("Enter quantity to add: "))
    if item in stock:
        stock[item] += qty
    else:
        stock[item] = qty
    print(f"✅ Restocked {qty} {item}.")

def display():
    print("\n📦 Current Stock Levels:")
    for i, q in stock.items():
        print(f"{i}: {q}")
display()
sell()
restock()
display()
