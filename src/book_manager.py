"""
Book Management module for Library Management System
"""

from src.database import DatabaseContext
from src.models import Book, Category


class BookManager:
    """Handles all book-related operations"""
    
    def add_book(self, isbn, title, author, publisher=None, publication_year=None,
                 category_id=None, total_copies=1, description=None, location=None):
        """Add a new book to the library"""
        with DatabaseContext() as db:
            # Check if ISBN already exists
            if isbn:
                check_query = "SELECT book_id FROM books WHERE isbn = ?"
                if db.fetch_one(check_query, (isbn,)):
                    return False, "Book with this ISBN already exists"
            
            # Insert new book
            insert_query = """
                INSERT INTO books (isbn, title, author, publisher, publication_year,
                                 category_id, total_copies, available_copies, 
                                 description, location, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'available')
            """
            
            if db.execute(insert_query, (isbn, title, author, publisher, 
                                        publication_year, category_id, total_copies,
                                        total_copies, description, location)):
                book_id = db.get_last_insert_id()
                return True, f"Book added successfully with ID: {book_id}"
            else:
                return False, "Failed to add book"
    
    def update_book(self, book_id, isbn=None, title=None, author=None, 
                   publisher=None, publication_year=None, category_id=None,
                   total_copies=None, description=None, location=None, status=None):
        """Update book information"""
        updates = []
        params = []
        
        if isbn is not None:
            updates.append("isbn = ?")
            params.append(isbn)
        
        if title is not None:
            updates.append("title = ?")
            params.append(title)
        
        if author is not None:
            updates.append("author = ?")
            params.append(author)
        
        if publisher is not None:
            updates.append("publisher = ?")
            params.append(publisher)
        
        if publication_year is not None:
            updates.append("publication_year = ?")
            params.append(publication_year)
        
        if category_id is not None:
            updates.append("category_id = ?")
            params.append(category_id)
        
        if total_copies is not None:
            updates.append("total_copies = ?")
            params.append(total_copies)
        
        if description is not None:
            updates.append("description = ?")
            params.append(description)
        
        if location is not None:
            updates.append("location = ?")
            params.append(location)
        
        if status is not None:
            updates.append("status = ?")
            params.append(status)
        
        if not updates:
            return False, "No updates provided"
        
        updates.append("updated_at = CURRENT_TIMESTAMP")
        params.append(book_id)
        
        with DatabaseContext() as db:
            query = f"UPDATE books SET {', '.join(updates)} WHERE book_id = ?"
            
            if db.execute(query, tuple(params)):
                return True, "Book updated successfully"
            else:
                return False, "Failed to update book"
    
    def delete_book(self, book_id):
        """Delete a book (soft delete by marking as discontinued)"""
        with DatabaseContext() as db:
            # Check if book is currently issued
            check_query = """
                SELECT COUNT(*) as count FROM transactions 
                WHERE book_id = ? AND status = 'issued'
            """
            row = db.fetch_one(check_query, (book_id,))
            
            if row and row['count'] > 0:
                return False, "Cannot delete book that is currently issued"
            
            # Soft delete by changing status
            update_query = """
                UPDATE books 
                SET status = 'discontinued', updated_at = CURRENT_TIMESTAMP 
                WHERE book_id = ?
            """
            
            if db.execute(update_query, (book_id,)):
                return True, "Book deleted successfully"
            else:
                return False, "Failed to delete book"
    
    def get_book_by_id(self, book_id):
        """Get book by ID"""
        with DatabaseContext() as db:
            query = """
                SELECT b.*, c.category_name 
                FROM books b
                LEFT JOIN categories c ON b.category_id = c.category_id
                WHERE b.book_id = ?
            """
            row = db.fetch_one(query, (book_id,))
            return Book.from_db_row(row)
    
    def get_book_by_isbn(self, isbn):
        """Get book by ISBN"""
        with DatabaseContext() as db:
            query = """
                SELECT b.*, c.category_name 
                FROM books b
                LEFT JOIN categories c ON b.category_id = c.category_id
                WHERE b.isbn = ?
            """
            row = db.fetch_one(query, (isbn,))
            return Book.from_db_row(row)
    
    def search_books(self, search_term=None, category_id=None, author=None, 
                    available_only=False):
        """Search books by various criteria"""
        with DatabaseContext() as db:
            query = """
                SELECT b.*, c.category_name 
                FROM books b
                LEFT JOIN categories c ON b.category_id = c.category_id
                WHERE b.status != 'discontinued'
            """
            params = []
            
            if search_term:
                query += " AND (b.title LIKE ? OR b.author LIKE ? OR b.isbn LIKE ?)"
                search_pattern = f"%{search_term}%"
                params.extend([search_pattern, search_pattern, search_pattern])
            
            if category_id:
                query += " AND b.category_id = ?"
                params.append(category_id)
            
            if author:
                query += " AND b.author LIKE ?"
                params.append(f"%{author}%")
            
            if available_only:
                query += " AND b.available_copies > 0 AND b.status = 'available'"
            
            query += " ORDER BY b.title"
            
            rows = db.fetch_all(query, tuple(params) if params else None)
            return [Book.from_db_row(row) for row in rows]
    
    def get_all_books(self, include_discontinued=False):
        """Get all books"""
        with DatabaseContext() as db:
            query = """
                SELECT b.*, c.category_name 
                FROM books b
                LEFT JOIN categories c ON b.category_id = c.category_id
            """
            
            if not include_discontinued:
                query += " WHERE b.status != 'discontinued'"
            
            query += " ORDER BY b.title"
            
            rows = db.fetch_all(query)
            return [Book.from_db_row(row) for row in rows]
    
    def get_available_books(self):
        """Get all available books"""
        return self.search_books(available_only=True)
    
    def update_book_copies(self, book_id, available_change):
        """Update available copies count"""
        with DatabaseContext() as db:
            query = """
                UPDATE books 
                SET available_copies = available_copies + ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE book_id = ?
            """
            
            if db.execute(query, (available_change, book_id)):
                # Update status based on available copies
                update_status_query = """
                    UPDATE books 
                    SET status = CASE 
                        WHEN available_copies > 0 THEN 'available'
                        ELSE 'out_of_stock'
                    END
                    WHERE book_id = ?
                """
                db.execute(update_status_query, (book_id,))
                return True, "Book copies updated"
            else:
                return False, "Failed to update book copies"
    
    # Category Management
    
    def add_category(self, category_name, description=None):
        """Add a new category"""
        with DatabaseContext() as db:
            # Check if category already exists
            check_query = "SELECT category_id FROM categories WHERE category_name = ?"
            if db.fetch_one(check_query, (category_name,)):
                return False, "Category already exists"
            
            insert_query = """
                INSERT INTO categories (category_name, description)
                VALUES (?, ?)
            """
            
            if db.execute(insert_query, (category_name, description)):
                return True, "Category added successfully"
            else:
                return False, "Failed to add category"
    
    def get_all_categories(self):
        """Get all categories"""
        with DatabaseContext() as db:
            query = "SELECT * FROM categories ORDER BY category_name"
            rows = db.fetch_all(query)
            return [Category.from_db_row(row) for row in rows]
    
    def get_category_by_id(self, category_id):
        """Get category by ID"""
        with DatabaseContext() as db:
            query = "SELECT * FROM categories WHERE category_id = ?"
            row = db.fetch_one(query, (category_id,))
            return Category.from_db_row(row)
    
    def get_books_by_category(self, category_id):
        """Get all books in a category"""
        return self.search_books(category_id=category_id)
