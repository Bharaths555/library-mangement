# Quick Start Guide

Get started with the Library Management System in 5 minutes!

## Step 1: Setup Database (1 minute)

```bash
python setup_database.py
```

When prompted:
- **Recreate database?** → Type `y` if first time, `n` if database exists
- **Load sample data?** → Type `y` to get 20 sample books and categories

## Step 2: Run the Application (1 minute)

```bash
python main.py
```

## Step 3: First Login (1 minute)

At the login screen, choose option `1` (Login) and use:
- **Username:** `admin`
- **Password:** `admin123`

⚠️ **Important:** Change this password immediately!

## Step 4: Quick Tour (2 minutes)

### As Admin, try these:

**1. View Library Statistics**
```
Main Menu → 4. Reports & Analytics → 1. Library Statistics
```
See overview of your library.

**2. Browse Books**
```
Main Menu → 2. Book Management → 5. View All Books
```
See all books (sample data includes 20 books).

**3. Add a Member**
```
Main Menu → 1. User Management → 2. Add Member
```
Create a test member account.

**4. Issue a Book**
```
Main Menu → 3. Transaction Management → 1. Issue Book
```
- Enter a Book ID (e.g., `1`)
- Enter the Member's User ID
- Press Enter to use default 14-day loan

**5. View Issued Books**
```
Main Menu → 4. Reports & Analytics → 4. Issued Books Report
```
See your first transaction!

## Common First Tasks

### Create a Librarian Account
```
1. Login as admin
2. User Management → 1. Add Librarian
3. Enter details for your librarian
4. Logout and test librarian login
```

### Register as Member (Without Admin)
```
1. From login screen, choose option 2
2. Fill in registration form
3. Login with new credentials
4. Search books and view your profile
```

### Add Your Own Books
```
1. Login as admin or librarian
2. Book Management → 1. Add Book
3. Fill in book details:
   - Title: Your book title
   - Author: Author name
   - ISBN: (optional) 13-digit code
   - Category: Choose from list
   - Copies: How many copies
   - Location: Shelf code (e.g., "A-101")
```

## Sample Data Overview

If you loaded sample data, you have:

**10 Categories:**
- Fiction, Non-Fiction, Science, History
- Programming, Mathematics, Literature
- Biography, Self-Help, Mystery

**20 Books Including:**
- Programming: Clean Code, Effective Java, JavaScript: The Good Parts
- Fiction: Harry Potter, 1984, The Great Gatsby
- Non-Fiction: Sapiens, Thinking Fast and Slow, The Lean Startup
- And more...

## Test Scenarios

### Scenario 1: Complete Issue-Return Cycle
```
1. Login as admin/librarian
2. Issue book to member (Transaction Management → Issue Book)
3. Note Transaction ID
4. Return book (Transaction Management → Return Book)
5. View transaction history
```

### Scenario 2: Handle Overdue Book
```
1. Issue a book
2. (In real system, wait for due date to pass)
3. For testing: modify due_date in database to past date
4. Return book → Fine will be calculated
5. View fines report
```

### Scenario 3: Member Experience
```
1. Register as member
2. Login as member
3. Search books
4. View available books
5. Ask librarian to issue a book
6. Check "My Borrowed Books"
7. View borrowing history
```

## Key Features to Explore

✅ **User Management** (Admin)
- Create admins, librarians, members
- Deactivate/activate accounts
- View user details

✅ **Book Management** (Admin/Librarian)
- Add/update/delete books
- Manage categories
- Search and filter books

✅ **Transactions** (Admin/Librarian)
- Issue books with custom loan periods
- Return books with automatic fine calculation
- Mark books as lost
- View overdue books

✅ **Reports** (All roles)
- Library statistics
- Inventory reports
- Popular books
- Fine reports
- Category distribution

✅ **Member Features**
- Search books
- View borrowed books
- Check borrowing history
- View and pay fines
- Update profile

## Configuration

Edit `config.py` to customize:

```python
DEFAULT_ISSUE_DAYS = 14    # Change loan period
MAX_BOOKS_PER_USER = 5     # Change book limit
FINE_PER_DAY = 1.0         # Change fine rate (in dollars)
```

## Tips for Testing

1. **Create multiple users** with different roles to test permissions
2. **Issue and return books** to see transaction flow
3. **Search books** using various terms (title, author, ISBN)
4. **Generate reports** to see analytics
5. **Test error cases** (e.g., issue unavailable book, exceed limit)

## Next Steps

After Quick Start:
- Read **USER_GUIDE.md** for detailed instructions
- Check **README.md** for feature list
- See **INSTALLATION.md** for troubleshooting

## Keyboard Shortcuts

- **Ctrl+C** → Exit application anytime
- **Enter** → Select default option
- Navigation uses numbers (1, 2, 3, etc.)

## Quick Reference

### Default Credentials
```
Admin:
  Username: admin
  Password: admin123
```

### Key Numbers to Remember
- **Max books per user:** 5
- **Default loan period:** 14 days
- **Fine per day:** $1.00

### Common Book IDs (Sample Data)
- `1` - Clean Code (Programming)
- `6` - Harry Potter (Fiction)
- `11` - The Lean Startup (Non-Fiction)
- `16` - Sapiens (History)

### Common Menu Paths
```
Issue Book:        Main → 3 → 1
Return Book:       Main → 3 → 2
View All Books:    Main → 2 → 5
Search Books:      Main → 2 → 4
Library Stats:     Main → 4 → 1
Add User:          Main → 1 → 1/2
```

## Troubleshooting Quick Fixes

**Problem: Database not found**
```bash
# Solution: Run setup again
python setup_database.py
```

**Problem: Login fails**
```
# Solution: Check credentials
Username: admin
Password: admin123
(case-sensitive!)
```

**Problem: Import errors**
```bash
# Solution: Run from project root
cd library-management-system
python main.py
```

**Problem: Can't issue book**
```
Possible reasons:
- Book not available (check inventory)
- User has 5 books already
- User has unpaid fines
- Book already issued to that user
```

## Success Indicators

You've successfully set up the system when you can:
- ✅ Login as admin
- ✅ See library statistics
- ✅ View sample books
- ✅ Create a new user
- ✅ Issue a book
- ✅ Return a book
- ✅ Generate a report

## Get Help

If something doesn't work:
1. Check error messages carefully
2. Review INSTALLATION.md
3. Read relevant section in USER_GUIDE.md
4. Check config.py settings
5. Verify database exists (library.db file)

---

**Ready to start?** Run `python setup_database.py` now!

Happy Library Managing! 📚
