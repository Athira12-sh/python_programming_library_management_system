# Library Management System

## Project Purpose

The Library Management System is a Python-based application developed to automate the management of books, members, and borrowing records in a small library environment. The system applies object-oriented programming principles and provides functionalities for managing library resources efficiently.

The application allows users to add books, register members, borrow books, return books, view records, and store information permanently using CSV files. The project was developed as part of the B100 Introduction to Computer Programming with Python module and demonstrates the practical application of Python programming concepts such as classes, objects, file handling, exception handling, loops, conditional statements, and modular programming.

---

## Installation Instructions

### Prerequisites

Before running the application, ensure that the following software is installed:

* Python 3.10
* Visual Studio Code (optional) or any Python IDE


```

Alternatively, download the project files as a ZIP folder and extract them to your local machine.

### Project Structure

```text
Library_Management_System

├── main.py
├── models
│   ├── book.py
│   ├── member.py
│   ├── borrow_record.py
│   └── library.py
│
├── utils
│   └── file_handler.py
│
└── data
    ├── books.csv
    ├── members.csv
    └── records.csv
```

---

## Execution Instructions

1. Open the project folder in Visual Studio Code or your preferred IDE.
2. Open the terminal.
3. Navigate to the project directory.
4. Run the application using the following command:

```bash
python main.py
```

5. The Library Management System menu will appear on the screen.

---

## Example Usage

### Add a Book

Select:

```text
1. Add Book
```

Enter:

```text
Book ID: B001
Title: Python Programming
Author: John Smith
```

Output:

```text
Book added.
```

### Register a Member

Select:

```text
2. Register Member
```

Enter:

```text
Member ID: 101
Name: Alice Brown
Email: alice@gmail.com
```

Output:

```text
Member registered.
```

### Borrow a Book

Select:

```text
3. Borrow Book
```

Enter:

```text
Member ID: 101
Book ID: B001
```

Output:

```text
Book borrowed successfully.
```

### Save Data

Select:

```text
8. Save Data
```

Output:

```text
All data saved.
```

---

## Key Features

* Add and manage books
* Register library members
* Borrow books
* Return books
* View books, members, and borrowing records
* Save data to CSV files
* Load data from CSV files
* Exception handling for invalid inputs
* Menu-driven user interface
* Object-oriented programming design
* Modular program structure

---

## Classes Implemented

### Book Class

Methods:

* display_book()
* update_book()
* mark_borrowed()
* mark_returned()

### Member Class

Methods:

* display_member()
* update_email()
* borrow_book()
* return_book()

### BorrowRecord Class

Methods:

* create_record()
* display_record()
* update_return_status()
* get_status()

### Library Class

Methods:

* add_book()
* register_member()
* borrow_book()
* return_book()

---

## Files Included

| File Name        | Description                       |
| ---------------- | --------------------------------- |
| main.py          | Main program and menu interface   |
| book.py          | Book class implementation         |
| member.py        | Member class implementation       |
| borrow_record.py | BorrowRecord class implementation |
| library.py       | Library class implementation      |
| file_handler.py  | CSV file handling functions       |
| books.csv        | Stores book information           |
| members.csv      | Stores member information         |
| records.csv      | Stores borrowing records          |

---

## Technologies Used

* Python 3.x
* CSV Module
* Object-Oriented Programming (OOP)
* File Handling
* Exception Handling

---

## Author

Student Project – B100 Introduction to Computer Programming with Python

Developed as an individual coursework project demonstrating object-oriented programming, modular design, file handling, and software development principles using Python.
