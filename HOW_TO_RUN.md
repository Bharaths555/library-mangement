# How to Run the Library Management System

## ⚠️ Python Installation Required

This project requires Python to be installed on your system.

---

## 📥 Step 1: Install Python

### Option A: Download from Official Website (Recommended)

1. Go to **https://www.python.org/downloads/**
2. Download **Python 3.8 or higher** for Windows
3. Run the installer
4. **✅ IMPORTANT:** Check the box "Add Python to PATH" during installation
5. Click "Install Now"
6. Wait for installation to complete
7. Restart your terminal/command prompt

### Option B: Install from Microsoft Store

1. Open Microsoft Store
2. Search for "Python 3.11" or "Python 3.10"
3. Click "Get" to install
4. Wait for installation to complete

---

## ✅ Step 2: Verify Python Installation

Open a **new** Command Prompt or PowerShell window and run:

```bash
python --version
```

You should see something like:
```
Python 3.11.x
```

If not, try:
```bash
python3 --version
```

---

## 🚀 Step 3: Run the Project

### A. Setup Database (First Time Only)

Navigate to the project folder and run:

```bash
cd path\to\library-management-system
python setup_database.py
```

**What it does:**
- Creates `library.db` database file
- Sets up all tables
- Creates default admin account (admin/admin123)
- Asks if you want to load sample data (20 books)

**When prompted:**
- "Load sample data?" → Type `y` and press Enter

### B. Run the Application

```bash
python main.py
```

**Default Login:**
- Username: `admin`
- Password: `admin123`

---

## 🎯 Alternative: Manual Database Setup

If you can't run Python yet, here's what the system does:

### The Database Will Contain:

**5 Tables:**
1. `users` - User accounts
2. `books` - Book inventory
3. `categories` - Book categories
4. `transactions` - Issue/return records
5. `fines` - Fine tracking

**Default Admin User:**
- Username: admin
- Password: admin123 (hashed as SHA-256)

**Sample Data (if loaded):**
- 10 categories (Fiction, Programming, Science, etc.)
- 20 books (Clean Code, Harry Potter, Sapiens, etc.)

---

## 🔧 Troubleshooting

### Issue: "Python was not found"

**Solution:**
1. Install Python (see Step 1 above)
2. Make sure "Add to PATH" was checked during installation
3. Restart your terminal
4. Try again

### Issue: "python is not recognized"

**Solution:**
- Close and reopen your terminal/command prompt
- Or try `python3` instead of `python`
- Or try `py` instead of `python`

### Issue: "No module named 'src'"

**Solution:**
- Make sure you're running the command from the project root directory
- The correct path should show all files like this:
  ```
  library-management-system/
  ├── main.py
  ├── setup_database.py
  ├── config.py
  └── src/
  ```

### Issue: "Permission denied"

**Solution:**
- Run Command Prompt as Administrator
- Or check if antivirus is blocking

### Issue: Module import errors

**Solution:**
- This project uses only Python standard library
- No external packages needed
- If you get import errors, your Python installation may be corrupted
- Reinstall Python

---

## 📝 Quick Commands Reference

```bash
# Check Python version
python --version

# Setup database (first time)
python setup_database.py

# Run application
python main.py

# If 'python' doesn't work, try:
python3 setup_database.py
python3 main.py
```

---

## 🎮 After Installation

Once Python is installed and the database is set up:

1. **Run the app:** `python main.py`
2. **Login:** admin / admin123
3. **Explore:**
   - View library statistics
   - Browse sample books
   - Add a user
   - Issue a book
   - Generate reports

---

## 📚 Next Steps After Running

1. **Change admin password** (Security!)
2. **Create librarian accounts**
3. **Add your books** or use sample data
4. **Create member accounts**
5. **Start issuing books**

---

## 💡 For Developers

If you want to run without Python installed (for code review only):

- All source code is in `src/` folder
- Database schema is in `database/schema.sql`
- Sample data is in `database/sample_data.sql`
- Read the code directly to understand the system

---

## 🌐 Alternative Ways to Run

### Option 1: Use Online Python Environment
1. Go to **replit.com** or **pythonanywhere.com**
2. Upload the project files
3. Run `setup_database.py` then `main.py`

### Option 2: Use Python via VSCode
1. Install Visual Studio Code
2. Install Python extension
3. Open project folder
4. Run from VSCode terminal

### Option 3: Use Anaconda
1. Install Anaconda Distribution
2. Open Anaconda Prompt
3. Navigate to project
4. Run the commands

---

## ✅ Success Indicators

You'll know it's working when you see:

### After setup_database.py:
```
============================================================
Library Management System - Database Setup
============================================================

Database schema created successfully!
Default admin user created!
  Username: admin
  Password: admin123

Sample data loaded successfully!

============================================================
Database setup completed successfully!
============================================================
```

### After main.py:
```
======================================================================
              Library Management System v1.0.0                      
======================================================================

1. Login
2. Register as Member
3. Exit

Enter your choice: 
```

---

## 🆘 Still Having Issues?

If you can't get Python installed or running:

1. **For Learning:** Read the source code files directly
2. **For Project Submission:** Include this complete codebase
3. **For Demonstration:** Show the code structure and documentation
4. **For Deployment:** Ask your instructor/IT admin to install Python

---

## 📞 System Requirements Reminder

- **OS:** Windows 10/11, macOS, or Linux
- **Python:** 3.6 or higher (3.8+ recommended)
- **Disk Space:** 50 MB minimum
- **RAM:** 256 MB minimum
- **No Internet Required:** After Python installation

---

**Once Python is installed, you're just 2 commands away from running the system!**

```bash
python setup_database.py
python main.py
```

Good luck! 🚀
