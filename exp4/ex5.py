orders = [
    {"CustomerID": "C101", "OrderID": "O001", "Amount": 2500},
    {"CustomerID": "C102", "OrderID": "O002", "Amount": 1800},
    {"CustomerID": "C101", "OrderID": "O003", "Amount": 3200},
    {"CustomerID": "C103", "OrderID": "O004", "Amount": 1500},
    {"CustomerID": "C102", "OrderID": "O005", "Amount": 2200},
]
totals = {}
for o in orders:
    cid = o["CustomerID"]
    totals[cid] = totals.get(cid, 0) + o["Amount"]
print("Total Order Amount by Customer:")
for cid, amt in totals.items():
    print(f"{cid} -> ₹{amt}")
top = max(totals, key=totals.get)
print(f"\n🏆 Top Customer: {top} -> ₹{totals[top]}")
