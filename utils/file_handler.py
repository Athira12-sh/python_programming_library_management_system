"""
File Handler Module

This module provides functions for saving and loading
library data using CSV files. It supports storing
book, member, and borrowing record information.

"""

import csv


def save_books(books):
    """
    Save all book records to a CSV file.

    Args:
        books (list): List of Book objects.
    """

    with open(
        "data/books.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        # Write column headers
        writer.writerow(
            [
                "Book ID",
                "Title",
                "Author",
                "Available"
            ]
        )

        # Write book data
        for book in books:

            writer.writerow(
                [
                    book.book_id,
                    book.title,
                    book.author,
                    book.available
                ]
            )


def save_members(members):
    """
    Save all member records to a CSV file.

    Args:
        members (list): List of Member objects.
    """

    with open(
        "data/members.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        # Write column headers
        writer.writerow(
            [
                "Member ID",
                "Name",
                "Email"
            ]
        )

        # Write member data
        for member in members:

            writer.writerow(
                [
                    member.member_id,
                    member.name,
                    member.email
                ]
            )


def save_records(records):
    """
    Save all borrowing records to a CSV file.

    Args:
        records (list): List of BorrowRecord objects.
    """

    with open(
        "data/records.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        # Write column headers
        writer.writerow(
            [
                "Record ID",
                "Member ID",
                "Book ID",
                "Status"
            ]
        )

        # Write borrowing record data
        for record in records:

            writer.writerow(
                [
                    record.record_id,
                    record.member_id,
                    record.book_id,
                    record.get_status()
                ]
            )


def load_file(path):
    """
    Read and display the contents of a CSV file.

    Args:
        path (str): Path to the CSV file.
    """

    try:

        with open(
            path,
            "r"
        ) as file:

            reader = csv.reader(file)

            # Display each row from the file
            for row in reader:
                print(row)

    except FileNotFoundError:

        # Handle missing file errors
        print(
            f"{path} not found."
        )