# Class representing a single book
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True  # Availability status

    def display_details(self):
        status = "Available" if self.available else "Checked Out"
        print(f"Title: {self.title}, Author: {self.author}, Status: {status}")

    def checkout(self):
        if self.available:
            self.available = False
            print(f"You have successfully checked out '{self.title}'.")
        else:
            print(f"Sorry, '{self.title}' is already checked out.")

    def return_book(self):
        if not self.available:
            self.available = True
            print(f"'{self.title}' has been returned. Thank you!")
        else:
            print(f"'{self.title}' was not checked out.")


# Class representing the library
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' by {book.author} added to the library.")

    def display_books(self):
        if not self.books:
            print("No books in the library.")
        else:
            print("\nLibrary Books:")
            for book in self.books:
                book.display_details()

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def checkout_book(self, title):
        book = self.find_book(title)
        if book:
            book.checkout()
        else:
            print(f"No book found with title '{title}'.")

    def return_book(self, title):
        book = self.find_book(title)
        if book:
            book.return_book()
        else:
            print(f"No book found with title '{title}'.")


# Main program
if __name__ == "__main__":
    library = Library()

    # Adding some books
    library.add_book(Book("Python Basics", "John Smith"))
    library.add_book(Book("Data Structures", "Jane Doe"))
    library.add_book(Book("AI and Machine Learning", "Alan Turing"))

    print("\n--- Library Menu ---")
    while True:
        print("\n1. Display Books")
        print("2. Add Book")
        print("3. Checkout Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            library.display_books()
        elif choice == '2':
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            library.add_book(Book(title, author))
        elif choice == '3':
            title = input("Enter title of the book to checkout: ")
            library.checkout_book(title)
        elif choice == '4':
            title = input("Enter title of the book to return: ")
            library.return_book(title)
        elif choice == '5':
            print("Exiting Library System. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
