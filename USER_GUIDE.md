# User Guide - Library Management System

## Table of Contents

1. [Getting Started](#getting-started)
2. [User Roles](#user-roles)
3. [Admin Functions](#admin-functions)
4. [Librarian Functions](#librarian-functions)
5. [Member Functions](#member-functions)
6. [Common Tasks](#common-tasks)
7. [Tips & Best Practices](#tips--best-practices)

## Getting Started

### First Login

After running `python main.py`, you'll see the login menu:

```
1. Login
2. Register as Member
3. Exit
```

**For First-Time Setup:**
- Login as admin using:
  - Username: `admin`
  - Password: `admin123`
- Change the admin password immediately

**For New Members:**
- Choose option 2 to register
- Fill in your details
- Login with your credentials

## User Roles

The system has three user roles:

### 1. Admin
- **Full system access**
- Can manage all users (create admins, librarians, members)
- Can manage books and categories
- Can issue and return books
- Can view all reports and analytics
- Cannot be deleted or deactivated

### 2. Librarian
- Can manage books (add, update, delete)
- Can manage categories
- Can issue and return books
- Can view reports
- Can create member accounts only
- Cannot manage other librarians or admins

### 3. Member
- Can search and browse books
- Can view their borrowed books
- Can view borrowing history
- Can check fines
- Can update their profile
- Cannot issue books (must ask librarian)

## Admin Functions

### User Management

**Add New Users:**
1. Select "User Management" from main menu
2. Choose to add Librarian or Member
3. Enter required details:
   - Username (unique)
   - Password
   - Full name
   - Email (optional)
   - Phone (optional)
   - Address (optional)

**View Users:**
- View all users with their details
- See active/inactive status
- View user roles

**Deactivate/Activate Users:**
- Deactivated users cannot login
- Use this instead of deleting users
- Maintains data integrity

### Book Management

**Add Books:**
1. Go to "Book Management"
2. Select "Add Book"
3. Enter book details:
   - ISBN (optional but recommended)
   - Title (required)
   - Author (required)
   - Publisher (optional)
   - Publication year (optional)
   - Category (select from list)
   - Total copies (required)
   - Description (optional)
   - Location (shelf/section)

**Update Books:**
- Search for book by ID
- Update any field
- Leave blank to keep current value

**Delete Books:**
- Soft delete (marks as discontinued)
- Cannot delete books currently issued
- Maintains transaction history

### Categories

**Add Categories:**
1. Go to "Book Management" → "Manage Categories"
2. Add new category with name and description
3. Use logical category names (Fiction, Science, etc.)

### Transaction Management

**Issue Books:**
1. Select "Transaction Management" → "Issue Book"
2. Enter Book ID (search books first if needed)
3. Enter User ID
4. Specify loan duration (default: 14 days)
5. System checks:
   - Book availability
   - User book limit (max 5)
   - Duplicate issues
   - Unpaid fines

**Return Books:**
1. Select "Return Book"
2. Enter Transaction ID
3. Review details
4. Confirm return
5. System automatically:
   - Calculates fines if overdue
   - Updates book availability
   - Records return date

**Mark Books Lost:**
- Use for lost/damaged books
- Reduces total book count
- Records in transaction history

### Reports & Analytics

**Available Reports:**

1. **Library Statistics**
   - Overview of entire library
   - Books, users, transactions
   - Fines summary

2. **Inventory Report**
   - All books with status
   - Available vs. total copies

3. **Available Books**
   - Books ready to issue

4. **Issued Books**
   - Currently borrowed books
   - Due dates and users

5. **Overdue Books**
   - Late returns
   - Days overdue
   - Contact information

6. **Popular Books**
   - Most borrowed books
   - Helps with purchasing decisions

7. **Active Users**
   - Members with issued books

8. **Fines Report**
   - All fines (paid/unpaid)
   - Revenue tracking

9. **Category Distribution**
   - Books per category
   - Collection analysis

## Librarian Functions

Librarians have access to:
- Book Management (same as Admin)
- Transaction Management (same as Admin)
- Reports (same as Admin)
- Profile Management

**Key Differences from Admin:**
- Cannot create other librarians or admins
- Can only create member accounts
- Cannot deactivate users

**Typical Workflow:**
1. Login as librarian
2. Process book issues/returns
3. Add new books to inventory
4. Check overdue books
5. Generate reports for management

## Member Functions

### Search Books

**How to Search:**
1. Select "Search Books"
2. Enter search term (title, author, or ISBN)
3. Leave blank to see all books
4. View available copies

**Understanding Results:**
- Available/Total shows current availability
- Status: available, out_of_stock, discontinued
- Note the Book ID for reference

### View Borrowed Books

**Current Borrows:**
- See all books you currently have
- Check due dates
- Identify overdue books (marked as "Overdue")

**What to Do:**
- Plan to return before due date
- Contact librarian for renewals
- Pay any fines to continue borrowing

### Borrowing History

**View History:**
- See all past transactions
- Check return dates
- Review any fines paid

### Check Fines

**Fine Information:**
- Total unpaid fines
- Individual fine details
- Payment status
- Fine calculation: $1 per day overdue

**How Fines Work:**
1. Book returned after due date
2. System calculates: (return_date - due_date) × $1
3. Fine recorded in system
4. Must pay to borrow more books

### Profile Management

**Update Profile:**
- Change password
- Update contact information
- Update address

**Security Tips:**
- Use strong passwords
- Don't share login credentials
- Change password regularly

## Common Tasks

### Scenario 1: Adding a New Book

**Admin/Librarian:**
```
1. Login
2. Book Management → Add Book
3. Enter details:
   - Title: "Clean Code"
   - Author: "Robert C. Martin"
   - ISBN: "9780132350884"
   - Category: Select "Programming"
   - Total Copies: 3
   - Location: "A-101"
4. Confirm
5. Note the Book ID for future reference
```

### Scenario 2: Issuing a Book to Member

**Admin/Librarian:**
```
1. Login
2. Transaction Management → Issue Book
3. Enter Book ID: (e.g., 5)
4. Enter User ID: (e.g., 10)
5. Issue Days: 14 (or custom)
6. Confirm
7. Note Transaction ID and due date
8. Inform member of due date
```

### Scenario 3: Returning a Book

**Admin/Librarian:**
```
1. Login
2. Transaction Management → Return Book
3. Enter Transaction ID
4. Review:
   - Book title
   - User name
   - Overdue status (if any)
5. Confirm return
6. If overdue:
   - Fine is calculated
   - Inform member of fine amount
```

### Scenario 4: Finding Overdue Books

**Admin/Librarian:**
```
1. Login
2. Transaction Management → View Overdue Books
   OR
   Reports → Overdue Books Report
3. Review list with:
   - User contact information
   - Days overdue
4. Contact users to return books
```

### Scenario 5: Member Searches for a Book

**Member:**
```
1. Login
2. Search Books
3. Enter: "Python" (searches title, author, ISBN)
4. View results:
   - Check Available/Total column
   - Note Book ID if available
5. Visit library with Book ID
6. Ask librarian to issue the book
```

## Tips & Best Practices

### For Administrators

1. **Regular Backups**
   - Backup `library.db` regularly
   - Store backups in safe location

2. **User Management**
   - Use deactivate instead of delete
   - Review inactive users periodically
   - Maintain accurate contact information

3. **Book Management**
   - Use ISBN when available
   - Maintain consistent naming conventions
   - Update categories as collection grows
   - Use location codes consistently

4. **Monitoring**
   - Check overdue books daily
   - Review popular books for purchasing
   - Monitor fine collection
   - Generate monthly reports

### For Librarians

1. **Daily Tasks**
   - Process returns in morning
   - Check overdue list
   - Issue books throughout day
   - Update book locations if needed

2. **Book Issues**
   - Verify book condition before issuing
   - Confirm due date with member
   - Check member's current borrows
   - Remind about fine policies

3. **Book Returns**
   - Check book condition
   - Calculate fines accurately
   - Update transaction immediately
   - Reshelve books promptly

### For Members

1. **Borrowing Books**
   - Search before visiting library
   - Know your book limit (5 books)
   - Clear any fines first
   - Note due dates carefully

2. **Returns**
   - Return on or before due date
   - Return to library during hours
   - Check book condition before borrowing
   - Keep transaction ID for reference

3. **Account Management**
   - Keep profile updated
   - Update phone/email if changed
   - Check borrowing history regularly
   - Pay fines promptly

## Keyboard Shortcuts & Navigation

- **Ctrl+C**: Exit application (from any menu)
- **Enter**: Select default option (where available)
- **Back/Return**: Navigate to previous menu

## Common Error Messages

| Error | Meaning | Solution |
|-------|---------|----------|
| "Invalid username or password" | Login failed | Check credentials, try again |
| "Book is not available" | No copies available | Wait or reserve (if implemented) |
| "User has reached maximum limit" | 5 books already borrowed | Return a book first |
| "User has unpaid fines" | Outstanding fines exist | Pay fines to continue |
| "Book with this ISBN already exists" | Duplicate entry | Check existing book, add copies instead |
| "Transaction not found" | Invalid Transaction ID | Verify ID from reports |

## Frequently Asked Questions

**Q: Can I renew a book?**
A: Not in current version. Return and re-issue if needed.

**Q: How do I pay fines?**
A: Contact librarian/admin to mark fine as paid (offline payment).

**Q: Can I reserve books?**
A: Not in current version (future enhancement).

**Q: What happens to deleted books?**
A: They're marked as discontinued, history is preserved.

**Q: Can I change my username?**
A: No, usernames are permanent. Contact admin for new account.

**Q: How to handle damaged books?**
A: Mark as lost, or add notes in transaction.

**Q: Can members see other members' data?**
A: No, members only see their own information.

**Q: What's the maximum loan period?**
A: Default is 14 days, but librarian can set custom duration.

---

For technical issues or questions, refer to the INSTALLATION.md file or README.md documentation.
