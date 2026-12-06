
import json
import os

FILE_NAME = "books.json"

def load_books():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_books(books):
    with open(FILE_NAME, "w") as file:
        json.dump(books, file, indent=4)

def add_book(books):
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    books.append({
        "id": book_id,
        "title": title,
        "author": author,
        "issued": False
    })

    save_books(books)
    print("Book added successfully!")

def view_books(books):
    if not books:
        print("No books available.")
        return

    for book in books:
        status = "Issued" if book["issued"] else "Available"
        print(book["id"], book["title"],
              book["author"], status)

def search_book(books):
    keyword = input("Enter book title: ").lower()

    for book in books:
        if keyword in book["title"].lower():
            print(book)
            return

    print("Book not found.")

def issue_book(books):
    book_id = input("Enter Book ID: ")

    for book in books:
        if book["id"] == book_id:
            if not book["issued"]:
                book["issued"] = True
                save_books(books)
                print("Book issued successfully!")
            else:
                print("Book is already issued.")
            return

    print("Book not found.")

def return_book(books):
    book_id = input("Enter Book ID: ")

    for book in books:
        if book["id"] == book_id:
            if book["issued"]:
                book["issued"] = False
                save_books(books)
                print("Book returned successfully!")
            else:
                print("Book was not issued.")
            return

    print("Book not found.")

def main():
    books = load_books()

    while True:
        print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book(books)
        elif choice == "2":
            view_books(books)
        elif choice == "3":
            search_book(books)
        elif choice == "4":
            issue_book(books)
        elif choice == "5":
            return_book(books)
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
  
