# Installation Guide

## Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses Python standard library only)

## Installation Steps

### 1. Download/Clone the Project

Download or clone this repository to your local machine.

### 2. Verify Python Installation

```bash
python --version
# or
python3 --version
```

Make sure you have Python 3.6 or higher installed.

### 3. Set Up the Database

Run the database setup script:

```bash
python setup_database.py
```

This will:
- Create the SQLite database (`library.db`)
- Set up all required tables
- Create a default admin account
- Optionally load sample data (books and categories)

**Default Admin Credentials:**
- Username: `admin`
- Password: `admin123`

⚠️ **Important**: Change the admin password after first login!

### 4. Run the Application

```bash
python main.py
```

## Directory Structure

```
library-management-system/
├── README.md                   # Main documentation
├── INSTALLATION.md             # This file
├── USER_GUIDE.md              # User guide
├── config.py                  # Configuration settings
├── setup_database.py          # Database setup script
├── main.py                    # Main application
├── library.db                 # SQLite database (created after setup)
├── database/
│   ├── schema.sql             # Database schema
│   └── sample_data.sql        # Sample data
└── src/
    ├── auth.py                # Authentication module
    ├── book_manager.py        # Book management
    ├── database.py            # Database operations
    ├── models.py              # Data models
    ├── report_manager.py      # Reports and analytics
    ├── transaction_manager.py # Transaction management
    ├── utils.py               # Utility functions
    ├── menu_functions.py      # Menu implementations (part 1)
    └── menu_functions_part2.py # Menu implementations (part 2)
```

## Configuration

You can customize the system by editing `config.py`:

- `DEFAULT_ISSUE_DAYS`: Default book loan period (default: 14 days)
- `MAX_BOOKS_PER_USER`: Maximum books per user (default: 5)
- `FINE_PER_DAY`: Fine amount per day for overdue books (default: $1.00)

## Troubleshooting

### Database already exists

If you run `setup_database.py` and the database already exists:
- You'll be asked if you want to recreate it
- A backup will be created as `library.db.backup`
- Choose 'y' to proceed or 'n' to cancel

### Python not found (Windows)

If you get "Python was not found" error:
1. Install Python from python.org
2. During installation, check "Add Python to PATH"
3. Restart your terminal/command prompt

### Module not found errors

If you get import errors, make sure you're running the scripts from the project root directory:

```bash
cd path/to/library-management-system
python main.py
```

## Uninstallation

To remove the system:
1. Delete the project directory
2. The database file (`library.db`) contains all data

To keep your data:
- Backup `library.db` before deleting
- You can restore it later by copying it back to the project directory

## Upgrading

To upgrade to a new version:
1. Backup your `library.db` file
2. Download the new version
3. Copy your backed-up `library.db` to the new directory
4. Run `python main.py`

Note: Schema changes between versions may require database migration (not implemented in current version).

## Support

For issues, questions, or contributions:
- Check the README.md for feature documentation
- Review USER_GUIDE.md for usage instructions
- This is an educational project - feel free to modify and enhance it!
