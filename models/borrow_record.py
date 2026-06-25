"""
Borrow Record Module

This module contains the BorrowRecord class, which is used
to store and manage information about book borrowing
transactions in the Library Management System.

"""


class BorrowRecord:
    """
    Represents a borrowing transaction in the library.

    Attributes:
        record_id (str): Unique identifier for the borrowing record.
        member_id (str): ID of the member who borrowed the book.
        book_id (str): ID of the borrowed book.
        returned (bool): Indicates whether the book has been returned.
    """

    def __init__(
        self,
        record_id,
        member_id,
        book_id
    ):
        """
        Initialise a BorrowRecord object.

        Args:
            record_id (str): Unique record ID.
            member_id (str): Member ID.
            book_id (str): Book ID.
        """
        self.record_id = record_id
        self.member_id = member_id
        self.book_id = book_id

        # A newly borrowed book has not yet been returned
        self.returned = False

    def create_record(self):
        """
        Display a confirmation message indicating
        that a borrowing record has been created.
        """
        print("Borrow record created.")

    def display_record(self):
        """
        Display the details of the borrowing record
        including its current status.
        """
        print(
            f"{self.record_id} | "
            f"{self.member_id} | "
            f"{self.book_id} | "
            f"{self.get_status()}"
        )

    def update_return_status(self):
        """
        Update the record to indicate that the
        borrowed book has been returned.
        """
        self.returned = True

    def get_status(self):
        """
        Retrieve the current borrowing status.

        Returns:
            str: 'Returned' if the book has been returned,
                 otherwise 'Borrowed'.
        """

        if self.returned:
            return "Returned"

        return "Borrowed"