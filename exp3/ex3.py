sales = [["laptop", 10, 1000], ["phone", 20, 2000], ["bag", 30, 3000], ["tab", 40, 4000]]
total_sales = {}
for product, quantity, price in sales:
    total_price = quantity * price
    if product in total_sales:
        total_sales[product] += total_price
    else:
        total_sales[product] = total_price
max_product = max(total_sales, key=total_sales.get)
max_sales = total_sales[max_product]
print("Total Sales for each Product:")
for product, sales in total_sales.items():
    print(f"{product}: {sales}")
print("\nProduct with Highest Sales:", max_product, f"({max_sales})")

