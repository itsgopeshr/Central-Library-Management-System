# lib/calculate_fine.py

def calc(overdue_days):
    if overdue_days <= 0:
        return 0
        
    total_fine = 0
    days_left = overdue_days
    week = 1
    rate = 10
    
    while days_left > 0:
        days_in_current_week = 7
        if days_left < 7:
            days_in_current_week = days_left
            
        total_fine += days_in_current_week * rate
        days_left -= days_in_current_week
        week += 1
        rate = rate * week 
        
    return total_fine