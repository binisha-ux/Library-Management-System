from library import Library

library = Library()

def menu():
    print("==========================")
    print("Library Management System")
    print("==========================")

    print("1.Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Remove Book")
    print("7. Exit")

while True:
    menu()

    choice = input("Choose: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        library.search_book()
    
    elif choice == "4":
        library.borrow_book()

    elif choice == "5":
        library.return_book()

    elif choice == "6":
        library.remove_book()

    elif choice == "7":
        print("goodbye ")
        break

    else:
        print("invalid")