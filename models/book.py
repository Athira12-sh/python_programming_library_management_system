"""
Book Module

This module contains the Book class, which is used to
store and manage information about books in the Library
Management System.

"""


class Book:
    """
    Represents a book in the library.

    Attributes:
        book_id (str): Unique identifier for the book.
        title (str): Title of the book.
        author (str): Author of the book.
        available (bool): Availability status of the book.
    """

    def __init__(self, book_id, title, author):
        """
        Initialise a Book object.

        Args:
            book_id (str): Unique book ID.
            title (str): Book title.
            author (str): Author name.
        """
        self.book_id = book_id
        self.title = title
        self.author = author

        # A newly added book is available by default
        self.available = True

    def display_book(self):
        """
        Display the details of the book including
        its availability status.
        """
        print(
            f"{self.book_id} | "
            f"{self.title} | "
            f"{self.author} | "
            f"{'Available' if self.available else 'Borrowed'}"
        )

    def update_book(self, title, author):
        """
        Update the title and author of the book.

        Args:
            title (str): New title of the book.
            author (str): New author of the book.
        """
        self.title = title
        self.author = author

    def mark_borrowed(self):
        """
        Mark the book as borrowed by setting
        its availability status to False.
        """
        self.available = False

    def mark_returned(self):
        """
        Mark the book as returned by setting
        its availability status to True.
        """
        self.available = True