"""
Library Management System

This program provides a menu-driven interface for managing
library operations such as adding books, registering members,
borrowing books, returning books, and saving/loading records.

"""

from models.book import Book
from models.member import Member
from models.library import Library

from utils.file_handler import (
    save_books,
    save_members,
    save_records,
    load_file
)

# Create a library object
library = Library()

# Main program loop
while True:

    # Display menu options
    print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Books")
    print("6. View Members")
    print("7. View Records")
    print("8. Save Data")
    print("9. Load CSV Files")
    print("10. Exit")

    choice = input("Enter choice: ")

    # Add a new book
    if choice == "1":

        book_id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")

        book = Book(
            book_id,
            title,
            author
        )

        library.add_book(book)

        print("Book added.")

    # Register a new member
    elif choice == "2":

        member_id = input("Member ID: ")
        name = input("Name: ")
        email = input("Email: ")

        member = Member(
            member_id,
            name,
            email
        )

        library.register_member(member)

        print("Member registered.")

    # Borrow a book
    elif choice == "3":

        try:

            member_id = input("Member ID: ")

            # Validate that member ID is numeric
            int(member_id)

            book_id = input("Book ID: ")

            library.borrow_book(
                member_id,
                book_id
            )

        except ValueError:

            print("Member ID must be numeric.")

    # Return a borrowed book
    elif choice == "4":

        book_id = input("Book ID: ")

        library.return_book(book_id)

    # Display all books
    elif choice == "5":

        for book in library.books:
            book.display_book()

    # Display all members
    elif choice == "6":

        for member in library.members:
            member.display_member()

    # Display all borrowing records
    elif choice == "7":

        for record in library.records:
            record.display_record()

    # Save all data to CSV files
    elif choice == "8":

        save_books(library.books)
        save_members(library.members)
        save_records(library.records)

        print("All data saved.")

    # Load and display CSV files
    elif choice == "9":

        print("\nBOOKS")
        load_file("data/books.csv")

        print("\nMEMBERS")
        load_file("data/members.csv")

        print("\nRECORDS")
        load_file("data/records.csv")

    # Exit the program
    elif choice == "10":

        print("Program Closed.")
        break

    # Handle invalid menu options
    else:

        print("Invalid choice.")