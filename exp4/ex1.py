s = {
    "Alice": {"Math": 85, "Science": 90, "English": 78},
    "Bob": {"Math": 92, "Science": 88, "English": 95},
    "Charlie": {"Math": 70, "Science": 80, "English": 65}
}
avg = {}
avg["Alice"] = (s["Alice"]["Math"] + s["Alice"]["Science"] + s["Alice"]["English"]) / 3
avg["Bob"] = (s["Bob"]["Math"] + s["Bob"]["Science"] + s["Bob"]["English"]) / 3
avg["Charlie"] = (s["Charlie"]["Math"] + s["Charlie"]["Science"] + s["Charlie"]["English"]) / 3
for n, a in avg.items():
    print(f"{n}'s Average: {a:.2f}")
top = max(avg, key=avg.get)
print(f"\nTop Student: {top} -> {avg[top]:.2f}")
