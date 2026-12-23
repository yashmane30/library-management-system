"""
Library Management System
-------------------------
A small, beginner-friendly Python project.

What it does:
- Add a book
- List all books
- Issue a book to a student
- Return a book
- Search for a book by title or author
- Remove a book

Data is saved in one CSV file, created automatically when needed:
- books.csv -> book_id, title, author, status, issued_to
  status is either "Available" or "Issued".

Only Python's standard library is used. No extra packages to install.
Run it with:  python3 library.py
"""

import csv
import os

BOOKS_FILE = "books.csv"
BOOK_FIELDS = ["book_id", "title", "author", "status", "issued_to"]


# ----------------------------------------------------------------------
# Small helper functions for reading / writing the CSV file
# ----------------------------------------------------------------------

def load_books():
    """Return all books as a list of dictionaries.

    If books.csv does not exist yet, return an empty list instead of
    crashing. This is why the program works on the very first run.
    """
    if not os.path.exists(BOOKS_FILE):
        return []
    with open(BOOKS_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_books(books):
    """Save the full list of books back to books.csv.

    We rewrite the whole file after every change (issue, return,
    remove). For a small project this is simple and easy to explain.
    """
    with open(BOOKS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=BOOK_FIELDS)
        writer.writeheader()
        writer.writerows(books)


def find_book(books, book_id):
    """Return the book dictionary for an ID, or None if not found."""
    for book in books:
        if book["book_id"] == book_id:
            return book
    return None


# ----------------------------------------------------------------------
# Main features (this is CRUD: Create, Read, Update, Delete)
# ----------------------------------------------------------------------

def add_book(book_id, title, author):
    """Create: add a new book. Returns True if added."""
    books = load_books()

    # Do not allow two books with the same ID.
    if find_book(books, book_id) is not None:
        print(f"Book ID {book_id} already exists.")
        return False

    books.append({
        "book_id": book_id,
        "title": title,
        "author": author,
        "status": "Available",
        "issued_to": "",
    })
    save_books(books)
    print(f"Added book: {book_id} - {title} by {author}")
    return True


def list_books():
    """Read: print every book in the library."""
    books = load_books()
    if not books:
        print("No books yet. Add a book first.")
        return

    print("\n--- All Books ---")
    print(f"{'ID':<8} {'Title':<30} {'Author':<20} {'Status':<12} {'Issued To'}")
    for book in books:
        print(f"{book['book_id']:<8} {book['title']:<30} {book['author']:<20} "
              f"{book['status']:<12} {book['issued_to']}")


def issue_book(book_id, student_name):
    """Update: mark an available book as issued to a student."""
    books = load_books()
    book = find_book(books, book_id)

    if book is None:
        print(f"No book found with ID {book_id}.")
        return False

    if book["status"] == "Issued":
        print(f"'{book['title']}' is already issued to {book['issued_to']}.")
        return False

    book["status"] = "Issued"
    book["issued_to"] = student_name
    save_books(books)
    print(f"Issued '{book['title']}' to {student_name}.")
    return True


def return_book(book_id):
    """Update: mark an issued book as available again."""
    books = load_books()
    book = find_book(books, book_id)

    if book is None:
        print(f"No book found with ID {book_id}.")
        return False

    if book["status"] == "Available":
        print(f"'{book['title']}' is already available, so it cannot be returned.")
        return False

    print(f"Returned '{book['title']}' from {book['issued_to']}.")
    book["status"] = "Available"
    book["issued_to"] = ""
    save_books(books)
    return True


def search_book(keyword):
    """Read: search books by title or author (not case-sensitive)."""
    books = load_books()
    keyword = keyword.strip().lower()

    matches = []
    for book in books:
        if keyword in book["title"].lower() or keyword in book["author"].lower():
            matches.append(book)

    if not matches:
        print(f"No books found matching '{keyword}'.")
        return

    print(f"\n--- Books matching '{keyword}' ---")
    for book in matches:
        print(f"{book['book_id']}: {book['title']} by {book['author']} "
              f"({book['status']})")


def remove_book(book_id):
    """Delete: remove a book from the library."""
    books = load_books()
    book = find_book(books, book_id)

    if book is None:
        print(f"No book found with ID {book_id}.")
        return False

    books.remove(book)
    save_books(books)
    print(f"Removed book: {book_id} - {book['title']}")
    return True


# ----------------------------------------------------------------------
# Menu shown to the user
# ----------------------------------------------------------------------

def show_menu():
    print("\n===== Library Management System =====")
    print("1. Add book")
    print("2. List books")
    print("3. Issue book")
    print("4. Return book")
    print("5. Search book")
    print("6. Remove book")
    print("7. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            book_id = input("Enter book ID: ").strip()
            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()
            if book_id and title and author:
                add_book(book_id, title, author)
            else:
                print("ID, title and author cannot be empty.")

        elif choice == "2":
            list_books()

        elif choice == "3":
            book_id = input("Enter book ID to issue: ").strip()
            student_name = input("Enter student name: ").strip()
            if student_name:
                issue_book(book_id, student_name)
            else:
                print("Student name cannot be empty.")

        elif choice == "4":
            book_id = input("Enter book ID to return: ").strip()
            return_book(book_id)

        elif choice == "5":
            keyword = input("Enter title or author to search: ").strip()
            if keyword:
                search_book(keyword)
            else:
                print("Search text cannot be empty.")

        elif choice == "6":
            book_id = input("Enter book ID to remove: ").strip()
            remove_book(book_id)

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
