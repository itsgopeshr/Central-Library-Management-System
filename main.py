# main.py
from lib import show_books, issue_book, return_book, add_book

def run_library():
    print("=== Central Library Management System ===")
    print("NOTICE: Overdue returns incur steep fines!")
    print("1st week late: Rs.10/day | 2nd week: Rs.20/day | 3rd week: Rs.60/day")
    
    while True:
        print("\n--- Library Menu ---")
        print("1. View Available Books")
        print("2. Issue a Book")
        print("3. Return a Book")
        print("4. Add a New Book")
        print("5. Exit")
        
        choice = input("Please choose an option (1-5): ")
        
        if choice == '1':
            show_books.display_all()
            
        elif choice == '2':
            b_id = input("\nEnter Book ID to issue: ")
            stu_name = input("Enter Student Name: ")
            date_str = input("Enter Today's Date (e.g., DD-MM-YYYY): ")
            
            days_input = input("How many days will the book be kept?: ")
            if days_input.isdigit():
                days = int(days_input)
                result = issue_book.issue(b_id, stu_name, days, date_str)
                print(result)
            else:
                print("[ERROR] Please enter a valid number of days.")
                
        elif choice == '3':
            b_id = input("\nEnter Book ID being returned: ")
            stu_name = input("Enter Student Name: ")
            
            kept_input = input("How many days did the student actually keep the book?: ")
            if kept_input.isdigit():
                kept = int(kept_input)
                result = return_book.return_item(b_id, stu_name, kept)
                print(result)
            else:
                print("[ERROR] Please enter a valid number of days.")
                
        elif choice == '4':
            b_id = input("\nEnter Book ID: ")
            title = input("Enter Book Title (If updating stock, press Enter): ")
            stock_input = input("Enter number of copies to add: ")
            
            if stock_input.isdigit():
                stock = int(stock_input)
                if stock > 0:
                    result = add_book.add_new(b_id, title, stock)
                    print(result)
                else:
                    print("[ERROR] Number of copies must be greater than zero.")
            else:
                print("[ERROR] Please enter a valid number for copies.")
                
        elif choice == '5':
            print("\nShutting down Library System. Have a great day!")
            break
            
        else:
            print("[ERROR] Invalid input. Try again.")

if __name__ == "__main__":
    run_library()