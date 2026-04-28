# lib/issue_book.py
from .state import db

def issue(b_id, stu_name, days_allotted, date_str):
    if b_id not in db:
        return "[ERROR] Book ID not found in library."
        
    book = db[b_id]
    if book["stock"] <= 0:
        return "[ERROR] '" + book['title'] + "' is currently out of stock."
        
    book["stock"] -= 1
    book["issued_to"][stu_name] = {
        "date": date_str,
        "days_allowed": days_allotted
    }
    
    return "[SUCCESS] '" + book['title'] + "' issued to " + stu_name + " for " + str(days_allotted) + " days."