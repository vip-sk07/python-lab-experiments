location=[(12.1111,77.5555),(12.6657,78.1029),(19.7871,75.8776),(11.0811,85.2709),(35.0911,76.7999)]
latitude=abs(location[0][0]-location[-1][0])
for i in location:
    high=max([i])
print("latitude difference:",latitude)
print("location with highest latitude",high)