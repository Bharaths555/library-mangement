# System Architecture - Library Management System

## 📐 Architecture Overview

The Library Management System follows a **layered architecture** with clear separation of concerns.

---

## 🏗️ System Layers

```
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   main.py    │  │menu_functions│  │menu_functions│     │
│  │              │  │    .py       │  │   _part2.py  │     │
│  │ - App Entry  │  │ - User Menus │  │ - Trans Menu │     │
│  │ - Main Loop  │  │ - Book Menus │  │ - Report Menu│     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                   BUSINESS LOGIC LAYER                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   auth.py    │  │book_manager  │  │ transaction_ │     │
│  │              │  │    .py       │  │  manager.py  │     │
│  │ - Login      │  │ - Add Book   │  │ - Issue Book │     │
│  │ - Register   │  │ - Update     │  │ - Return     │     │
│  │ - Roles      │  │ - Delete     │  │ - Fines      │     │
│  │ - Permissions│  │ - Search     │  │ - Overdue    │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐                        │
│  │report_manager│  │   utils.py   │                        │
│  │    .py       │  │              │                        │
│  │ - Statistics │  │ - Validation │                        │
│  │ - Reports    │  │ - Formatting │                        │
│  │ - Analytics  │  │ - Helpers    │                        │
│  └──────────────┘  └──────────────┘                        │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                    DATA ACCESS LAYER                         │
│  ┌──────────────┐  ┌──────────────┐                        │
│  │ database.py  │  │  models.py   │                        │
│  │              │  │              │                        │
│  │ - Connect    │  │ - User       │                        │
│  │ - Execute    │  │ - Book       │                        │
│  │ - Query      │  │ - Transaction│                        │
│  │ - Context Mgr│  │ - Category   │                        │
│  └──────────────┘  └──────────────┘                        │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                      DATABASE LAYER                          │
│                                                              │
│              ┌──────────────────────┐                       │
│              │   library.db         │                       │
│              │   (SQLite)           │                       │
│              └──────────────────────┘                       │
│                                                              │
│  Tables: users, books, categories, transactions, fines      │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Database Schema Diagram

```
┌─────────────────────┐
│     categories      │
├─────────────────────┤
│ PK category_id      │
│    category_name    │
│    description      │
│    created_at       │
└─────────────────────┘
          │
          │ 1
          │
          │ N
          ↓
┌─────────────────────┐         ┌─────────────────────┐
│       books         │    N    │    transactions     │
├─────────────────────┤ ←──────→├─────────────────────┤
│ PK book_id          │         │ PK transaction_id   │
│    isbn             │         │ FK book_id          │
│    title            │         │ FK user_id          │
│    author           │         │ FK librarian_id     │
│    publisher        │         │    issue_date       │
│    publication_year │         │    due_date         │
│ FK category_id      │         │    return_date      │
│    total_copies     │         │    status           │
│    available_copies │         │    fine_amount      │
│    description      │         │    fine_paid        │
│    location         │         │    notes            │
│    status           │         └─────────────────────┘
│    created_at       │                   │
│    updated_at       │                   │ 1
└─────────────────────┘                   │
          ↑                               │ N
          │                               ↓
          │                    ┌─────────────────────┐
          │                    │       fines         │
          │                    ├─────────────────────┤
          │                    │ PK fine_id          │
          │                    │ FK transaction_id   │
          │                    │ FK user_id          │
          │                    │    amount           │
          │                    │    reason           │
          │                    │    paid             │
          │         ┌──────────┤    paid_date        │
          │         │          │    created_at       │
          │         │          └─────────────────────┘
          │         │
          │ N       │ N
          │         │
┌─────────────────────┐
│       users         │
├─────────────────────┤
│ PK user_id          │
│    username         │
│    password_hash    │
│    full_name        │
│    email            │
│    phone            │
│    address          │
│    role             │
│    is_active        │
│    created_at       │
│    updated_at       │
└─────────────────────┘
```

---

## 🔄 Data Flow Diagrams

### User Authentication Flow

```
┌──────────┐     Login       ┌──────────┐    Verify     ┌──────────┐
│  User    │  ────────────→  │  auth.py │  ──────────→  │ database │
│ (main.py)│                 │          │               │   users  │
└──────────┘                 └──────────┘               └──────────┘
     ↑                             │                          │
     │                             │                          │
     │       Session Token         │      User Object         │
     └─────────────────────────────┴──────────────────────────┘
```

### Book Issue Flow

```
┌──────────┐   Issue Book   ┌──────────────┐   Check      ┌──────────┐
│Librarian │ ─────────────→ │ transaction_ │ ──────────→  │ database │
│(main.py) │                │ manager.py   │              │  books   │
└──────────┘                └──────────────┘              └──────────┘
     ↑                             │                            │
     │                             │                            │
     │                             ↓ Create Transaction        │
     │                      ┌──────────────┐                   │
     │                      │ transactions │ ←─────────────────┘
     │                      │   table      │   Update availability
     │                      └──────────────┘
     │                             │
     │      Confirmation           │
     └─────────────────────────────┘
```

### Report Generation Flow

```
┌──────────┐   View Report  ┌──────────────┐   Query    ┌──────────┐
│  User    │ ─────────────→ │report_manager│ ─────────→ │ database │
│(main.py) │                │    .py       │            │ (joins)  │
└──────────┘                └──────────────┘            └──────────┘
     ↑                             │                          │
     │                             │                          │
     │                             ↓ Format Data              │
     │                      ┌──────────────┐                  │
     │                      │  utils.py    │ ←────────────────┘
     │                      │print_table() │   Raw data
     │                      └──────────────┘
     │                             │
     │      Formatted Report       │
     └─────────────────────────────┘
```

---

## 🎯 Component Responsibilities

### Presentation Layer

**main.py**
- Application entry point
- Main event loop
- Menu navigation
- User input handling
- Screen management

**menu_functions.py**
- User management menus
- Book management menus
- Category management menus
- Search functionality

**menu_functions_part2.py**
- Transaction menus
- Report menus
- Profile management
- Member-specific functions

### Business Logic Layer

**auth.py**
```
Responsibilities:
├── User authentication
├── Password hashing/verification
├── Role-based authorization
├── User registration
├── Profile management
└── Permission checks
```

**book_manager.py**
```
Responsibilities:
├── Book CRUD operations
├── Category management
├── Book search and filtering
├── Inventory management
└── Availability tracking
```

**transaction_manager.py**
```
Responsibilities:
├── Issue books
├── Return books
├── Calculate fines
├── Track overdue items
├── Manage lost books
└── Transaction history
```

**report_manager.py**
```
Responsibilities:
├── Generate statistics
├── Create reports
├── Analyze data
├── Track metrics
└── Export information
```

**utils.py**
```
Responsibilities:
├── Input validation
├── Date/time operations
├── Password hashing
├── Table formatting
├── User input helpers
└── Error messages
```

### Data Access Layer

**database.py**
```
Responsibilities:
├── Database connections
├── Query execution
├── Transaction management
├── Context managers
├── Schema initialization
└── Error handling
```

**models.py**
```
Classes:
├── User - User entity
├── Book - Book entity
├── Transaction - Transaction entity
├── Category - Category entity
└── Fine - Fine entity

Methods:
├── from_db_row() - Create from DB
├── to_dict() - Convert to dictionary
└── __repr__() - String representation
```

---

## 🔐 Security Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Security Layers                       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  1. INPUT VALIDATION                                     │
│     ├── Email format validation                          │
│     ├── Phone number validation                          │
│     ├── ISBN validation                                  │
│     ├── Required field checks                            │
│     └── Type validation                                  │
│                                                          │
│  2. AUTHENTICATION                                       │
│     ├── Password hashing (SHA-256)                       │
│     ├── No plain text passwords                          │
│     ├── Secure password input (hidden)                   │
│     └── Session management                               │
│                                                          │
│  3. AUTHORIZATION                                        │
│     ├── Role-based access control                        │
│     ├── Permission checks per operation                  │
│     ├── Admin/Librarian/Member roles                     │
│     └── Action verification                              │
│                                                          │
│  4. DATABASE SECURITY                                    │
│     ├── Parameterized queries (SQL injection prevention) │
│     ├── Foreign key constraints                          │
│     ├── Check constraints                                │
│     └── Data integrity rules                             │
│                                                          │
│  5. BUSINESS LOGIC SECURITY                              │
│     ├── Transaction validation                           │
│     ├── Availability checks                              │
│     ├── Duplicate prevention                             │
│     └── Status verification                              │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 🔄 State Management

### User Session States

```
┌──────────┐   Login    ┌──────────────┐   Logout   ┌──────────┐
│          │ ─────────→ │              │ ─────────→ │          │
│ Not Auth │            │ Authenticated│            │ Not Auth │
│          │ ←───────── │              │ ←───────── │          │
└──────────┘   Failed   └──────────────┘   Timeout  └──────────┘
                              │
                              │
                    ┌─────────┴─────────┐
                    │                   │
                    ↓                   ↓
            ┌──────────────┐    ┌──────────────┐
            │ Admin Session│    │Member Session│
            └──────────────┘    └──────────────┘
```

### Book States

```
┌──────────────┐
│  Available   │ ←─────────────────┐
└──────────────┘                   │
        │                          │
        │ Issue                    │ Return
        ↓                          │
┌──────────────┐                   │
│    Issued    │ ──────────────────┘
└──────────────┘
        │
        │ Mark Lost
        ↓
┌──────────────┐
│     Lost     │
└──────────────┘

┌──────────────┐
│Out of Stock  │ (When available_copies = 0)
└──────────────┘

┌──────────────┐
│Discontinued  │ (Soft deleted)
└──────────────┘
```

### Transaction States

```
┌──────────────┐   Return   ┌──────────────┐
│    Issued    │ ─────────→ │   Returned   │
└──────────────┘            └──────────────┘
        │
        │ Mark Lost
        ↓
┌──────────────┐
│     Lost     │
└──────────────┘
```

---

## 📦 Module Dependencies

```
main.py
  ├── src.auth
  ├── src.book_manager
  ├── src.transaction_manager
  ├── src.report_manager
  ├── src.menu_functions
  ├── src.menu_functions_part2
  ├── src.utils
  └── config

menu_functions.py
  ├── src.utils
  └── config

menu_functions_part2.py
  ├── src.utils
  └── config

auth.py
  ├── src.database
  ├── src.models
  ├── src.utils
  └── config

book_manager.py
  ├── src.database
  └── src.models

transaction_manager.py
  ├── src.database
  ├── src.models
  ├── src.utils
  └── config

report_manager.py
  ├── src.database
  └── src.utils

database.py
  └── config

models.py
  └── config

utils.py
  └── config
```

---

## 🎨 Design Patterns Used

### 1. **Singleton Pattern**
- Database connection management
- Authentication manager

### 2. **Factory Pattern**
- Model creation from database rows
- `Model.from_db_row()` methods

### 3. **Repository Pattern**
- Manager classes (BookManager, TransactionManager)
- Encapsulate data access logic

### 4. **Context Manager Pattern**
- `DatabaseContext` class
- Automatic connection management

### 5. **MVC Pattern (Modified)**
- Models: Data structures
- Views: Menu functions
- Controllers: Manager classes

### 6. **Strategy Pattern**
- Different menu behaviors for different roles
- Role-based function routing

---

## 🚀 Performance Considerations

### Database Optimization
- **Indexes** on frequently queried columns
- **Joins** for related data
- **Lazy loading** where appropriate
- **Connection pooling** via context managers

### Query Optimization
```sql
-- Indexed columns
users.username
users.email
books.isbn
books.title
books.author
transactions.book_id
transactions.user_id
```

### Caching Strategy
- Session data cached in memory
- Current user object stored
- No unnecessary DB queries

---

## 🔧 Configuration Management

```
config.py
  ├── Database settings
  │   ├── DATABASE_NAME
  │   └── DATABASE_PATH
  │
  ├── Business rules
  │   ├── DEFAULT_ISSUE_DAYS
  │   ├── MAX_BOOKS_PER_USER
  │   └── FINE_PER_DAY
  │
  ├── User roles
  │   ├── ROLE_ADMIN
  │   ├── ROLE_LIBRARIAN
  │   └── ROLE_MEMBER
  │
  ├── Security settings
  │   ├── DEFAULT_ADMIN_USERNAME
  │   └── DEFAULT_ADMIN_PASSWORD
  │
  └── Application settings
      ├── APP_NAME
      ├── APP_VERSION
      ├── DATE_FORMAT
      └── DATETIME_FORMAT
```

---

## 📈 Scalability Considerations

### Current Architecture
- **Single user** (console-based)
- **SQLite database** (file-based)
- **Synchronous operations**

### Future Scalability Path

1. **Multi-user Support**
   - Add web interface (Flask/Django)
   - Implement proper session management
   - Add concurrent access controls

2. **Database Migration**
   - Migrate to MySQL/PostgreSQL
   - Add connection pooling
   - Implement caching layer

3. **Distributed System**
   - Add REST API layer
   - Implement microservices
   - Add message queues

4. **Performance Enhancement**
   - Add Redis for caching
   - Implement async operations
   - Add load balancing

---

## 🎯 Summary

The Library Management System uses a **clean, layered architecture** with:
- ✅ Clear separation of concerns
- ✅ Modular, maintainable code
- ✅ Proper abstraction levels
- ✅ Secure design patterns
- ✅ Scalable foundation
- ✅ Professional structure

**Perfect for learning and small-to-medium deployments!**
