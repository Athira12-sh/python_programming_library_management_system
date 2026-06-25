"""
Member Module

This module contains the Member class, which is used
to store and manage information about library members
within the Library Management System.

"""


class Member:
    """
    Represents a library member.

    Attributes:
        member_id (str): Unique identifier for the member.
        name (str): Name of the member.
        email (str): Email address of the member.
    """

    def __init__(self, member_id, name, email):
        """
        Initialise a Member object.

        Args:
            member_id (str): Unique member ID.
            name (str): Member name.
            email (str): Member email address.
        """
        self.member_id = member_id
        self.name = name
        self.email = email

    def display_member(self):
        """
        Display the member's details.
        """
        print(
            f"{self.member_id} | "
            f"{self.name} | "
            f"{self.email}"
        )

    def update_email(self, email):
        """
        Update the member's email address.

        Args:
            email (str): New email address.
        """
        self.email = email

    def borrow_book(self):
        """
        Display a message indicating that the
        member has borrowed a book.
        """
        print(
            f"{self.name} borrowed a book."
        )

    def return_book(self):
        """
        Display a message indicating that the
        member has returned a book.
        """
        print(
            f"{self.name} returned a book."
        )