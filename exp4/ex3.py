text = input("Enter text: ")
words = text.lower().split()
freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1
print("\n Word Frequencies:")
for w, c in freq.items():
    print(f"{w}: {c}")
max_count = max(freq.values())
print("\n Most Frequent Word(s):")
for w, c in freq.items():
    if c == max_count:
        print(f"{w} -> {c} times")
