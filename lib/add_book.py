# lib/add_book.py
from .state import db

def add_new(b_id, title, stock):
    if b_id in db:
        db[b_id]["stock"] += stock
        return "[SUCCESS] Increased stock for '" + db[b_id]["title"] + "' by " + str(stock) + "."
    else:
        db[b_id] = {
            "title": title, 
            "stock": stock, 
            "issued_to": {}
        }
        return "[SUCCESS] Added new book '" + title + "' with " + str(stock) + " copies."