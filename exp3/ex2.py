x = [1, 2, 3, 4, 5, 6, 7]
print("Squares of list")
for i in x:
    print(i**2)

print("\nEven numbers")
for i in range(1, 20):
    if i % 2 == 0:
        print(i)

print("\nList of tuples")
tup = []
for i in range(1, 11):
    tup.append((i, i**2))
print(tup)

print("\nFlattened list")
a = [[1, 2], [3, 4], [5, 6]]
flattened = []
for i in a:
    for j in i:
        flattened.append(j)
print(flattened)

print("\nUppercase words")
words = ["hello", "world", "vip"]
up = []
for i in words:
    up.append(i.upper())
print(up)

print("\nDigits in string")
b = "abc123def456"
digits = []
for i in b:
    if i.isdigit():
        digits.append(i)
print(digits)

print("\nCommon elements")
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = []
for i in list1:
    if i in list2:
        common.append(i)
print(common)

print("\nTranspose of 3x3 matrix")
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
transpose = []
for i in range(len(matrix[0])):
    row = []
    for r in matrix:
        row.append(r[i])
    transpose.append(row)
print(transpose)

print("\nString without vowels")
sen = "Hello , welcome to Python"
no_vowels = ""
for i in sen:
    if i.lower() not in "aeiou":
        no_vowels += i
print(no_vowels)

print("\nNumbers with 6 in them")
numbers_with_6 = []
for i in range(1, 1001):
    if "6" in str(i):
        numbers_with_6.append(i)
print(numbers_with_6)
