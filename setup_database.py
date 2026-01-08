"""
Database Setup Script for Library Management System
Run this script to initialize the database with schema and sample data
"""

import os
import sys
from src.database import Database
from src.utils import hash_password
from config import DATABASE_PATH, DEFAULT_ADMIN_USERNAME, DEFAULT_ADMIN_PASSWORD


def setup_database():
    """Initialize database with schema and default admin user"""
    print("="*60)
    print("Library Management System - Database Setup")
    print("="*60)
    
    # Check if database already exists
    if os.path.exists(DATABASE_PATH):
        response = input("\nDatabase already exists. Do you want to recreate it? (y/n): ")
        if response.lower() != 'y':
            print("Setup cancelled.")
            return False
        
        # Backup existing database
        backup_path = DATABASE_PATH + ".backup"
        try:
            import shutil
            shutil.copy2(DATABASE_PATH, backup_path)
            print(f"Existing database backed up to: {backup_path}")
        except Exception as e:
            print(f"Warning: Could not backup database: {e}")
        
        # Remove existing database
        try:
            os.remove(DATABASE_PATH)
            print("Existing database removed.")
        except Exception as e:
            print(f"Error removing database: {e}")
            return False
    
    # Create database instance
    db = Database()
    
    # Connect to database
    print("\nConnecting to database...")
    if not db.connect():
        print("Failed to connect to database!")
        return False
    print("Connected successfully!")
    
    # Create schema
    print("\nCreating database schema...")
    if not db.initialize_database():
        print("Failed to create database schema!")
        db.disconnect()
        return False
    print("Schema created successfully!")
    
    # Create default admin user
    print("\nCreating default admin user...")
    admin_hash = hash_password(DEFAULT_ADMIN_PASSWORD)
    admin_query = """
        INSERT INTO users (username, password_hash, full_name, email, role, is_active)
        VALUES (?, ?, 'System Administrator', 'admin@library.com', 'admin', 1)
    """
    
    if db.execute(admin_query, (DEFAULT_ADMIN_USERNAME, admin_hash)):
        db.commit()
        print(f"Default admin user created!")
        print(f"  Username: {DEFAULT_ADMIN_USERNAME}")
        print(f"  Password: {DEFAULT_ADMIN_PASSWORD}")
        print("\n  *** IMPORTANT: Change the admin password after first login! ***")
    else:
        print("Failed to create admin user!")
        db.disconnect()
        return False
    
    # Ask if user wants to load sample data
    response = input("\nDo you want to load sample data (books and categories)? (y/n): ")
    if response.lower() == 'y':
        print("\nLoading sample data...")
        if db.load_sample_data():
            print("Sample data loaded successfully!")
        else:
            print("Failed to load sample data (but database is ready to use)")
    
    # Disconnect
    db.disconnect()
    
    print("\n" + "="*60)
    print("Database setup completed successfully!")
    print("="*60)
    print("\nYou can now run the application using: python main.py")
    print()
    
    return True


if __name__ == "__main__":
    try:
        success = setup_database()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\nError during setup: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
