"""
Authentication utilities for password hashing and verification
"""
import bcrypt
import re
from models import User
from database import db

def validate_password_strength(password):
    """
    Validate password strength
    
    Args:
        password (str): Plain text password
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    
    if not re.search(r'\d', password):
        return False, "Password must contain at least one number"
    
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "Password must contain at least one special character"
    
    return True, ""

def hash_password(password):
    """
    Hash a password using bcrypt
    
    Args:
        password (str): Plain text password
        
    Returns:
        str: Hashed password
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(password, password_hash):
    """
    Verify a password against its hash
    
    Args:
        password (str): Plain text password to verify
        password_hash (str): Hashed password from database
        
    Returns:
        bool: True if password matches, False otherwise
    """
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))

def create_user(username, email, password, is_admin=False):
    """
    Create a new user with hashed password
    
    Args:
        username (str): Username
        email (str): Email address
        password (str): Plain text password
        is_admin (bool): Whether user is admin
        
    Returns:
        tuple: (User object or None, error_message)
    """
    # Validate password strength
    is_valid, error_msg = validate_password_strength(password)
    if not is_valid:
        return None, error_msg
    
    # Check if user already exists
    if User.query.filter_by(username=username).first():
        return None, "Username already exists"
    if User.query.filter_by(email=email).first():
        return None, "Email already exists"
    
    # Hash password
    password_hash = hash_password(password)
    
    # Create user
    user = User(username=username, email=email, password_hash=password_hash, is_admin=is_admin)
    db.session.add(user)
    db.session.commit()
    return user, ""

def authenticate_user(username, password):
    """
    Authenticate a user by username and password
    
    Args:
        username (str): Username
        password (str): Plain text password
        
    Returns:
        User: User object if authentication successful, None otherwise
    """
    user = User.query.filter_by(username=username).first()
    if user and verify_password(password, user.password_hash):
        return user
    return None

