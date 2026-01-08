"""
Transaction Management module for Library Management System
Handles book issue, return, and fine management
"""

from datetime import datetime, timedelta
from src.database import DatabaseContext
from src.models import Transaction, Fine
from src.utils import calculate_due_date, calculate_fine, get_current_date, parse_date
from config import DEFAULT_ISSUE_DAYS, FINE_PER_DAY, MAX_BOOKS_PER_USER


class TransactionManager:
    """Handles all transaction-related operations"""
    
    def issue_book(self, book_id, user_id, librarian_id, days=DEFAULT_ISSUE_DAYS):
        """Issue a book to a user"""
        with DatabaseContext() as db:
            # Check if book exists and is available
            book_query = """
                SELECT book_id, title, available_copies, status 
                FROM books WHERE book_id = ?
            """
            book = db.fetch_one(book_query, (book_id,))
            
            if not book:
                return False, "Book not found"
            
            if book['available_copies'] <= 0:
                return False, "Book is not available"
            
            if book['status'] != 'available':
                return False, f"Book status is '{book['status']}'"
            
            # Check if user has reached maximum books limit
            count_query = """
                SELECT COUNT(*) as count FROM transactions 
                WHERE user_id = ? AND status = 'issued'
            """
            count = db.fetch_one(count_query, (user_id,))
            
            if count and count['count'] >= MAX_BOOKS_PER_USER:
                return False, f"User has reached maximum limit of {MAX_BOOKS_PER_USER} books"
            
            # Check if user already has this book issued
            duplicate_query = """
                SELECT transaction_id FROM transactions 
                WHERE user_id = ? AND book_id = ? AND status = 'issued'
            """
            if db.fetch_one(duplicate_query, (user_id, book_id)):
                return False, "User already has this book issued"
            
            # Check if user has unpaid fines
            fine_query = """
                SELECT SUM(amount) as total_fine FROM fines 
                WHERE user_id = ? AND paid = 0
            """
            fine_row = db.fetch_one(fine_query, (user_id,))
            if fine_row and fine_row['total_fine'] and fine_row['total_fine'] > 0:
                return False, f"User has unpaid fines: ${fine_row['total_fine']:.2f}"
            
            # Calculate dates
            issue_date = get_current_date()
            due_date = calculate_due_date(issue_date, days)
            
            # Create transaction
            insert_query = """
                INSERT INTO transactions (book_id, user_id, librarian_id, 
                                        issue_date, due_date, status)
                VALUES (?, ?, ?, ?, ?, 'issued')
            """
            
            if not db.execute(insert_query, (book_id, user_id, librarian_id, 
                                            issue_date, due_date)):
                return False, "Failed to create transaction"
            
            transaction_id = db.get_last_insert_id()
            
            # Update book available copies
            update_query = """
                UPDATE books 
                SET available_copies = available_copies - 1,
                    updated_at = CURRENT_TIMESTAMP
                WHERE book_id = ?
            """
            db.execute(update_query, (book_id,))
            
            # Update book status if out of stock
            status_query = """
                UPDATE books 
                SET status = CASE 
                    WHEN available_copies = 0 THEN 'out_of_stock'
                    ELSE 'available'
                END
                WHERE book_id = ?
            """
            db.execute(status_query, (book_id,))
            
            return True, f"Book issued successfully. Transaction ID: {transaction_id}, Due date: {due_date}"
    
    def return_book(self, transaction_id, librarian_id, notes=None):
        """Return a book and calculate fines if overdue"""
        with DatabaseContext() as db:
            # Get transaction details
            trans_query = """
                SELECT t.*, b.title, u.full_name
                FROM transactions t
                JOIN books b ON t.book_id = b.book_id
                JOIN users u ON t.user_id = u.user_id
                WHERE t.transaction_id = ? AND t.status = 'issued'
            """
            trans = db.fetch_one(trans_query, (transaction_id,))
            
            if not trans:
                return False, "Transaction not found or already completed"
            
            return_date = get_current_date()
            due_date = trans['due_date']
            
            # Calculate fine if overdue
            fine_amount = calculate_fine(due_date, return_date, FINE_PER_DAY)
            
            # Update transaction
            update_query = """
                UPDATE transactions 
                SET return_date = ?,
                    status = 'returned',
                    fine_amount = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE transaction_id = ?
            """
            
            if notes:
                update_query = """
                    UPDATE transactions 
                    SET return_date = ?,
                        status = 'returned',
                        fine_amount = ?,
                        notes = ?,
                        updated_at = CURRENT_TIMESTAMP
                    WHERE transaction_id = ?
                """
                db.execute(update_query, (return_date, fine_amount, notes, transaction_id))
            else:
                db.execute(update_query, (return_date, fine_amount, transaction_id))
            
            # Create fine record if applicable
            if fine_amount > 0:
                fine_query = """
                    INSERT INTO fines (transaction_id, user_id, amount, reason)
                    VALUES (?, ?, ?, ?)
                """
                reason = f"Late return - {int((parse_date(return_date) - parse_date(due_date)).days)} days overdue"
                db.execute(fine_query, (transaction_id, trans['user_id'], 
                                       fine_amount, reason))
            
            # Update book available copies
            book_update_query = """
                UPDATE books 
                SET available_copies = available_copies + 1,
                    status = 'available',
                    updated_at = CURRENT_TIMESTAMP
                WHERE book_id = ?
            """
            db.execute(book_update_query, (trans['book_id'],))
            
            message = f"Book returned successfully."
            if fine_amount > 0:
                message += f" Fine: ${fine_amount:.2f}"
            
            return True, message
    
    def mark_book_lost(self, transaction_id, librarian_id, notes=None):
        """Mark a book as lost"""
        with DatabaseContext() as db:
            # Get transaction details
            trans_query = """
                SELECT * FROM transactions 
                WHERE transaction_id = ? AND status = 'issued'
            """
            trans = db.fetch_one(trans_query, (transaction_id,))
            
            if not trans:
                return False, "Transaction not found or already completed"
            
            # Update transaction
            update_query = """
                UPDATE transactions 
                SET status = 'lost',
                    notes = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE transaction_id = ?
            """
            db.execute(update_query, (notes or "Book marked as lost", transaction_id))
            
            # Reduce total copies in books table
            book_update_query = """
                UPDATE books 
                SET total_copies = total_copies - 1,
                    updated_at = CURRENT_TIMESTAMP
                WHERE book_id = ?
            """
            db.execute(book_update_query, (trans['book_id'],))
            
            return True, "Book marked as lost"
    
    def get_transaction_by_id(self, transaction_id):
        """Get transaction by ID with related information"""
        with DatabaseContext() as db:
            query = """
                SELECT t.*,
                       b.title as book_title,
                       u.full_name as user_name,
                       l.full_name as librarian_name
                FROM transactions t
                JOIN books b ON t.book_id = b.book_id
                JOIN users u ON t.user_id = u.user_id
                LEFT JOIN users l ON t.librarian_id = l.user_id
                WHERE t.transaction_id = ?
            """
            row = db.fetch_one(query, (transaction_id,))
            return Transaction.from_db_row(row)
    
    def get_user_transactions(self, user_id, status=None):
        """Get all transactions for a user"""
        with DatabaseContext() as db:
            query = """
                SELECT t.*,
                       b.title as book_title,
                       u.full_name as user_name,
                       l.full_name as librarian_name
                FROM transactions t
                JOIN books b ON t.book_id = b.book_id
                JOIN users u ON t.user_id = u.user_id
                LEFT JOIN users l ON t.librarian_id = l.user_id
                WHERE t.user_id = ?
            """
            params = [user_id]
            
            if status:
                query += " AND t.status = ?"
                params.append(status)
            
            query += " ORDER BY t.issue_date DESC"
            
            rows = db.fetch_all(query, tuple(params))
            return [Transaction.from_db_row(row) for row in rows]
    
    def get_book_transactions(self, book_id, status=None):
        """Get all transactions for a book"""
        with DatabaseContext() as db:
            query = """
                SELECT t.*,
                       b.title as book_title,
                       u.full_name as user_name,
                       l.full_name as librarian_name
                FROM transactions t
                JOIN books b ON t.book_id = b.book_id
                JOIN users u ON t.user_id = u.user_id
                LEFT JOIN users l ON t.librarian_id = l.user_id
                WHERE t.book_id = ?
            """
            params = [book_id]
            
            if status:
                query += " AND t.status = ?"
                params.append(status)
            
            query += " ORDER BY t.issue_date DESC"
            
            rows = db.fetch_all(query, tuple(params))
            return [Transaction.from_db_row(row) for row in rows]
    
    def get_all_transactions(self, status=None):
        """Get all transactions"""
        with DatabaseContext() as db:
            query = """
                SELECT t.*,
                       b.title as book_title,
                       u.full_name as user_name,
                       l.full_name as librarian_name
                FROM transactions t
                JOIN books b ON t.book_id = b.book_id
                JOIN users u ON t.user_id = u.user_id
                LEFT JOIN users l ON t.librarian_id = l.user_id
                WHERE 1=1
            """
            params = []
            
            if status:
                query += " AND t.status = ?"
                params.append(status)
            
            query += " ORDER BY t.issue_date DESC"
            
            rows = db.fetch_all(query, tuple(params) if params else None)
            return [Transaction.from_db_row(row) for row in rows]
    
    def get_overdue_transactions(self):
        """Get all overdue transactions"""
        with DatabaseContext() as db:
            current_date = get_current_date()
            query = """
                SELECT t.*,
                       b.title as book_title,
                       u.full_name as user_name,
                       l.full_name as librarian_name
                FROM transactions t
                JOIN books b ON t.book_id = b.book_id
                JOIN users u ON t.user_id = u.user_id
                LEFT JOIN users l ON t.librarian_id = l.user_id
                WHERE t.status = 'issued' AND t.due_date < ?
                ORDER BY t.due_date
            """
            
            rows = db.fetch_all(query, (current_date,))
            return [Transaction.from_db_row(row) for row in rows]
    
    # Fine Management
    
    def get_user_fines(self, user_id, paid=None):
        """Get all fines for a user"""
        with DatabaseContext() as db:
            query = "SELECT * FROM fines WHERE user_id = ?"
            params = [user_id]
            
            if paid is not None:
                query += " AND paid = ?"
                params.append(1 if paid else 0)
            
            query += " ORDER BY created_at DESC"
            
            rows = db.fetch_all(query, tuple(params))
            return [Fine.from_db_row(row) for row in rows]
    
    def pay_fine(self, fine_id):
        """Mark a fine as paid"""
        with DatabaseContext() as db:
            query = """
                UPDATE fines 
                SET paid = 1, paid_date = ? 
                WHERE fine_id = ?
            """
            
            if db.execute(query, (get_current_date(), fine_id)):
                return True, "Fine paid successfully"
            else:
                return False, "Failed to update fine"
    
    def get_total_unpaid_fines(self, user_id):
        """Get total unpaid fines for a user"""
        with DatabaseContext() as db:
            query = """
                SELECT COALESCE(SUM(amount), 0) as total 
                FROM fines 
                WHERE user_id = ? AND paid = 0
            """
            row = db.fetch_one(query, (user_id,))
            return row['total'] if row else 0.0
