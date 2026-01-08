"""
Report and Analytics module for Library Management System
"""

from src.database import DatabaseContext
from src.models import Book, Transaction, User
from src.utils import get_current_date


class ReportManager:
    """Handles all reporting and analytics operations"""
    
    def get_inventory_report(self):
        """Get complete inventory report of all books"""
        with DatabaseContext() as db:
            query = """
                SELECT b.book_id, b.isbn, b.title, b.author, b.publisher,
                       c.category_name, b.total_copies, b.available_copies,
                       b.status, b.location
                FROM books b
                LEFT JOIN categories c ON b.category_id = c.category_id
                WHERE b.status != 'discontinued'
                ORDER BY b.title
            """
            return db.fetch_all(query)
    
    def get_available_books_report(self):
        """Get report of all available books"""
        with DatabaseContext() as db:
            query = """
                SELECT b.book_id, b.isbn, b.title, b.author, b.publisher,
                       c.category_name, b.available_copies, b.location
                FROM books b
                LEFT JOIN categories c ON b.category_id = c.category_id
                WHERE b.status = 'available' AND b.available_copies > 0
                ORDER BY b.title
            """
            return db.fetch_all(query)
    
    def get_issued_books_report(self):
        """Get report of all currently issued books"""
        with DatabaseContext() as db:
            query = """
                SELECT t.transaction_id, b.title, b.author, u.full_name as user_name,
                       u.phone, t.issue_date, t.due_date,
                       CASE 
                           WHEN t.due_date < ? THEN 'Overdue'
                           ELSE 'Active'
                       END as status
                FROM transactions t
                JOIN books b ON t.book_id = b.book_id
                JOIN users u ON t.user_id = u.user_id
                WHERE t.status = 'issued'
                ORDER BY t.due_date
            """
            return db.fetch_all(query, (get_current_date(),))
    
    def get_overdue_books_report(self):
        """Get report of all overdue books"""
        with DatabaseContext() as db:
            query = """
                SELECT t.transaction_id, b.title, b.author, u.full_name as user_name,
                       u.email, u.phone, t.issue_date, t.due_date,
                       CAST((JULIANDAY(?) - JULIANDAY(t.due_date)) AS INTEGER) as days_overdue
                FROM transactions t
                JOIN books b ON t.book_id = b.book_id
                JOIN users u ON t.user_id = u.user_id
                WHERE t.status = 'issued' AND t.due_date < ?
                ORDER BY days_overdue DESC
            """
            current_date = get_current_date()
            return db.fetch_all(query, (current_date, current_date))
    
    def get_user_borrowing_history(self, user_id):
        """Get complete borrowing history for a user"""
        with DatabaseContext() as db:
            query = """
                SELECT t.transaction_id, b.title, b.author, t.issue_date, 
                       t.due_date, t.return_date, t.status, t.fine_amount
                FROM transactions t
                JOIN books b ON t.book_id = b.book_id
                WHERE t.user_id = ?
                ORDER BY t.issue_date DESC
            """
            return db.fetch_all(query, (user_id,))
    
    def get_book_issue_history(self, book_id):
        """Get complete issue history for a book"""
        with DatabaseContext() as db:
            query = """
                SELECT t.transaction_id, u.full_name as user_name, t.issue_date,
                       t.due_date, t.return_date, t.status
                FROM transactions t
                JOIN users u ON t.user_id = u.user_id
                WHERE t.book_id = ?
                ORDER BY t.issue_date DESC
            """
            return db.fetch_all(query, (book_id,))
    
    def get_popular_books_report(self, limit=10):
        """Get most frequently borrowed books"""
        with DatabaseContext() as db:
            query = """
                SELECT b.book_id, b.title, b.author, c.category_name,
                       COUNT(t.transaction_id) as borrow_count
                FROM books b
                LEFT JOIN categories c ON b.category_id = c.category_id
                LEFT JOIN transactions t ON b.book_id = t.book_id
                WHERE b.status != 'discontinued'
                GROUP BY b.book_id, b.title, b.author, c.category_name
                ORDER BY borrow_count DESC
                LIMIT ?
            """
            return db.fetch_all(query, (limit,))
    
    def get_active_users_report(self):
        """Get users with currently issued books"""
        with DatabaseContext() as db:
            query = """
                SELECT u.user_id, u.username, u.full_name, u.email, u.phone,
                       COUNT(t.transaction_id) as books_issued
                FROM users u
                JOIN transactions t ON u.user_id = t.user_id
                WHERE t.status = 'issued'
                GROUP BY u.user_id, u.username, u.full_name, u.email, u.phone
                ORDER BY books_issued DESC
            """
            return db.fetch_all(query)
    
    def get_fines_report(self, paid=None):
        """Get fines report"""
        with DatabaseContext() as db:
            query = """
                SELECT f.fine_id, u.full_name as user_name, u.phone,
                       f.amount, f.reason, f.paid, f.paid_date, f.created_at
                FROM fines f
                JOIN users u ON f.user_id = u.user_id
                WHERE 1=1
            """
            params = []
            
            if paid is not None:
                query += " AND f.paid = ?"
                params.append(1 if paid else 0)
            
            query += " ORDER BY f.created_at DESC"
            
            return db.fetch_all(query, tuple(params) if params else None)
    
    def get_library_statistics(self):
        """Get overall library statistics"""
        with DatabaseContext() as db:
            stats = {}
            
            # Total books
            row = db.fetch_one("SELECT COUNT(*) as count FROM books WHERE status != 'discontinued'")
            stats['total_books'] = row['count'] if row else 0
            
            # Total copies
            row = db.fetch_one("SELECT SUM(total_copies) as count FROM books WHERE status != 'discontinued'")
            stats['total_copies'] = row['count'] if row else 0
            
            # Available copies
            row = db.fetch_one("SELECT SUM(available_copies) as count FROM books WHERE status = 'available'")
            stats['available_copies'] = row['count'] if row else 0
            
            # Currently issued
            row = db.fetch_one("SELECT COUNT(*) as count FROM transactions WHERE status = 'issued'")
            stats['issued_books'] = row['count'] if row else 0
            
            # Overdue books
            current_date = get_current_date()
            row = db.fetch_one("SELECT COUNT(*) as count FROM transactions WHERE status = 'issued' AND due_date < ?", 
                             (current_date,))
            stats['overdue_books'] = row['count'] if row else 0
            
            # Total users
            row = db.fetch_one("SELECT COUNT(*) as count FROM users WHERE is_active = 1")
            stats['total_users'] = row['count'] if row else 0
            
            # Active members (with issued books)
            row = db.fetch_one("""
                SELECT COUNT(DISTINCT user_id) as count 
                FROM transactions WHERE status = 'issued'
            """)
            stats['active_members'] = row['count'] if row else 0
            
            # Total unpaid fines
            row = db.fetch_one("SELECT SUM(amount) as total FROM fines WHERE paid = 0")
            stats['unpaid_fines'] = row['total'] if row and row['total'] else 0.0
            
            # Total categories
            row = db.fetch_one("SELECT COUNT(*) as count FROM categories")
            stats['total_categories'] = row['count'] if row else 0
            
            return stats
    
    def get_category_distribution(self):
        """Get book distribution by category"""
        with DatabaseContext() as db:
            query = """
                SELECT c.category_name, COUNT(b.book_id) as book_count,
                       SUM(b.total_copies) as total_copies
                FROM categories c
                LEFT JOIN books b ON c.category_id = b.category_id 
                    AND b.status != 'discontinued'
                GROUP BY c.category_id, c.category_name
                ORDER BY book_count DESC
            """
            return db.fetch_all(query)
    
    def get_monthly_statistics(self, year, month):
        """Get statistics for a specific month"""
        with DatabaseContext() as db:
            stats = {}
            
            date_filter = f"{year}-{month:02d}-%"
            
            # Books issued this month
            row = db.fetch_one("""
                SELECT COUNT(*) as count 
                FROM transactions 
                WHERE issue_date LIKE ?
            """, (date_filter,))
            stats['books_issued'] = row['count'] if row else 0
            
            # Books returned this month
            row = db.fetch_one("""
                SELECT COUNT(*) as count 
                FROM transactions 
                WHERE return_date LIKE ?
            """, (date_filter,))
            stats['books_returned'] = row['count'] if row else 0
            
            # New users this month
            row = db.fetch_one("""
                SELECT COUNT(*) as count 
                FROM users 
                WHERE created_at LIKE ?
            """, (date_filter,))
            stats['new_users'] = row['count'] if row else 0
            
            # Fines collected this month
            row = db.fetch_one("""
                SELECT SUM(amount) as total 
                FROM fines 
                WHERE paid = 1 AND paid_date LIKE ?
            """, (date_filter,))
            stats['fines_collected'] = row['total'] if row and row['total'] else 0.0
            
            return stats
