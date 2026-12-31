books = []

def add_book():
    name = input("Enter book name: ")
    author = input("Enter author: ")

    books.append({
        "name": name,
        "author": author,
        "available": True
    })

    print("Book added successfully")


def display_books():
    for book in books:
        status = "Available" if book["available"] else "Issued"
        print(book["name"], "-", book["author"], "-", status)


def issue_book():
    name = input("Enter book name: ")

    for book in books:
        if book["name"].lower() == name.lower() and book["available"]:
            book["available"] = False
            print("Book issued successfully")
            return

    print("Book unavailable or not found")


def return_book():
    name = input("Enter book name: ")

    for book in books:
        if book["name"].lower() == name.lower() and not book["available"]:
            book["available"] = True
            print("Book returned successfully")
            return

    print("Book not found or already available")


while True:
    print("\n1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        display_books()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        break
    else:
        print("Invalid choice")