"""
Test script for auth.py functions
This demonstrates how auth.py works
"""
from auth import hash_password, verify_password, create_user, authenticate_user
from database import db, init_db
from flask import Flask
from config import DATABASE_URI

# Create a Flask app context to test database functions
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
from database import db
db.init_app(app)

print("=" * 50)
print("Testing auth.py functions")
print("=" * 50)

with app.app_context():
    # Create database tables
    db.create_all()
    
    print("\n1. Testing password hashing:")
    print("-" * 50)
    password = "testpassword123"
    hashed = hash_password(password)
    print(f"Original password: {password}")
    print(f"Hashed password: {hashed[:50]}...")
    
    print("\n2. Testing password verification:")
    print("-" * 50)
    is_valid = verify_password(password, hashed)
    print(f"Password 'testpassword123' matches hash: {is_valid}")
    
    is_invalid = verify_password("wrongpassword", hashed)
    print(f"Password 'wrongpassword' matches hash: {is_invalid}")
    
    print("\n3. Testing user creation:")
    print("-" * 50)
    user,error = create_user("testuser", "test@example.com", "Testpass123")
    if user:
        print(f"✓ User created: {user.username} (ID: {user.id})")
    else:
        print("✗ User already exists or creation failed")
    
    print("\n4. Testing user authentication:")
    print("-" * 50)
    authenticated = authenticate_user("testuser", "testpass123")
    if authenticated:
        print(f"✓ Authentication successful: {authenticated.username}")
    else:
        print("✗ Authentication failed")
    
    wrong_auth = authenticate_user("testuser", "wrongpass")
    if wrong_auth:
        print(f"✓ Authentication successful: {wrong_auth.username}")
    else:
        print("✗ Authentication failed (expected - wrong password)")

print("\n" + "=" * 50)
print("Test completed!")
print("=" * 50)
print("\nNote: auth.py is a module used by app.py")
print("To run the full application, use: python app.py")

