"""
Utility functions for Library Management System
"""

import hashlib
import re
from datetime import datetime, timedelta
from config import DATE_FORMAT, DATETIME_FORMAT


def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(password, password_hash):
    """Verify password against hash"""
    return hash_password(password) == password_hash


def validate_email(email):
    """Validate email format"""
    if not email:
        return True  # Email is optional
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_phone(phone):
    """Validate phone number format"""
    if not phone:
        return True  # Phone is optional
    # Remove common separators
    cleaned = re.sub(r'[\s\-\(\)]', '', phone)
    return cleaned.isdigit() and 10 <= len(cleaned) <= 15


def validate_isbn(isbn):
    """Validate ISBN format (ISBN-10 or ISBN-13)"""
    if not isbn:
        return True  # ISBN is optional
    # Remove hyphens and spaces
    cleaned = isbn.replace('-', '').replace(' ', '')
    return len(cleaned) in [10, 13] and cleaned.isdigit()


def format_date(date_obj):
    """Format date object to string"""
    if isinstance(date_obj, str):
        return date_obj
    return date_obj.strftime(DATE_FORMAT)


def parse_date(date_str):
    """Parse date string to datetime object"""
    try:
        return datetime.strptime(date_str, DATE_FORMAT)
    except ValueError:
        return None


def calculate_due_date(issue_date, days=14):
    """Calculate due date from issue date"""
    if isinstance(issue_date, str):
        issue_date = parse_date(issue_date)
    due_date = issue_date + timedelta(days=days)
    return format_date(due_date)


def calculate_fine(due_date, return_date, rate_per_day=1.0):
    """Calculate fine for overdue books"""
    if isinstance(due_date, str):
        due_date = parse_date(due_date)
    if isinstance(return_date, str):
        return_date = parse_date(return_date)
    
    if return_date <= due_date:
        return 0.0
    
    days_overdue = (return_date - due_date).days
    return days_overdue * rate_per_day


def get_current_date():
    """Get current date as string"""
    return datetime.now().strftime(DATE_FORMAT)


def get_current_datetime():
    """Get current datetime as string"""
    return datetime.now().strftime(DATETIME_FORMAT)


def print_table(headers, rows, title=None):
    """Print data in table format"""
    if title:
        print("\n" + "="*80)
        print(f"  {title}")
        print("="*80)
    
    if not rows:
        print("No data to display.")
        return
    
    # Calculate column widths
    col_widths = [len(str(h)) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))
    
    # Print header
    print()
    header_line = " | ".join(str(h).ljust(w) for h, w in zip(headers, col_widths))
    print(header_line)
    print("-" * len(header_line))
    
    # Print rows
    for row in rows:
        row_line = " | ".join(str(cell).ljust(w) for cell, w in zip(row, col_widths))
        print(row_line)
    
    print()


def clear_screen():
    """Clear console screen"""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def pause():
    """Pause and wait for user input"""
    input("\nPress Enter to continue...")


def get_user_input(prompt, required=True, validator=None, error_message=None):
    """Get and validate user input"""
    while True:
        value = input(prompt).strip()
        
        if not value and not required:
            return None
        
        if not value and required:
            print("This field is required. Please enter a value.")
            continue
        
        if validator:
            if validator(value):
                return value
            else:
                if error_message:
                    print(error_message)
                else:
                    print("Invalid input. Please try again.")
                continue
        
        return value


def get_int_input(prompt, min_value=None, max_value=None, required=True):
    """Get integer input from user"""
    while True:
        value = input(prompt).strip()
        
        if not value and not required:
            return None
        
        try:
            int_value = int(value)
            
            if min_value is not None and int_value < min_value:
                print(f"Value must be at least {min_value}.")
                continue
            
            if max_value is not None and int_value > max_value:
                print(f"Value must be at most {max_value}.")
                continue
            
            return int_value
        except ValueError:
            print("Please enter a valid number.")


def get_float_input(prompt, min_value=None, max_value=None, required=True):
    """Get float input from user"""
    while True:
        value = input(prompt).strip()
        
        if not value and not required:
            return None
        
        try:
            float_value = float(value)
            
            if min_value is not None and float_value < min_value:
                print(f"Value must be at least {min_value}.")
                continue
            
            if max_value is not None and float_value > max_value:
                print(f"Value must be at most {max_value}.")
                continue
            
            return float_value
        except ValueError:
            print("Please enter a valid number.")


def confirm(prompt, default=False):
    """Get yes/no confirmation from user"""
    default_str = "Y/n" if default else "y/N"
    while True:
        response = input(f"{prompt} [{default_str}]: ").strip().lower()
        
        if not response:
            return default
        
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' or 'n'.")
