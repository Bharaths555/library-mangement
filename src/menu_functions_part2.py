"""
Menu functions for Library Management System - Part 2
Transaction and Report menu implementations
"""

from src.utils import (pause, get_user_input, get_int_input, confirm, print_table,
                       get_current_date)
from config import DEFAULT_ISSUE_DAYS


def transaction_management_menu(app):
    """Transaction management menu"""
    while True:
        app.display_header()
        print("TRANSACTION MANAGEMENT")
        print("-"*70)
        print("1. Issue Book")
        print("2. Return Book")
        print("3. View Issued Books")
        print("4. View Overdue Books")
        print("5. Mark Book as Lost")
        print("6. View Transaction Details")
        print("7. Back to Main Menu")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            issue_book(app)
        elif choice == '2':
            return_book(app)
        elif choice == '3':
            view_issued_books(app)
        elif choice == '4':
            view_overdue_books(app)
        elif choice == '5':
            mark_book_lost(app)
        elif choice == '6':
            view_transaction_details(app)
        elif choice == '7':
            break
        else:
            print("Invalid choice!")
            pause()


def issue_book(app):
    """Issue a book to a user"""
    app.display_header()
    print("ISSUE BOOK")
    print("-"*70)
    
    book_id = get_int_input("Enter Book ID: ", min_value=1)
    book = app.book_manager.get_book_by_id(book_id)
    
    if not book:
        print("\n✗ Book not found!")
        pause()
        return
    
    print(f"\nBook: {book.title} by {book.author}")
    print(f"Available: {book.available_copies}/{book.total_copies}")
    
    if not book.is_available():
        print("\n✗ Book is not available!")
        pause()
        return
    
    user_id = get_int_input("Enter User ID: ", min_value=1)
    user = app.auth_manager.get_user_by_id(user_id)
    
    if not user:
        print("\n✗ User not found!")
        pause()
        return
    
    print(f"User: {user.full_name}")
    
    days = get_int_input(f"Issue for how many days? [{DEFAULT_ISSUE_DAYS}]: ", 
                        min_value=1, required=False) or DEFAULT_ISSUE_DAYS
    
    librarian_id = app.auth_manager.get_current_user().user_id
    
    success, message = app.transaction_manager.issue_book(
        book_id, user_id, librarian_id, days
    )
    
    print(f"\n{'✓' if success else '✗'} {message}")
    pause()


def return_book(app):
    """Return a book"""
    app.display_header()
    print("RETURN BOOK")
    print("-"*70)
    
    transaction_id = get_int_input("Enter Transaction ID: ", min_value=1)
    transaction = app.transaction_manager.get_transaction_by_id(transaction_id)
    
    if not transaction:
        print("\n✗ Transaction not found!")
        pause()
        return
    
    if transaction.status != 'issued':
        print(f"\n✗ Transaction status is '{transaction.status}', cannot return!")
        pause()
        return
    
    print(f"\nBook: {transaction.book_title}")
    print(f"User: {transaction.user_name}")
    print(f"Issue Date: {transaction.issue_date}")
    print(f"Due Date: {transaction.due_date}")
    
    if transaction.is_overdue():
        print("\n⚠ WARNING: Book is overdue! Fine will be calculated.")
    
    notes = get_user_input("Notes (optional): ", required=False)
    
    if confirm("Confirm return?"):
        librarian_id = app.auth_manager.get_current_user().user_id
        success, message = app.transaction_manager.return_book(
            transaction_id, librarian_id, notes
        )
        print(f"\n{'✓' if success else '✗'} {message}")
    else:
        print("\n✗ Operation cancelled")
    
    pause()


def view_issued_books(app):
    """View all currently issued books"""
    app.display_header()
    print("ISSUED BOOKS")
    print("-"*70)
    
    transactions = app.transaction_manager.get_all_transactions(status='issued')
    
    if not transactions:
        print("No books currently issued.")
    else:
        headers = ["Trans ID", "Book Title", "User", "Issue Date", "Due Date", "Status"]
        rows = []
        for trans in transactions:
            status = "Overdue" if trans.is_overdue() else "Active"
            rows.append([
                trans.transaction_id,
                trans.book_title[:35],
                trans.user_name[:25],
                trans.issue_date,
                trans.due_date,
                status
            ])
        print_table(headers, rows)
    
    pause()


def view_overdue_books(app):
    """View all overdue books"""
    app.display_header()
    print("OVERDUE BOOKS")
    print("-"*70)
    
    transactions = app.transaction_manager.get_overdue_transactions()
    
    if not transactions:
        print("No overdue books.")
    else:
        headers = ["Trans ID", "Book Title", "User", "Due Date"]
        rows = []
        for trans in transactions:
            rows.append([
                trans.transaction_id,
                trans.book_title[:40],
                trans.user_name[:30],
                trans.due_date
            ])
        print_table(headers, rows)
    
    pause()


def mark_book_lost(app):
    """Mark a book as lost"""
    app.display_header()
    print("MARK BOOK AS LOST")
    print("-"*70)
    
    transaction_id = get_int_input("Enter Transaction ID: ", min_value=1)
    transaction = app.transaction_manager.get_transaction_by_id(transaction_id)
    
    if not transaction:
        print("\n✗ Transaction not found!")
        pause()
        return
    
    if transaction.status != 'issued':
        print(f"\n✗ Transaction already completed with status: {transaction.status}")
        pause()
        return
    
    print(f"\nBook: {transaction.book_title}")
    print(f"User: {transaction.user_name}")
    
    notes = get_user_input("Notes: ", required=False)
    
    if confirm("Are you sure you want to mark this book as lost?"):
        librarian_id = app.auth_manager.get_current_user().user_id
        success, message = app.transaction_manager.mark_book_lost(
            transaction_id, librarian_id, notes
        )
        print(f"\n{'✓' if success else '✗'} {message}")
    else:
        print("\n✗ Operation cancelled")
    
    pause()


def view_transaction_details(app):
    """View transaction details"""
    app.display_header()
    print("TRANSACTION DETAILS")
    print("-"*70)
    
    transaction_id = get_int_input("Enter Transaction ID: ", min_value=1)
    transaction = app.transaction_manager.get_transaction_by_id(transaction_id)
    
    if not transaction:
        print("\n✗ Transaction not found!")
    else:
        print(f"\nTransaction ID: {transaction.transaction_id}")
        print(f"Book: {transaction.book_title}")
        print(f"User: {transaction.user_name}")
        print(f"Librarian: {transaction.librarian_name or 'N/A'}")
        print(f"Issue Date: {transaction.issue_date}")
        print(f"Due Date: {transaction.due_date}")
        print(f"Return Date: {transaction.return_date or 'Not returned'}")
        print(f"Status: {transaction.status}")
        print(f"Fine Amount: ${transaction.fine_amount:.2f}")
        print(f"Notes: {transaction.notes or 'N/A'}")
    
    pause()


def reports_menu(app):
    """Reports and analytics menu"""
    while True:
        app.display_header()
        print("REPORTS & ANALYTICS")
        print("-"*70)
        print("1. Library Statistics")
        print("2. Inventory Report")
        print("3. Available Books")
        print("4. Issued Books Report")
        print("5. Overdue Books Report")
        print("6. Popular Books")
        print("7. Active Users")
        print("8. Fines Report")
        print("9. Category Distribution")
        print("10. Back to Main Menu")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            view_library_statistics(app)
        elif choice == '2':
            view_inventory_report(app)
        elif choice == '3':
            view_available_books_report(app)
        elif choice == '4':
            view_issued_books_report(app)
        elif choice == '5':
            view_overdue_books_report(app)
        elif choice == '6':
            view_popular_books(app)
        elif choice == '7':
            view_active_users(app)
        elif choice == '8':
            view_fines_report(app)
        elif choice == '9':
            view_category_distribution(app)
        elif choice == '10':
            break
        else:
            print("Invalid choice!")
            pause()


def view_library_statistics(app):
    """View overall library statistics"""
    app.display_header()
    print("LIBRARY STATISTICS")
    print("-"*70)
    
    stats = app.report_manager.get_library_statistics()
    
    print(f"\n📚 Books & Inventory:")
    print(f"   Total Books: {stats['total_books']}")
    print(f"   Total Copies: {stats['total_copies']}")
    print(f"   Available Copies: {stats['available_copies']}")
    print(f"   Categories: {stats['total_categories']}")
    
    print(f"\n📖 Transactions:")
    print(f"   Currently Issued: {stats['issued_books']}")
    print(f"   Overdue Books: {stats['overdue_books']}")
    
    print(f"\n👥 Users:")
    print(f"   Total Users: {stats['total_users']}")
    print(f"   Active Members: {stats['active_members']}")
    
    print(f"\n💰 Fines:")
    print(f"   Unpaid Fines: ${stats['unpaid_fines']:.2f}")
    
    pause()


def view_inventory_report(app):
    """View inventory report"""
    app.display_header()
    print("INVENTORY REPORT")
    print("-"*70)
    
    books = app.report_manager.get_inventory_report()
    
    if not books:
        print("No books in inventory.")
    else:
        headers = ["ID", "Title", "Author", "Category", "Available/Total", "Status"]
        rows = []
        for book in books:
            rows.append([
                book['book_id'],
                book['title'][:35],
                book['author'][:25],
                book['category_name'] or "N/A",
                f"{book['available_copies']}/{book['total_copies']}",
                book['status']
            ])
        print_table(headers, rows)
    
    pause()


def view_available_books_report(app):
    """View available books report"""
    app.display_header()
    print("AVAILABLE BOOKS REPORT")
    print("-"*70)
    
    books = app.report_manager.get_available_books_report()
    
    if not books:
        print("No books currently available.")
    else:
        headers = ["ID", "Title", "Author", "Category", "Available", "Location"]
        rows = []
        for book in books:
            rows.append([
                book['book_id'],
                book['title'][:35],
                book['author'][:25],
                book['category_name'] or "N/A",
                book['available_copies'],
                book['location'] or "N/A"
            ])
        print_table(headers, rows)
    
    pause()


def view_issued_books_report(app):
    """View issued books report"""
    app.display_header()
    print("ISSUED BOOKS REPORT")
    print("-"*70)
    
    books = app.report_manager.get_issued_books_report()
    
    if not books:
        print("No books currently issued.")
    else:
        headers = ["Trans ID", "Title", "User", "Phone", "Issue Date", "Due Date", "Status"]
        rows = []
        for book in books:
            rows.append([
                book['transaction_id'],
                book['title'][:30],
                book['user_name'][:20],
                book['phone'] or "N/A",
                book['issue_date'],
                book['due_date'],
                book['status']
            ])
        print_table(headers, rows)
    
    pause()


def view_overdue_books_report(app):
    """View overdue books report"""
    app.display_header()
    print("OVERDUE BOOKS REPORT")
    print("-"*70)
    
    books = app.report_manager.get_overdue_books_report()
    
    if not books:
        print("No overdue books.")
    else:
        headers = ["Trans ID", "Title", "User", "Phone", "Due Date", "Days Overdue"]
        rows = []
        for book in books:
            rows.append([
                book['transaction_id'],
                book['title'][:30],
                book['user_name'][:20],
                book['phone'] or "N/A",
                book['due_date'],
                book['days_overdue']
            ])
        print_table(headers, rows)
    
    pause()


def view_popular_books(app):
    """View popular books report"""
    app.display_header()
    print("POPULAR BOOKS")
    print("-"*70)
    
    books = app.report_manager.get_popular_books_report()
    
    if not books:
        print("No borrowing data available.")
    else:
        headers = ["Rank", "Title", "Author", "Category", "Times Borrowed"]
        rows = []
        for i, book in enumerate(books, 1):
            rows.append([
                i,
                book['title'][:35],
                book['author'][:25],
                book['category_name'] or "N/A",
                book['borrow_count']
            ])
        print_table(headers, rows)
    
    pause()


def view_active_users(app):
    """View active users report"""
    app.display_header()
    print("ACTIVE USERS")
    print("-"*70)
    
    users = app.report_manager.get_active_users_report()
    
    if not users:
        print("No users with issued books.")
    else:
        headers = ["User ID", "Username", "Full Name", "Email", "Books Issued"]
        rows = []
        for user in users:
            rows.append([
                user['user_id'],
                user['username'],
                user['full_name'][:25],
                user['email'] or "N/A",
                user['books_issued']
            ])
        print_table(headers, rows)
    
    pause()


def view_fines_report(app):
    """View fines report"""
    app.display_header()
    print("FINES REPORT")
    print("-"*70)
    
    print("1. All Fines")
    print("2. Unpaid Fines Only")
    print("3. Paid Fines Only")
    
    choice = get_user_input("\nEnter your choice: ")
    
    if choice == '1':
        fines = app.report_manager.get_fines_report()
    elif choice == '2':
        fines = app.report_manager.get_fines_report(paid=False)
    elif choice == '3':
        fines = app.report_manager.get_fines_report(paid=True)
    else:
        print("Invalid choice!")
        pause()
        return
    
    if not fines:
        print("\nNo fines found.")
    else:
        headers = ["Fine ID", "User", "Phone", "Amount", "Reason", "Status", "Date"]
        rows = []
        for fine in fines:
            status = "Paid" if fine['paid'] else "Unpaid"
            date = fine['paid_date'] if fine['paid'] else fine['created_at']
            rows.append([
                fine['fine_id'],
                fine['user_name'][:20],
                fine['phone'] or "N/A",
                f"${fine['amount']:.2f}",
                fine['reason'][:30] if fine['reason'] else "N/A",
                status,
                date
            ])
        print_table(headers, rows)
    
    pause()


def view_category_distribution(app):
    """View category distribution report"""
    app.display_header()
    print("CATEGORY DISTRIBUTION")
    print("-"*70)
    
    categories = app.report_manager.get_category_distribution()
    
    if not categories:
        print("No categories found.")
    else:
        headers = ["Category", "Number of Books", "Total Copies"]
        rows = []
        for cat in categories:
            rows.append([
                cat['category_name'],
                cat['book_count'],
                cat['total_copies']
            ])
        print_table(headers, rows)
    
    pause()


def my_profile_menu(app):
    """User profile menu"""
    while True:
        app.display_header()
        print("MY PROFILE")
        print("-"*70)
        
        user = app.auth_manager.get_current_user()
        print(f"Username: {user.username}")
        print(f"Full Name: {user.full_name}")
        print(f"Email: {user.email or 'N/A'}")
        print(f"Phone: {user.phone or 'N/A'}")
        print(f"Role: {user.role}")
        print()
        
        print("1. Change Password")
        print("2. Update Profile")
        print("3. Back")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            change_password(app)
        elif choice == '2':
            update_profile(app)
        elif choice == '3':
            break
        else:
            print("Invalid choice!")
            pause()


def change_password(app):
    """Change user password"""
    app.display_header()
    print("CHANGE PASSWORD")
    print("-"*70)
    
    import getpass
    old_password = getpass.getpass("Current Password: ")
    new_password = getpass.getpass("New Password: ")
    confirm_password = getpass.getpass("Confirm New Password: ")
    
    if new_password != confirm_password:
        print("\n✗ Passwords do not match!")
        pause()
        return
    
    user_id = app.auth_manager.get_current_user().user_id
    success, message = app.auth_manager.change_password(
        user_id, old_password, new_password
    )
    
    print(f"\n{'✓' if success else '✗'} {message}")
    pause()


def update_profile(app):
    """Update user profile"""
    app.display_header()
    print("UPDATE PROFILE")
    print("-"*70)
    
    user = app.auth_manager.get_current_user()
    
    print("(Leave blank to keep current value)")
    print()
    
    from src.utils import validate_email, validate_phone
    
    full_name = get_user_input(f"Full Name [{user.full_name}]: ", required=False)
    email = get_user_input(f"Email [{user.email}]: ", required=False,
                          validator=validate_email,
                          error_message="Invalid email format")
    phone = get_user_input(f"Phone [{user.phone}]: ", required=False,
                          validator=validate_phone,
                          error_message="Invalid phone format")
    address = get_user_input(f"Address [{user.address}]: ", required=False)
    
    success, message = app.auth_manager.update_user_profile(
        user.user_id,
        full_name=full_name if full_name else None,
        email=email if email else None,
        phone=phone if phone else None,
        address=address if address else None
    )
    
    print(f"\n{'✓' if success else '✗'} {message}")
    pause()


def view_my_borrowed_books(app):
    """View currently borrowed books for member"""
    app.display_header()
    print("MY BORROWED BOOKS")
    print("-"*70)
    
    user_id = app.auth_manager.get_current_user().user_id
    transactions = app.transaction_manager.get_user_transactions(user_id, status='issued')
    
    if not transactions:
        print("You have no books currently borrowed.")
    else:
        headers = ["Trans ID", "Book Title", "Issue Date", "Due Date", "Status"]
        rows = []
        for trans in transactions:
            status = "Overdue" if trans.is_overdue() else "Active"
            rows.append([
                trans.transaction_id,
                trans.book_title[:40],
                trans.issue_date,
                trans.due_date,
                status
            ])
        print_table(headers, rows)
    
    pause()


def view_my_history(app):
    """View borrowing history for member"""
    app.display_header()
    print("MY BORROWING HISTORY")
    print("-"*70)
    
    user_id = app.auth_manager.get_current_user().user_id
    transactions = app.transaction_manager.get_user_transactions(user_id)
    
    if not transactions:
        print("No borrowing history found.")
    else:
        headers = ["Trans ID", "Book Title", "Issue Date", "Return Date", "Status", "Fine"]
        rows = []
        for trans in transactions:
            rows.append([
                trans.transaction_id,
                trans.book_title[:35],
                trans.issue_date,
                trans.return_date or "N/A",
                trans.status,
                f"${trans.fine_amount:.2f}"
            ])
        print_table(headers, rows)
    
    pause()


def view_my_fines(app):
    """View fines for member"""
    app.display_header()
    print("MY FINES")
    print("-"*70)
    
    user_id = app.auth_manager.get_current_user().user_id
    fines = app.transaction_manager.get_user_fines(user_id)
    
    total_unpaid = app.transaction_manager.get_total_unpaid_fines(user_id)
    
    print(f"Total Unpaid Fines: ${total_unpaid:.2f}\n")
    
    if not fines:
        print("No fines found.")
    else:
        headers = ["Fine ID", "Amount", "Reason", "Status", "Date"]
        rows = []
        for fine in fines:
            status = "Paid" if fine.paid else "Unpaid"
            date = fine.paid_date if fine.paid else fine.created_at
            rows.append([
                fine.fine_id,
                f"${fine.amount:.2f}",
                fine.reason[:40] if fine.reason else "N/A",
                status,
                date
            ])
        print_table(headers, rows)
    
    pause()
