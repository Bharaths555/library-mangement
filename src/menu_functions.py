"""
Menu functions for Library Management System
Contains implementations of all menu actions
"""

import getpass
from src.utils import (pause, get_user_input, get_int_input, confirm, print_table,
                       validate_email, validate_phone, validate_isbn, get_current_date)
from config import ROLE_ADMIN, ROLE_LIBRARIAN, ROLE_MEMBER


def user_management_menu(app):
    """User management menu"""
    while True:
        app.display_header()
        print("USER MANAGEMENT")
        print("-"*70)
        print("1. Add Librarian")
        print("2. Add Member")
        print("3. View All Users")
        print("4. View User Details")
        print("5. Deactivate User")
        print("6. Activate User")
        print("7. Back to Main Menu")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            add_user(app, ROLE_LIBRARIAN)
        elif choice == '2':
            add_user(app, ROLE_MEMBER)
        elif choice == '3':
            view_all_users(app)
        elif choice == '4':
            view_user_details(app)
        elif choice == '5':
            deactivate_user(app)
        elif choice == '6':
            activate_user(app)
        elif choice == '7':
            break
        else:
            print("Invalid choice!")
            pause()


def add_user(app, role):
    """Add a new user"""
    app.display_header()
    print(f"ADD {role.upper()}")
    print("-"*70)
    
    username = get_user_input("Username: ")
    password = getpass.getpass("Password: ")
    full_name = get_user_input("Full Name: ")
    email = get_user_input("Email (optional): ", required=False,
                          validator=validate_email,
                          error_message="Invalid email format")
    phone = get_user_input("Phone (optional): ", required=False,
                          validator=validate_phone,
                          error_message="Invalid phone format")
    address = get_user_input("Address (optional): ", required=False)
    
    success, message = app.auth_manager.register_user(
        username, password, full_name, email, phone, address, role
    )
    
    print(f"\n{'✓' if success else '✗'} {message}")
    pause()


def view_all_users(app):
    """View all users"""
    app.display_header()
    print("ALL USERS")
    print("-"*70)
    
    users = app.auth_manager.get_all_users(active_only=False)
    
    if not users:
        print("No users found.")
    else:
        headers = ["ID", "Username", "Full Name", "Role", "Email", "Phone", "Status"]
        rows = []
        for user in users:
            rows.append([
                user.user_id,
                user.username,
                user.full_name,
                user.role,
                user.email or "N/A",
                user.phone or "N/A",
                "Active" if user.is_active else "Inactive"
            ])
        print_table(headers, rows)
    
    pause()


def view_user_details(app):
    """View detailed user information"""
    app.display_header()
    print("USER DETAILS")
    print("-"*70)
    
    user_id = get_int_input("Enter User ID: ", min_value=1)
    user = app.auth_manager.get_user_by_id(user_id)
    
    if not user:
        print("\n✗ User not found!")
    else:
        print(f"\nUser ID: {user.user_id}")
        print(f"Username: {user.username}")
        print(f"Full Name: {user.full_name}")
        print(f"Role: {user.role}")
        print(f"Email: {user.email or 'N/A'}")
        print(f"Phone: {user.phone or 'N/A'}")
        print(f"Address: {user.address or 'N/A'}")
        print(f"Status: {'Active' if user.is_active else 'Inactive'}")
        print(f"Created: {user.created_at}")
    
    pause()


def deactivate_user(app):
    """Deactivate a user"""
    app.display_header()
    print("DEACTIVATE USER")
    print("-"*70)
    
    user_id = get_int_input("Enter User ID: ", min_value=1)
    
    if confirm("Are you sure you want to deactivate this user?"):
        success, message = app.auth_manager.deactivate_user(user_id)
        print(f"\n{'✓' if success else '✗'} {message}")
    else:
        print("\n✗ Operation cancelled")
    
    pause()


def activate_user(app):
    """Activate a user"""
    app.display_header()
    print("ACTIVATE USER")
    print("-"*70)
    
    user_id = get_int_input("Enter User ID: ", min_value=1)
    
    success, message = app.auth_manager.activate_user(user_id)
    print(f"\n{'✓' if success else '✗'} {message}")
    
    pause()


def book_management_menu(app):
    """Book management menu"""
    while True:
        app.display_header()
        print("BOOK MANAGEMENT")
        print("-"*70)
        print("1. Add Book")
        print("2. Update Book")
        print("3. Delete Book")
        print("4. Search Books")
        print("5. View All Books")
        print("6. Manage Categories")
        print("7. Back to Main Menu")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            add_book(app)
        elif choice == '2':
            update_book(app)
        elif choice == '3':
            delete_book(app)
        elif choice == '4':
            search_books(app)
        elif choice == '5':
            view_all_books(app)
        elif choice == '6':
            category_management_menu(app)
        elif choice == '7':
            break
        else:
            print("Invalid choice!")
            pause()


def add_book(app):
    """Add a new book"""
    app.display_header()
    print("ADD BOOK")
    print("-"*70)
    
    isbn = get_user_input("ISBN (optional): ", required=False,
                         validator=validate_isbn,
                         error_message="Invalid ISBN format")
    title = get_user_input("Title: ")
    author = get_user_input("Author: ")
    publisher = get_user_input("Publisher (optional): ", required=False)
    pub_year = get_int_input("Publication Year (optional): ", min_value=1000, 
                            max_value=2100, required=False)
    
    # Show categories
    categories = app.book_manager.get_all_categories()
    if categories:
        print("\nAvailable Categories:")
        for cat in categories:
            print(f"  {cat.category_id}. {cat.category_name}")
        category_id = get_int_input("Category ID (optional): ", min_value=1, required=False)
    else:
        category_id = None
    
    total_copies = get_int_input("Total Copies: ", min_value=1)
    description = get_user_input("Description (optional): ", required=False)
    location = get_user_input("Location (optional): ", required=False)
    
    success, message = app.book_manager.add_book(
        isbn, title, author, publisher, pub_year, category_id,
        total_copies, description, location
    )
    
    print(f"\n{'✓' if success else '✗'} {message}")
    pause()


def update_book(app):
    """Update book information"""
    app.display_header()
    print("UPDATE BOOK")
    print("-"*70)
    
    book_id = get_int_input("Enter Book ID: ", min_value=1)
    book = app.book_manager.get_book_by_id(book_id)
    
    if not book:
        print("\n✗ Book not found!")
        pause()
        return
    
    print(f"\nCurrent: {book.title} by {book.author}")
    print("(Leave blank to keep current value)")
    print()
    
    title = get_user_input(f"Title [{book.title}]: ", required=False)
    author = get_user_input(f"Author [{book.author}]: ", required=False)
    publisher = get_user_input(f"Publisher [{book.publisher}]: ", required=False)
    
    success, message = app.book_manager.update_book(
        book_id,
        title=title if title else None,
        author=author if author else None,
        publisher=publisher if publisher else None
    )
    
    print(f"\n{'✓' if success else '✗'} {message}")
    pause()


def delete_book(app):
    """Delete a book"""
    app.display_header()
    print("DELETE BOOK")
    print("-"*70)
    
    book_id = get_int_input("Enter Book ID: ", min_value=1)
    book = app.book_manager.get_book_by_id(book_id)
    
    if not book:
        print("\n✗ Book not found!")
    else:
        print(f"\nBook: {book.title} by {book.author}")
        if confirm("Are you sure you want to delete this book?"):
            success, message = app.book_manager.delete_book(book_id)
            print(f"\n{'✓' if success else '✗'} {message}")
        else:
            print("\n✗ Operation cancelled")
    
    pause()


def search_books(app):
    """Search for books"""
    app.display_header()
    print("SEARCH BOOKS")
    print("-"*70)
    
    search_term = get_user_input("Search (title/author/ISBN): ", required=False)
    
    if not search_term:
        books = app.book_manager.get_all_books()
    else:
        books = app.book_manager.search_books(search_term=search_term)
    
    if not books:
        print("\nNo books found.")
    else:
        headers = ["ID", "Title", "Author", "Category", "Available/Total", "Status"]
        rows = []
        for book in books:
            rows.append([
                book.book_id,
                book.title[:40],
                book.author[:30],
                book.category_name or "N/A",
                f"{book.available_copies}/{book.total_copies}",
                book.status
            ])
        print_table(headers, rows)
    
    pause()


def view_all_books(app):
    """View all books"""
    app.display_header()
    print("ALL BOOKS")
    print("-"*70)
    
    books = app.book_manager.get_all_books()
    
    if not books:
        print("No books in library.")
    else:
        headers = ["ID", "ISBN", "Title", "Author", "Category", "Available/Total"]
        rows = []
        for book in books:
            rows.append([
                book.book_id,
                book.isbn or "N/A",
                book.title[:35],
                book.author[:25],
                book.category_name or "N/A",
                f"{book.available_copies}/{book.total_copies}"
            ])
        print_table(headers, rows)
    
    pause()


def category_management_menu(app):
    """Category management menu"""
    while True:
        app.display_header()
        print("CATEGORY MANAGEMENT")
        print("-"*70)
        print("1. Add Category")
        print("2. View All Categories")
        print("3. Back")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            add_category(app)
        elif choice == '2':
            view_all_categories(app)
        elif choice == '3':
            break
        else:
            print("Invalid choice!")
            pause()


def add_category(app):
    """Add a new category"""
    app.display_header()
    print("ADD CATEGORY")
    print("-"*70)
    
    name = get_user_input("Category Name: ")
    description = get_user_input("Description (optional): ", required=False)
    
    success, message = app.book_manager.add_category(name, description)
    print(f"\n{'✓' if success else '✗'} {message}")
    pause()


def view_all_categories(app):
    """View all categories"""
    app.display_header()
    print("ALL CATEGORIES")
    print("-"*70)
    
    categories = app.book_manager.get_all_categories()
    
    if not categories:
        print("No categories found.")
    else:
        headers = ["ID", "Name", "Description"]
        rows = []
        for cat in categories:
            rows.append([cat.category_id, cat.category_name, cat.description or "N/A"])
        print_table(headers, rows)
    
    pause()
