store_items = {
    "apple": 20,
    "banana": 10,
    "milk": 50,
    "bread": 40,
    "eggs": 70,
    "rice": 60,
    "sugar": 45,
    "oil": 120
}

def display_items(items):
    print("\nAvailable items:")
    for item, price in items.items():
        print(f"{item.title()}: ₹{price}")

def buy_item(cart, items):
    item = input("\nEnter the item name to buy: ").lower()
    if item in items:
        quantity = int(input(f"Enter quantity of {item.title()}: "))
        if item in cart:
            cart[item] += quantity
        else:
            cart[item] = quantity
        print(f"Added {quantity} {item}(s) to your cart.")
    else:
        print("Sorry, item not found in the store.")

def show_cart(cart, items):
    if not cart:
        print("\nYour cart is empty.")
        return
    print("\nYour purchased items:")
    for item, qty in cart.items():
        print(f"{item.title()} - Quantity: {qty}, Price per item: ₹{items[item]}")

def print_bill(cart, items):
    if not cart:
        print("\nYour cart is empty. No bill to display.")
        return
    total = 0
    print("\n----- Your Bill -----")
    for item, qty in cart.items():
        cost = items[item] * qty
        print(f"{item.title()}: {qty} x ₹{items[item]} = ₹{cost}")
        total += cost
    print(f"Total bill: ₹{total}")
    print("---------------------")

def departmental_store():
    cart = {}
    print("Welcome to the Departmental Store!")

    while True:
        display_items(store_items)
        buy_item(cart, store_items)
        show_cart(cart, store_items)
        print_bill(cart, store_items)

        cont = input("\nDo you want to continue shopping? (yes/no): ").lower()
        if cont != "yes":
            print("\nThank you for shopping with us!")
            break

departmental_store()
