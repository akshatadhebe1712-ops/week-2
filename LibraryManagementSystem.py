# Library Management System
# Concepts: Classes, Objects, Constructors,
# Encapsulation, Methods, Exception Handling

class Book:

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.__is_issued = False

    def display_details(self):
        print("\nBook ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)

        if self.__is_issued:
            print("Status: Issued")
        else:
            print("Status: Available")

    def issue_book(self):
        if not self.__is_issued:
            self.__is_issued = True
            return True
        return False

    def return_book(self):
        if self.__is_issued:
            self.__is_issued = False
            return True
        return False

    def is_available(self):
        return not self.__is_issued


class Library:

    def __init__(self):
        self.books = {}

    def add_book(self):
        try:
            book_id = int(input("Enter Book ID: "))

            if book_id in self.books:
                print("Book ID already exists!")
                return

            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")

            book = Book(book_id, title, author)
            self.books[book_id] = book

            print("Book added successfully!")

        except ValueError:
            print("Please enter a valid Book ID!")

    def search_book(self):
        try:
            book_id = int(input("Enter Book ID to search: "))

            if book_id in self.books:
                print("\nBook Found:")
                self.books[book_id].display_details()
            else:
                print("Book not found!")

        except ValueError:
            print("Please enter a valid Book ID!")

    def issue_book(self):
        try:
            book_id = int(input("Enter Book ID to issue: "))

            if book_id in self.books:
                if self.books[book_id].issue_book():
                    print("Book issued successfully!")
                else:
                    print("This book is already issued!")
            else:
                print("Book not found!")

        except ValueError:
            print("Please enter a valid Book ID!")

    def return_book(self):
        try:
            book_id = int(input("Enter Book ID to return: "))

            if book_id in self.books:
                if self.books[book_id].return_book():
                    print("Book returned successfully!")
                else:
                    print("This book was not issued!")
            else:
                print("Book not found!")

        except ValueError:
            print("Please enter a valid Book ID!")

    def display_all_books(self):
        if not self.books:
            print("No books available in library!")
            return

        print("\n----- All Books -----")

        for book in self.books.values():
            book.display_details()

    def display_available_books(self):
        found = False

        print("\n----- Available Books -----")

        for book in self.books.values():
            if book.is_available():
                book.display_details()
                found = True

        if not found:
            print("No available books!")


# Main Program

library = Library()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display All Books")
    print("6. Display Available Books")
    print("7. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            library.add_book()

        elif choice == 2:
            library.search_book()

        elif choice == 3:
            library.issue_book()

        elif choice == 4:
            library.return_book()

        elif choice == 5:
            library.display_all_books()

        elif choice == 6:
            library.display_available_books()

        elif choice == 7:
            print("Thank you for using Library Management System!")
            break

        else:
            print("Invalid choice! Please select 1 to 7.")

    except ValueError:
        print("Please enter a valid menu number!")
