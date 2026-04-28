# lib/return_book.py
from .state import db
from .calculate_fine import calc

def return_item(b_id, stu_name, days_kept):
    if b_id not in db:
        return "[ERROR] Book ID not found."
        
    book = db[b_id]
    if stu_name not in book["issued_to"]:
        return "[ERROR] No record of '" + book['title'] + "' issued to " + stu_name + "."
        
    record = book["issued_to"][stu_name]
    days_allowed = record["days_allowed"]
    
    overdue = days_kept - days_allowed
    fine_amt = calc(overdue)
    
    book["stock"] += 1
    del book["issued_to"][stu_name]
    
    msg = "\n[SUCCESS] '" + book['title'] + "' returned successfully by " + stu_name + "."
    if fine_amt > 0:
        msg += "\n[WARNING] Book is overdue! A fine of Rs." + str(fine_amt) + " is applied."
    else:
        msg += "\n[INFO] Book returned on time. No fine applied."
        
    return msg