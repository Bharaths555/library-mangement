# Library Management System (LMS)

A comprehensive Library Management System built with Python and SQLite to manage library operations including book inventory, user management, and transaction tracking.

## Features

### 1. User Management
- **User Registration & Authentication**: Secure login system with password hashing
- **Role-Based Access Control**: Different privileges for Admin, Librarian, and Members
- **User Profiles**: Track user information and borrowing history

### 2. Book Management
- **Add/Update/Delete Books**: Complete CRUD operations for book inventory
- **Search & Filter**: Search books by title, author, ISBN, category, or availability
- **Track Book Status**: Available, Issued, Lost, Out-of-Stock
- **Book Categories**: Organize books by genres and categories

### 3. Transaction Management
- **Issue Books**: Record book checkouts with due dates
- **Return Books**: Process book returns and calculate fines
- **Fine Calculation**: Automatic fine calculation for overdue books
- **Transaction History**: Complete audit trail of all transactions

### 4. Reporting & Analytics
- **Available Books Report**: View all available books in inventory
- **Issued Books Report**: Track all currently issued books
- **Overdue Books**: Identify overdue books and users
- **User Activity**: View borrowing history for any user
- **Popular Books**: Analytics on most borrowed books

## Technology Stack

- **Database**: SQLite (can be easily migrated to MySQL/PostgreSQL)
- **Backend**: Python 3.x
- **Libraries**: 
  - `sqlite3` - Database operations
  - `hashlib` - Password hashing
  - `datetime` - Date/time operations
  - `getpass` - Secure password input

## Database Schema

### Tables
1. **users** - Store user information and credentials
2. **books** - Store book inventory
3. **transactions** - Track book issue/return transactions
4. **categories** - Book categories/genres
5. **fines** - Track fines for overdue books

## Installation & Setup

1. **Clone or download the project**
```bash
# No external dependencies required - uses Python standard library
```

2. **Initialize the database**
```bash
python setup_database.py
```

3. **Run the application**
```bash
python main.py
```

## Usage

### First Time Setup
The system creates a default admin account:
- **Username**: `admin`
- **Password**: `admin123`

**Important**: Change the admin password after first login!

### User Roles

1. **Admin**
   - Full system access
   - Manage users (add librarians and members)
   - View all reports
   - Manage book inventory

2. **Librarian**
   - Manage books (add, update, delete)
   - Issue and return books
   - View reports
   - Manage member accounts

3. **Member**
   - Search and view books
   - View personal borrowing history
   - Check fines and due dates

## Project Structure

```
library-management-system/
├── README.md                 # Project documentation
├── database/
│   ├── schema.sql           # Database schema definition
│   └── sample_data.sql      # Sample data for testing
├── src/
│   ├── database.py          # Database connection and operations
│   ├── models.py            # Data models (User, Book, Transaction)
│   ├── auth.py              # Authentication and authorization
│   ├── book_manager.py      # Book management operations
│   ├── transaction_manager.py # Transaction operations
│   ├── report_manager.py    # Reporting and analytics
│   └── utils.py             # Utility functions
├── setup_database.py        # Database initialization script
├── main.py                  # Main application entry point
└── config.py                # Configuration settings

```

## Features in Detail

### Book Operations
- Add new books with ISBN, title, author, publisher, category
- Update book information
- Delete books (soft delete - maintains history)
- Search by multiple criteria
- Track multiple copies of the same book

### Transaction Operations
- Issue books with automatic due date calculation (default: 14 days)
- Return books with fine calculation for overdue items
- Renew books (if not overdue)
- View transaction history
- Fine rate: $1 per day overdue (configurable)

### Reports
- **Inventory Report**: All books with current status
- **Availability Report**: Only available books
- **Issued Books Report**: Currently issued books with due dates
- **Overdue Report**: Overdue books with user details
- **User Activity Report**: Borrowing history for specific users
- **Popular Books Report**: Most frequently borrowed books

## Security Features

- Password hashing using SHA-256
- Role-based access control
- Session management
- Input validation and sanitization
- SQL injection prevention using parameterized queries

## Future Enhancements

- [ ] Web interface using Flask/Django
- [ ] Email notifications for due dates
- [ ] Book reservation system
- [ ] Digital library integration
- [ ] Barcode/QR code scanning
- [ ] Multi-branch support
- [ ] Advanced analytics dashboard
- [ ] Export reports to PDF/Excel

## Contributing

This is an educational project. Feel free to fork and enhance it!

## License

MIT License - Free to use for educational purposes.

---

**Note**: This is a console-based application suitable for learning database design and Python programming. For production use, consider adding a web interface and enhanced security features.
