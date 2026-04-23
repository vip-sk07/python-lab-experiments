count = 0
file = open("Library.txt", "r")
for line in file:
    for ch in line:
        if ch.isupper():
            count += 1
file.close()
print("Total uppercase characters:", count)
