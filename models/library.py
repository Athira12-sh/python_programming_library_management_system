"""
Library Module

This module contains the Library class, which manages
books, members, and borrowing records within the
Library Management System.

"""

from models.borrow_record import BorrowRecord


class Library:
    """
    Represents a library that manages books,
    members, and borrowing records.

    Attributes:
        books (list): Collection of Book objects.
        members (list): Collection of Member objects.
        records (list): Collection of BorrowRecord objects.
    """

    def __init__(self):
        """
        Initialise the Library object with empty
        collections for books, members, and records.
        """
        self.books = []
        self.members = []
        self.records = []

    def add_book(self, book):
        """
        Add a book to the library collection.

        Args:
            book (Book): The book object to be added.
        """
        self.books.append(book)

    def register_member(self, member):
        """
        Register a new library member.

        Args:
            member (Member): The member object to be registered.
        """
        self.members.append(member)

    def borrow_book(
        self,
        member_id,
        book_id
    ):
        """
        Allow a member to borrow an available book.

        Args:
            member_id (str): ID of the member borrowing the book.
            book_id (str): ID of the book to be borrowed.
        """

        # Search for the requested book
        for book in self.books:

            # Check if the book exists and is available
            if (
                book.book_id == book_id
                and book.available
            ):

                # Update the book status
                book.mark_borrowed()

                # Create a borrowing record
                record = BorrowRecord(
                    len(self.records) + 1,
                    member_id,
                    book_id
                )

                self.records.append(record)

                print(
                    "Book borrowed successfully."
                )

                return

        # Book is not available for borrowing
        print("Book unavailable.")

    def return_book(self, book_id):
        """
        Return a borrowed book to the library.

        Args:
            book_id (str): ID of the book being returned.
        """

        # Search for the specified book
        for book in self.books:

            if book.book_id == book_id:

                # Mark the book as available
                book.mark_returned()

                # Update the borrowing record status
                for record in self.records:

                    if (
                        record.book_id == book_id
                        and not record.returned
                    ):
                        record.update_return_status()
                        break

                print(
                    "Book returned successfully."
                )

                return

        # Book was not found in the collection
        print("Book not found.")