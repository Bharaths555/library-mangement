"""
Configuration settings for the Library Management System
"""

import os

# Database Configuration
DATABASE_NAME = "library.db"
DATABASE_PATH = os.path.join(os.path.dirname(__file__), DATABASE_NAME)

# Transaction Settings
DEFAULT_ISSUE_DAYS = 14  # Default number of days for book issue
MAX_BOOKS_PER_USER = 5   # Maximum books a user can borrow at once
FINE_PER_DAY = 1.0       # Fine amount per day for overdue books (in dollars)

# User Roles
ROLE_ADMIN = "admin"
ROLE_LIBRARIAN = "librarian"
ROLE_MEMBER = "member"

# Default Admin Credentials (change after first login!)
DEFAULT_ADMIN_USERNAME = "admin"
DEFAULT_ADMIN_PASSWORD = "admin123"

# Application Settings
APP_NAME = "Library Management System"
APP_VERSION = "1.0.0"

# Date Format
DATE_FORMAT = "%Y-%m-%d"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"
