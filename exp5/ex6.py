def electricity_bill(watts, hrs_per_day, days, rate):
    kw = watts / 1000
    total_units = kw * hrs_per_day * days
    bill = total_units * rate
    return total_units, bill

watts = 500
hrs_per_day = 24
days = 30
rate = 7
units, total = electricity_bill(watts, hrs_per_day, days, rate)
print(f"Total energy consumed: {units:.2f} kWh")
print(f"Total electricity bill: ₹{total:.2f}")
