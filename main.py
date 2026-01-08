"""
Main Application File for Library Management System
Console-based interface for the LMS
"""

import sys
import getpass
from src.auth import AuthManager
from src.book_manager import BookManager
from src.transaction_manager import TransactionManager
from src.report_manager import ReportManager
from src.utils import (clear_screen, pause, get_user_input, get_int_input, 
                       confirm, print_table, validate_email, validate_phone, validate_isbn)
from config import APP_NAME, APP_VERSION, ROLE_ADMIN, ROLE_LIBRARIAN, ROLE_MEMBER

# Import menu functions
from src.menu_functions import (user_management_menu, book_management_menu, 
                                search_books, view_all_books)
from src.menu_functions_part2 import (transaction_management_menu, reports_menu,
                                      my_profile_menu, view_my_borrowed_books,
                                      view_my_history, view_my_fines)


class LibraryApp:
    """Main application class"""
    
    def __init__(self):
        self.auth_manager = AuthManager()
        self.book_manager = BookManager()
        self.transaction_manager = TransactionManager()
        self.report_manager = ReportManager()
        self.running = True
    
    def display_header(self):
        """Display application header"""
        clear_screen()
        print("="*70)
        print(f"  {APP_NAME} v{APP_VERSION}".center(70))
        print("="*70)
        if self.auth_manager.is_authenticated():
            user = self.auth_manager.get_current_user()
            print(f"  Logged in as: {user.full_name} ({user.role})".center(70))
            print("="*70)
        print()
    
    def run(self):
        """Main application loop"""
        while self.running:
            if not self.auth_manager.is_authenticated():
                self.show_login_menu()
            else:
                user = self.auth_manager.get_current_user()
                if user.role == ROLE_ADMIN:
                    self.show_admin_menu()
                elif user.role == ROLE_LIBRARIAN:
                    self.show_librarian_menu()
                elif user.role == ROLE_MEMBER:
                    self.show_member_menu()
    
    def show_login_menu(self):
        """Display login menu"""
        self.display_header()
        print("1. Login")
        print("2. Register as Member")
        print("3. Exit")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            self.login()
        elif choice == '2':
            self.register_member()
        elif choice == '3':
            self.running = False
            print("\nThank you for using the Library Management System!")
        else:
            print("Invalid choice!")
            pause()
    
    def login(self):
        """Handle user login"""
        self.display_header()
        print("LOGIN")
        print("-"*70)
        
        username = get_user_input("Username: ")
        password = getpass.getpass("Password: ")
        
        user, message = self.auth_manager.login(username, password)
        
        if user:
            print(f"\n✓ {message}")
            print(f"Welcome, {user.full_name}!")
            pause()
        else:
            print(f"\n✗ {message}")
            pause()
    
    def register_member(self):
        """Register a new member"""
        self.display_header()
        print("MEMBER REGISTRATION")
        print("-"*70)
        
        username = get_user_input("Username: ")
        password = getpass.getpass("Password: ")
        password_confirm = getpass.getpass("Confirm Password: ")
        
        if password != password_confirm:
            print("\n✗ Passwords do not match!")
            pause()
            return
        
        full_name = get_user_input("Full Name: ")
        email = get_user_input("Email (optional): ", required=False, 
                              validator=validate_email, 
                              error_message="Invalid email format")
        phone = get_user_input("Phone (optional): ", required=False,
                              validator=validate_phone,
                              error_message="Invalid phone format")
        address = get_user_input("Address (optional): ", required=False)
        
        success, message = self.auth_manager.register_user(
            username, password, full_name, email, phone, address, ROLE_MEMBER
        )
        
        if success:
            print(f"\n✓ {message}")
            print("You can now login with your credentials.")
        else:
            print(f"\n✗ {message}")
        
        pause()
    
    def show_admin_menu(self):
        """Display admin menu"""
        self.display_header()
        print("ADMIN MENU")
        print("-"*70)
        print("1. User Management")
        print("2. Book Management")
        print("3. Transaction Management")
        print("4. Reports & Analytics")
        print("5. My Profile")
        print("6. Logout")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            user_management_menu(self)
        elif choice == '2':
            book_management_menu(self)
        elif choice == '3':
            transaction_management_menu(self)
        elif choice == '4':
            reports_menu(self)
        elif choice == '5':
            my_profile_menu(self)
        elif choice == '6':
            self.logout()
        else:
            print("Invalid choice!")
            pause()
    
    def show_librarian_menu(self):
        """Display librarian menu"""
        self.display_header()
        print("LIBRARIAN MENU")
        print("-"*70)
        print("1. Book Management")
        print("2. Transaction Management")
        print("3. Reports")
        print("4. My Profile")
        print("5. Logout")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            book_management_menu(self)
        elif choice == '2':
            transaction_management_menu(self)
        elif choice == '3':
            reports_menu(self)
        elif choice == '4':
            my_profile_menu(self)
        elif choice == '5':
            self.logout()
        else:
            print("Invalid choice!")
            pause()
    
    def show_member_menu(self):
        """Display member menu"""
        self.display_header()
        print("MEMBER MENU")
        print("-"*70)
        print("1. Search Books")
        print("2. My Borrowed Books")
        print("3. My Borrowing History")
        print("4. My Fines")
        print("5. My Profile")
        print("6. Logout")
        print()
        
        choice = get_user_input("Enter your choice: ")
        
        if choice == '1':
            search_books(self)
        elif choice == '2':
            view_my_borrowed_books(self)
        elif choice == '3':
            view_my_history(self)
        elif choice == '4':
            view_my_fines(self)
        elif choice == '5':
            my_profile_menu(self)
        elif choice == '6':
            self.logout()
        else:
            print("Invalid choice!")
            pause()
    
    def logout(self):
        """Handle user logout"""
        self.auth_manager.logout()
        print("\n✓ Logged out successfully!")
        pause()


def main():
    """Main entry point"""
    try:
        app = LibraryApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication terminated by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nAn error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
