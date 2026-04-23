w1 = input("Enter first word: ").lower()
w2 = input("Enter second word: ").lower()
if sorted(w1) == sorted(w2):
    print(f"'{w1}' and '{w2}' are anagrams.")
else:
    print(f"'{w1}' and '{w2}' are NOT anagrams.")
