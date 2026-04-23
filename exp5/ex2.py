numbers = eval(input("Enter a list of numbers :"))
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even numbers:", even_numbers)
