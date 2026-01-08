"""
Data models for Library Management System
"""

from datetime import datetime
from config import DATE_FORMAT, DATETIME_FORMAT


class User:
    """User model"""
    
    def __init__(self, user_id=None, username=None, password_hash=None, 
                 full_name=None, email=None, phone=None, address=None,
                 role=None, is_active=True, created_at=None, updated_at=None):
        self.user_id = user_id
        self.username = username
        self.password_hash = password_hash
        self.full_name = full_name
        self.email = email
        self.phone = phone
        self.address = address
        self.role = role
        self.is_active = is_active
        self.created_at = created_at
        self.updated_at = updated_at
    
    @staticmethod
    def from_db_row(row):
        """Create User object from database row"""
        if row is None:
            return None
        return User(
            user_id=row['user_id'],
            username=row['username'],
            password_hash=row['password_hash'],
            full_name=row['full_name'],
            email=row['email'],
            phone=row['phone'],
            address=row['address'],
            role=row['role'],
            is_active=bool(row['is_active']),
            created_at=row['created_at'],
            updated_at=row['updated_at']
        )
    
    def __repr__(self):
        return f"User(id={self.user_id}, username={self.username}, role={self.role})"


class Book:
    """Book model"""
    
    def __init__(self, book_id=None, isbn=None, title=None, author=None,
                 publisher=None, publication_year=None, category_id=None,
                 category_name=None, total_copies=1, available_copies=1,
                 description=None, location=None, status='available',
                 created_at=None, updated_at=None):
        self.book_id = book_id
        self.isbn = isbn
        self.title = title
        self.author = author
        self.publisher = publisher
        self.publication_year = publication_year
        self.category_id = category_id
        self.category_name = category_name
        self.total_copies = total_copies
        self.available_copies = available_copies
        self.description = description
        self.location = location
        self.status = status
        self.created_at = created_at
        self.updated_at = updated_at
    
    @staticmethod
    def from_db_row(row):
        """Create Book object from database row"""
        if row is None:
            return None
        return Book(
            book_id=row['book_id'],
            isbn=row['isbn'] if 'isbn' in row.keys() else None,
            title=row['title'],
            author=row['author'],
            publisher=row['publisher'] if 'publisher' in row.keys() else None,
            publication_year=row['publication_year'] if 'publication_year' in row.keys() else None,
            category_id=row['category_id'] if 'category_id' in row.keys() else None,
            category_name=row['category_name'] if 'category_name' in row.keys() else None,
            total_copies=row['total_copies'] if 'total_copies' in row.keys() else 1,
            available_copies=row['available_copies'] if 'available_copies' in row.keys() else 0,
            description=row['description'] if 'description' in row.keys() else None,
            location=row['location'] if 'location' in row.keys() else None,
            status=row['status'] if 'status' in row.keys() else 'available',
            created_at=row['created_at'] if 'created_at' in row.keys() else None,
            updated_at=row['updated_at'] if 'updated_at' in row.keys() else None
        )
    
    def is_available(self):
        """Check if book is available for issue"""
        return self.available_copies > 0 and self.status == 'available'
    
    def __repr__(self):
        return f"Book(id={self.book_id}, title={self.title}, available={self.available_copies}/{self.total_copies})"


class Transaction:
    """Transaction model"""
    
    def __init__(self, transaction_id=None, book_id=None, user_id=None,
                 librarian_id=None, issue_date=None, due_date=None,
                 return_date=None, status='issued', fine_amount=0.0,
                 fine_paid=False, notes=None, created_at=None, updated_at=None,
                 book_title=None, user_name=None, librarian_name=None):
        self.transaction_id = transaction_id
        self.book_id = book_id
        self.user_id = user_id
        self.librarian_id = librarian_id
        self.issue_date = issue_date
        self.due_date = due_date
        self.return_date = return_date
        self.status = status
        self.fine_amount = fine_amount
        self.fine_paid = fine_paid
        self.notes = notes
        self.created_at = created_at
        self.updated_at = updated_at
        # Additional fields from joins
        self.book_title = book_title
        self.user_name = user_name
        self.librarian_name = librarian_name
    
    @staticmethod
    def from_db_row(row):
        """Create Transaction object from database row"""
        if row is None:
            return None
        return Transaction(
            transaction_id=row['transaction_id'],
            book_id=row['book_id'],
            user_id=row['user_id'],
            librarian_id=row['librarian_id'] if 'librarian_id' in row.keys() else None,
            issue_date=row['issue_date'],
            due_date=row['due_date'],
            return_date=row['return_date'] if 'return_date' in row.keys() else None,
            status=row['status'],
            fine_amount=row['fine_amount'] if 'fine_amount' in row.keys() else 0.0,
            fine_paid=bool(row['fine_paid']) if 'fine_paid' in row.keys() else False,
            notes=row['notes'] if 'notes' in row.keys() else None,
            created_at=row['created_at'] if 'created_at' in row.keys() else None,
            updated_at=row['updated_at'] if 'updated_at' in row.keys() else None,
            book_title=row['book_title'] if 'book_title' in row.keys() else None,
            user_name=row['user_name'] if 'user_name' in row.keys() else None,
            librarian_name=row['librarian_name'] if 'librarian_name' in row.keys() else None
        )
    
    def is_overdue(self):
        """Check if transaction is overdue"""
        if self.status == 'returned':
            return False
        due_date = datetime.strptime(self.due_date, DATE_FORMAT).date()
        return datetime.now().date() > due_date
    
    def __repr__(self):
        return f"Transaction(id={self.transaction_id}, book_id={self.book_id}, status={self.status})"


class Category:
    """Category model"""
    
    def __init__(self, category_id=None, category_name=None, 
                 description=None, created_at=None):
        self.category_id = category_id
        self.category_name = category_name
        self.description = description
        self.created_at = created_at
    
    @staticmethod
    def from_db_row(row):
        """Create Category object from database row"""
        if row is None:
            return None
        return Category(
            category_id=row['category_id'],
            category_name=row['category_name'],
            description=row['description'] if 'description' in row.keys() else None,
            created_at=row['created_at'] if 'created_at' in row.keys() else None
        )
    
    def __repr__(self):
        return f"Category(id={self.category_id}, name={self.category_name})"


class Fine:
    """Fine model"""
    
    def __init__(self, fine_id=None, transaction_id=None, user_id=None,
                 amount=0.0, reason=None, paid=False, paid_date=None,
                 created_at=None):
        self.fine_id = fine_id
        self.transaction_id = transaction_id
        self.user_id = user_id
        self.amount = amount
        self.reason = reason
        self.paid = paid
        self.paid_date = paid_date
        self.created_at = created_at
    
    @staticmethod
    def from_db_row(row):
        """Create Fine object from database row"""
        if row is None:
            return None
        return Fine(
            fine_id=row['fine_id'],
            transaction_id=row['transaction_id'],
            user_id=row['user_id'],
            amount=row['amount'],
            reason=row['reason'] if 'reason' in row.keys() else None,
            paid=bool(row['paid']),
            paid_date=row['paid_date'] if 'paid_date' in row.keys() else None,
            created_at=row['created_at'] if 'created_at' in row.keys() else None
        )
    
    def __repr__(self):
        return f"Fine(id={self.fine_id}, amount=${self.amount}, paid={self.paid})"
