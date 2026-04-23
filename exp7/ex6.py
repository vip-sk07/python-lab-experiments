count_a = 0
count_m = 0
file = open("notes.txt", "r")
for line in file:
    for ch in line:
        if ch.lower() == 'a':
            count_a += 1
        elif ch.lower() == 'm':
            count_m += 1
file.close()
print("A or a:", count_a)
print("M or m:", count_m)
