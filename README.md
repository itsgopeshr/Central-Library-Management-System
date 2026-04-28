# Central-Library-Management-System
# Central Library Management System 📚

A comprehensive, dictionary-based library management system. This project focuses on database manipulation using Python dictionaries, complex algorithmic calculations (like compounding fines), and highly separated, modular file structures.

## 🌟 Features
* **Inventory Management:** View a nicely formatted table of all available books and their stock levels.
* **Issue Books:** Check out books to specific students, recording the date and allotted time.
* **Return Books & Fines:** Return books and automatically calculate fines based on a compounding weekly penalty tier:
  * Week 1: Rs. 10 / day
  * Week 2: Rs. 20 / day
  * Week 3+: Rs. 60 / day
* **Add Inventory:** Add completely new books to the library system or restock existing ones.

## 📂 Project Structure
```text
lib_project/
│── main.py                 # Main library menu and user interaction
│── README.md               # Project documentation
└── lib/
    │── __init__.py         # Package initializer
    │── state.py            # Central library database (dictionary)
    │── calculate_fine.py   # Algorithmic fine calculation logic
    │── show_books.py       # Logic to display inventory
    │── issue_book.py       # Logic to assign books to students
    │── return_book.py      # Logic to process returns and trigger fines
    └── add_book.py         # Logic to expand library stock
