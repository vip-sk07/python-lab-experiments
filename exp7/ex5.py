count = 0
file = open("class.txt", "r")
for line in file:
    words = line.lower().split()  
    for word in words:
        word = word.strip(".,!?") 
        if word == "the":
            count += 1
file.close()
print("Occurrence of the word 'the':", count)
