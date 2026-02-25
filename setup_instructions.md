# Setup Instructions - Encrypted Campus Suggestion Box

## Step 1: Install Python Dependencies

Open your terminal/command prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- Flask-SQLAlchemy (database ORM)
- bcrypt (password hashing)
- cryptography (AES encryption)
- python-dotenv (environment variables)

## Step 2: Run the Application

Simply run:

```bash
python app.py
```

The application will:
- Create the database automatically (campus_suggestions.db)
- Generate an encryption key automatically
- Start the web server on http://localhost:5000

## Step 3: Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

## Step 4: Use the Application

1. **Register**: Click "Register here" to create a new account
2. **Login**: Use your username and password to log in
3. **Create Suggestions**: Submit campus suggestions (they'll be encrypted automatically)
4. **View/Edit/Delete**: Manage your suggestions from the dashboard

## Troubleshooting

### If you get "pip not found":
- Make sure Python is installed
- Try: `python -m pip install -r requirements.txt`

### If you get port already in use:
- Change the port in `app.py` (line 120): `app.run(debug=True, host='0.0.0.0', port=5001)`

### If database errors occur:
- Delete `campus_suggestions.db` and restart the application
- The database will be recreated automatically

## File Structure Explanation

All files work together:
- **app.py** - Main application (connects everything)
- **auth.py** - Handles login/registration
- **encryption.py** - Encrypts/decrypts suggestions
- **models.py** - Database table definitions
- **database.py** - Database setup
- **config.py** - Configuration settings
- **templates/** - HTML pages
- **static/** - CSS styling

You don't need to merge anything - just run `python app.py` and everything will work together!

