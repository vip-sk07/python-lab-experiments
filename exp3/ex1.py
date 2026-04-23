a = [1, 2, 3, 4, 5, 5, 20]
a_tuple = tuple(a)
print("Maximum number in list:", max(a))
print("Minimum number in list:", min(a))
print("Reverse of list is:", a[::-1])
duplicates = list(set(a))
print("List after removing duplicates:", duplicates)
b = [1, [2, 3], [4, [5, 6]], 7]
def flatten_list(lst):
    result = []
    for i in lst:
        if isinstance(i, list):  # ✅ type check
            result.extend(flatten_list(i))
        else:
            result.append(i)
    return result
print("Flattened list:", flatten_list(b))
large = sorted(set(a), reverse=True)
if len(large) >= 2:
    print("Second largest element:", large[1])
else:
    print("Not enough unique elements to find second largest.")
