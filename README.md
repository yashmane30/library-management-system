# Library Management System

A simple Python project to manage library books: add books, list them, issue
a book to a student, return it, search by title or author, and remove a book.
Data is stored in a CSV file, so it stays saved after the program closes.

> Note: This is a clean rebuilt portfolio version of the library project
> on my resume. I should read through the code and tweak one thing myself
> before explaining it in interviews, so I can explain every part honestly.

## How to run

You only need Python 3. No extra packages to install.

```bash
python3 library.py
```

Then choose an option from the menu by typing a number (1–7) and pressing Enter.

Example flow:

1. Choose `1` and add a book (ID, title, author).
2. Choose `3` to issue it to a student — its status becomes `Issued`.
3. Choose `4` to return it — its status becomes `Available` again.
4. Choose `2` to list all books, or `5` to search by title/author.

One file is created automatically in the same folder when needed:

- `books.csv` — book ID, title, author, status (`Available` / `Issued`), and
  who it is issued to

## Features

- Add a book (duplicate book IDs are rejected)
- List all books with their status
- Issue a book to a student (a book already issued cannot be issued again)
- Return a book (a book already available cannot be returned)
- Search books by title or author, ignoring capital/small letters
- Remove a book
- Basic input validation, e.g. empty fields are rejected

## Concepts used

- **CRUD** — Create (add book), Read (list/search), Update (issue/return),
  Delete (remove book)
- **Functions** — each feature is its own small function
- **File handling** — reading and writing a CSV file with Python's `csv` module
- **Lists and dictionaries** — books are dictionaries kept in a list
- **Loops and conditions** — menu loop, searching, checking book status
- **`if __name__ == "__main__"`** — so the menu only runs when the file is run directly

## How I would explain this in an interview

"This is a menu-driven Python program for a small library, and it is a good
example of CRUD operations. Adding a book is Create, listing and searching
books is Read, issuing and returning a book is Update because only the status
changes, and removing a book is Delete. All books are stored in a CSV file.
The program loads the books into a list of dictionaries, makes the change,
and saves the list back to the file, so data is not lost when the program
closes. I also added checks — for example, you cannot issue a book that is
already issued, and you cannot add two books with the same ID. I used only
Python's standard library."

## Honest next steps

- Read through the code and change one small thing myself (for example, a
  menu label or an extra validation) so I fully own it.
- Track issue date and due date, and calculate late fines.
- Keep a history of who borrowed which book in the past.
- Move storage from CSV to MySQL/SQLite.
- Add a simple GUI or web page on top of the same logic.
