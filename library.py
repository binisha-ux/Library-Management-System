import json
from book import Book


class Library:
    def __init__(self):
        self.books = []
        self.load_books()

    def load_books(self):
        try:
            with open("books.json", "r") as file:
                data = json.load(file)

            for item in data:
                book = Book(
                    item["title"],
                    item["author"],
                    item["year"],
                    item["isbn"]
                )

                book.available = item["available"]
                self.books.append(book)

        except FileNotFoundError:
            pass

    def save_books(self):
        data = []

        for book in self.books:
            data.append({
                "title": book.title,
                "author": book.author,
                "year": book.year,
                "isbn": book.isbn,
                "available": book.available
            })

        with open("books.json", "w") as file:
            json.dump(data, file, indent=4)

    def add_book(self):
        title = input("Enter title: ")
        author = input("Enter author: ")
        year = int(input("Enter year: "))
        isbn = input("Enter ISBN: ")

        book = Book(title, author, year, isbn)

        self.books.append(book)
        self.save_books()

        print("Book added successfully.")

    def view_books(self):
        if not self.books:
            print("No books in the library.")
        else:
            for book in self.books:
                print("========================")
                print("Title:", book.title)
                print("Author:", book.author)
                print("Year:", book.year)
                print("ISBN:", book.isbn)
                status = "Available" if book.available else "Borrowed"
                print("Status:", status)

    def search_book(self):
        search = input("Enter the book title: ")

        for book in self.books:
            if search.lower() == book.title.lower():
                print("Book found!")
                print("Title:", book.title)
                print("Author:", book.author)
                print("Year:", book.year)
                print("ISBN:", book.isbn)
                return

        print("Book not found.")

    def borrow_book(self):
        title = input("Which book do you want to borrow? ")

        for book in self.books:
            if book.title.lower() == title.lower():

                if book.available:
                    book.available = False
                    self.save_books()
                    print("Book borrowed successfully.")
                else:
                    print("This book is already borrowed.")

                return

        print("Book not found.")

    def return_book(self):
        title = input("Which book do you want to return? ")

        for book in self.books:
            if book.title.lower() == title.lower():

                if not book.available:
                    book.available = True
                    self.save_books()
                    print("Book returned successfully.")
                else:
                    print("This book was not borrowed.")

                return

        print("Book not found.")

    def remove_book(self):
        title = input("Which book do you want to remove? ")

        for book in self.books:
            if book.title.lower() == title.lower():
                self.books.remove(book)
                self.save_books()
                print("Book removed successfully.")
                return

        print("Book not found.")