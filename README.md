# Encrypted Campus Suggestion Box

A secure web application where students and staff can submit campus suggestions with end-to-end encryption protection.

## Features

- **Secure Authentication**: User registration and login with password hashing (bcrypt)
- **Data Encryption**: All suggestions are encrypted using AES encryption before storage
- **Access Control**: Users can only view, edit, and delete their own suggestions
- **Admin Panel**: Professional admin interface to view and respond to all suggestions
- **CRUD Operations**: Create, Read, Update, and Delete suggestions
- **Modern UI**: Beautiful, responsive web interface

## Security Features

1. **Password Hashing**: Passwords are hashed using bcrypt (one-way hashing, cannot be recovered)
2. **Password Strength**: Passwords must be at least 8 characters with uppercase, lowercase, number, and special character
3. **AES Encryption**: Suggestion content is encrypted using Fernet (AES-128 in CBC mode)
4. **Secure Key Storage**: Encryption key is stored securely on the server
5. **Access Control**: Users can only access their own data
6. **Admin Authentication**: Separate admin login with role-based access

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Admin User
Run this Python script to create an admin account:

```python
from flask import Flask
from database import db, init_db
from auth import create_user

app = Flask(__name__)
app.secret_key = 'temp-key'
init_db(app)

with app.app_context():
    admin_user, error = create_user(
        username="admin",
        email="admin@campus.edu", 
        password="Admin123!",
        is_admin=True
    )
    if admin_user:
        print("✅ Admin created: admin / Admin123!")
    else:
        print(f"❌ Error: {error}")
```

### 3. Run Application
```bash
python3 app.py
```

### 4. Access the Application
- **User Portal**: http://localhost:5000
- **Admin Portal**: http://localhost:5000/admin

## Default Admin Credentials
- **Username**: admin
- **Password**: Admin123!
- **Email**: admin@campus.edu

## Project Structure

```
.
├── app.py              # Main Flask application
├── config.py           # Configuration and encryption setup
├── database.py         # Database initialization
├── models.py           # Database models (User, Suggestion)
├── auth.py             # Authentication utilities (password hashing)
├── encryption.py       # Encryption utilities (AES encryption/decryption)
├── requirements.txt    # Python dependencies
├── schema.sql          # Database schema
├── static/
│   └── style.css      # CSS styling
└── templates/
    ├── base.html      # Base template
    ├── index.html     # User login page
    ├── register.html  # Registration page
    ├── dashboard.html # User dashboard
    ├── admin_login.html    # Admin login page
    └── admin_dashboard.html # Admin dashboard
```

## Usage

### For Users:
1. **Register**: Create account with strong password
2. **Login**: Access your dashboard
3. **Submit**: Create encrypted suggestions
4. **Manage**: View, edit, delete your suggestions
5. **Responses**: See admin responses to your suggestions

### For Admins:
1. **Login**: Access admin portal at `/admin`
2. **Dashboard**: View all user suggestions with details
3. **Respond**: Reply to suggestions with feedback
4. **Statistics**: Monitor suggestion metrics

## Security Notes

- The encryption key is generated automatically on first run
- In production, set the `ENCRYPTION_KEY` environment variable
- Change the `SECRET_KEY` in production
- The database uses SQLite for simplicity; consider PostgreSQL for production
- Admin passwords should be changed from default in production

## Technologies Used

- **Backend**: Python, Flask, SQLAlchemy
- **Database**: SQLite
- **Security**: bcrypt (password hashing), cryptography (AES encryption)
- **Frontend**: HTML, CSS

