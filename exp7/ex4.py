count = 0
file = open("College.txt", "r")
for line in file:
    line = line.strip()       
    if line and not line.startswith("T"):
        count += 1
file.close()
print("Number of lines not starting with 'T':", count)
