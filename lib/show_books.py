# lib/show_books.py
from .state import db

def display_all():
    print("\nID    | Title                     | Available Stock")
    print("-" * 50)
    for b_id, info in db.items():
        print(b_id + "   | " + info['title'] + " | " + str(info['stock']))