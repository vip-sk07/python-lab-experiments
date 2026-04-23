import pickle
book_no = input("Enter Book Number: ")
book_name = input("Enter Book Name: ")
author = input("Enter Author Name: ")
price = float(input("Enter Price: "))
record = {
    "BookNo": book_no,
    "Book_Name": book_name,
    "Author": author,
    "Price": price
}
with open("Book.dat", "ab") as file:
    pickle.dump(record, file)
print("Record added successfully!")
author_to_search = input("Enter Author name to count books: ")
count = 0
with open("Book.dat", "rb") as file:
    while True:
        try:
            rec = pickle.load(file)
            if rec["Author"].lower() == author_to_search.lower():
                count += 1
        except EOFError:
            break
print(f"Number of books by '{author_to_search}': {count}")
