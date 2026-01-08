"""
Authentication and Authorization module for Library Management System
"""

from src.database import DatabaseContext
from src.models import User
from src.utils import hash_password, verify_password
from config import ROLE_ADMIN, ROLE_LIBRARIAN, ROLE_MEMBER


class AuthManager:
    """Handles user authentication and authorization"""
    
    def __init__(self):
        self.current_user = None
    
    def login(self, username, password):
        """Authenticate user and return user object"""
        with DatabaseContext() as db:
            query = """
                SELECT * FROM users 
                WHERE username = ? AND is_active = 1
            """
            row = db.fetch_one(query, (username,))
            
            if row is None:
                return None, "Invalid username or password"
            
            user = User.from_db_row(row)
            
            if not verify_password(password, user.password_hash):
                return None, "Invalid username or password"
            
            self.current_user = user
            return user, "Login successful"
    
    def logout(self):
        """Logout current user"""
        self.current_user = None
    
    def is_authenticated(self):
        """Check if user is authenticated"""
        return self.current_user is not None
    
    def get_current_user(self):
        """Get current authenticated user"""
        return self.current_user
    
    def has_role(self, role):
        """Check if current user has specific role"""
        if not self.is_authenticated():
            return False
        return self.current_user.role == role
    
    def is_admin(self):
        """Check if current user is admin"""
        return self.has_role(ROLE_ADMIN)
    
    def is_librarian(self):
        """Check if current user is librarian"""
        return self.has_role(ROLE_LIBRARIAN)
    
    def is_member(self):
        """Check if current user is member"""
        return self.has_role(ROLE_MEMBER)
    
    def can_manage_users(self):
        """Check if user can manage other users"""
        return self.is_admin() or self.is_librarian()
    
    def can_manage_books(self):
        """Check if user can manage books"""
        return self.is_admin() or self.is_librarian()
    
    def can_manage_transactions(self):
        """Check if user can manage transactions"""
        return self.is_admin() or self.is_librarian()
    
    def register_user(self, username, password, full_name, email, phone, 
                     address, role=ROLE_MEMBER):
        """Register a new user"""
        # Validate role permissions
        if not self.is_authenticated():
            # Allow self-registration for members only
            if role != ROLE_MEMBER:
                return False, "Only members can self-register"
        else:
            # Admins can create any role, librarians can only create members
            if self.is_librarian() and role != ROLE_MEMBER:
                return False, "Librarians can only create member accounts"
        
        with DatabaseContext() as db:
            # Check if username already exists
            check_query = "SELECT user_id FROM users WHERE username = ?"
            if db.fetch_one(check_query, (username,)):
                return False, "Username already exists"
            
            # Check if email already exists
            if email:
                check_query = "SELECT user_id FROM users WHERE email = ?"
                if db.fetch_one(check_query, (email,)):
                    return False, "Email already registered"
            
            # Hash password
            password_hash = hash_password(password)
            
            # Insert new user
            insert_query = """
                INSERT INTO users (username, password_hash, full_name, email, 
                                 phone, address, role, is_active)
                VALUES (?, ?, ?, ?, ?, ?, ?, 1)
            """
            
            if db.execute(insert_query, (username, password_hash, full_name, 
                                        email, phone, address, role)):
                return True, "User registered successfully"
            else:
                return False, "Failed to register user"
    
    def change_password(self, user_id, old_password, new_password):
        """Change user password"""
        with DatabaseContext() as db:
            # Get current password hash
            query = "SELECT password_hash FROM users WHERE user_id = ?"
            row = db.fetch_one(query, (user_id,))
            
            if not row:
                return False, "User not found"
            
            # Verify old password
            if not verify_password(old_password, row['password_hash']):
                return False, "Current password is incorrect"
            
            # Update password
            new_hash = hash_password(new_password)
            update_query = """
                UPDATE users 
                SET password_hash = ?, updated_at = CURRENT_TIMESTAMP 
                WHERE user_id = ?
            """
            
            if db.execute(update_query, (new_hash, user_id)):
                return True, "Password changed successfully"
            else:
                return False, "Failed to change password"
    
    def update_user_profile(self, user_id, full_name=None, email=None, 
                          phone=None, address=None):
        """Update user profile information"""
        updates = []
        params = []
        
        if full_name:
            updates.append("full_name = ?")
            params.append(full_name)
        
        if email:
            updates.append("email = ?")
            params.append(email)
        
        if phone:
            updates.append("phone = ?")
            params.append(phone)
        
        if address:
            updates.append("address = ?")
            params.append(address)
        
        if not updates:
            return False, "No updates provided"
        
        updates.append("updated_at = CURRENT_TIMESTAMP")
        params.append(user_id)
        
        with DatabaseContext() as db:
            query = f"UPDATE users SET {', '.join(updates)} WHERE user_id = ?"
            
            if db.execute(query, tuple(params)):
                return True, "Profile updated successfully"
            else:
                return False, "Failed to update profile"
    
    def deactivate_user(self, user_id):
        """Deactivate a user account"""
        if not self.can_manage_users():
            return False, "Insufficient permissions"
        
        with DatabaseContext() as db:
            query = """
                UPDATE users 
                SET is_active = 0, updated_at = CURRENT_TIMESTAMP 
                WHERE user_id = ?
            """
            
            if db.execute(query, (user_id,)):
                return True, "User deactivated successfully"
            else:
                return False, "Failed to deactivate user"
    
    def activate_user(self, user_id):
        """Activate a user account"""
        if not self.can_manage_users():
            return False, "Insufficient permissions"
        
        with DatabaseContext() as db:
            query = """
                UPDATE users 
                SET is_active = 1, updated_at = CURRENT_TIMESTAMP 
                WHERE user_id = ?
            """
            
            if db.execute(query, (user_id,)):
                return True, "User activated successfully"
            else:
                return False, "Failed to activate user"
    
    def get_user_by_id(self, user_id):
        """Get user by ID"""
        with DatabaseContext() as db:
            query = "SELECT * FROM users WHERE user_id = ?"
            row = db.fetch_one(query, (user_id,))
            return User.from_db_row(row)
    
    def get_user_by_username(self, username):
        """Get user by username"""
        with DatabaseContext() as db:
            query = "SELECT * FROM users WHERE username = ?"
            row = db.fetch_one(query, (username,))
            return User.from_db_row(row)
    
    def get_all_users(self, role=None, active_only=True):
        """Get all users, optionally filtered by role and status"""
        with DatabaseContext() as db:
            query = "SELECT * FROM users WHERE 1=1"
            params = []
            
            if role:
                query += " AND role = ?"
                params.append(role)
            
            if active_only:
                query += " AND is_active = 1"
            
            query += " ORDER BY full_name"
            
            rows = db.fetch_all(query, tuple(params) if params else None)
            return [User.from_db_row(row) for row in rows]
