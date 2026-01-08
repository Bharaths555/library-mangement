"""
Database module for Library Management System
Handles all database connections and operations
"""

import sqlite3
import os
from datetime import datetime
from config import DATABASE_PATH


class Database:
    """Database connection and operations handler"""
    
    def __init__(self, db_path=None):
        """Initialize database connection"""
        self.db_path = db_path or DATABASE_PATH
        self.connection = None
        self.cursor = None
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row  # Enable column access by name
            self.cursor = self.connection.cursor()
            # Enable foreign key support
            self.cursor.execute("PRAGMA foreign_keys = ON")
            return True
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            return False
    
    def disconnect(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            self.connection = None
            self.cursor = None
    
    def commit(self):
        """Commit transaction"""
        if self.connection:
            self.connection.commit()
    
    def rollback(self):
        """Rollback transaction"""
        if self.connection:
            self.connection.rollback()
    
    def execute(self, query, params=None):
        """Execute a single query"""
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return True
        except sqlite3.Error as e:
            print(f"Query execution error: {e}")
            return False
    
    def execute_script(self, script):
        """Execute multiple SQL statements"""
        try:
            self.cursor.executescript(script)
            return True
        except sqlite3.Error as e:
            print(f"Script execution error: {e}")
            return False
    
    def fetch_one(self, query, params=None):
        """Fetch single row"""
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return self.cursor.fetchone()
        except sqlite3.Error as e:
            print(f"Fetch error: {e}")
            return None
    
    def fetch_all(self, query, params=None):
        """Fetch all rows"""
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Fetch error: {e}")
            return []
    
    def get_last_insert_id(self):
        """Get the last inserted row ID"""
        return self.cursor.lastrowid
    
    def table_exists(self, table_name):
        """Check if a table exists in the database"""
        query = "SELECT name FROM sqlite_master WHERE type='table' AND name=?"
        result = self.fetch_one(query, (table_name,))
        return result is not None
    
    def initialize_database(self):
        """Initialize database with schema"""
        schema_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                                   'database', 'schema.sql')
        
        if not os.path.exists(schema_file):
            print(f"Schema file not found: {schema_file}")
            return False
        
        try:
            with open(schema_file, 'r') as f:
                schema = f.read()
            
            if self.execute_script(schema):
                self.commit()
                print("Database schema created successfully!")
                return True
            return False
        except Exception as e:
            print(f"Error initializing database: {e}")
            return False
    
    def load_sample_data(self):
        """Load sample data into database"""
        sample_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                                   'database', 'sample_data.sql')
        
        if not os.path.exists(sample_file):
            print(f"Sample data file not found: {sample_file}")
            return False
        
        try:
            with open(sample_file, 'r') as f:
                sample_data = f.read()
            
            if self.execute_script(sample_data):
                self.commit()
                print("Sample data loaded successfully!")
                return True
            return False
        except Exception as e:
            print(f"Error loading sample data: {e}")
            return False


# Context manager support for automatic connection handling
class DatabaseContext:
    """Context manager for database operations"""
    
    def __init__(self, db_path=None):
        self.db = Database(db_path)
    
    def __enter__(self):
        self.db.connect()
        return self.db
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.db.commit()
        else:
            self.db.rollback()
        self.db.disconnect()
        return False
