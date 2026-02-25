# How to Run the Backend - Step by Step Guide

## Prerequisites
- Python 3.7 or higher installed
- pip (Python package installer)

## Step 1: Open Terminal/Command Prompt

**Windows:**
- Press `Win + R`, type `cmd` and press Enter
- OR search for "Command Prompt" in Start menu
- OR right-click in the project folder and select "Open in Terminal"

**Navigate to your project folder:**
```bash
cd C:\Users\Hello\Desktop\colleection\amir
```

## Step 2: Install Dependencies

Run this command to install all required packages:
```bash
pip install -r requirements.txt
```

**What this installs:**
- Flask (web framework)
- Flask-SQLAlchemy (database)
- bcrypt (password hashing)
- cryptography (AES encryption)

**If you get an error:**
- Try: `python -m pip install -r requirements.txt`
- Or: `py -m pip install -r requirements.txt`

## Step 3: Run the Application

Simply run:
```bash
python app.py
```

**You should see output like:**
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

## Step 4: Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

OR

```
http://127.0.0.1:5000
```

## What Happens When You Run `python app.py`:

1. ✅ Flask starts the web server
2. ✅ Database is created automatically (`campus_suggestions.db`)
3. ✅ Encryption key is generated automatically
4. ✅ All routes are registered:
   - `/` - Login page
   - `/register` - Registration page
   - `/login` - Login handler
   - `/dashboard` - User dashboard
   - `/suggestions/create` - Create suggestion
   - `/suggestions/<id>/update` - Update suggestion
   - `/suggestions/<id>/delete` - Delete suggestion
5. ✅ Server listens on port 5000

## Quick Start (One Command)

**Windows - Double click:**
- Double-click `run.bat` file

**Or in terminal:**
```bash
python app.py
```

## Troubleshooting

### Error: "ModuleNotFoundError: No module named 'flask'"
**Solution:** Install dependencies first:
```bash
pip install -r requirements.txt
```

### Error: "Port 5000 is already in use"
**Solution:** Change the port in `app.py` (line 190):
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```
Then access: `http://localhost:5001`

### Error: "TemplateNotFound"
**Solution:** Make sure you're running from the project root folder where `templates/` and `static/` folders exist.

### Error: "No such file or directory"
**Solution:** Make sure you're in the correct directory:
```bash
cd C:\Users\Hello\Desktop\colleection\amir
```

## Stopping the Server

Press `Ctrl + C` in the terminal to stop the server.

## Testing the Backend

1. **Register a user:**
   - Go to http://localhost:5000
   - Click "Register here"
   - Fill in username, email, password
   - Submit

2. **Login:**
   - Enter username and password
   - Click "Login"

3. **Create a suggestion:**
   - After login, you'll see the dashboard
   - Type a suggestion and click "Submit Suggestion"

4. **View/Edit/Delete:**
   - Your suggestions appear below
   - Click "Edit" to modify
   - Click "Delete" to remove

## Backend Files Explained

- **app.py** - Main file (RUN THIS!)
- **auth.py** - Password hashing (used by app.py)
- **encryption.py** - AES encryption (used by app.py)
- **models.py** - Database tables (used by app.py)
- **database.py** - Database setup (used by app.py)
- **config.py** - Settings (used by app.py)

**You only need to run `app.py` - it uses all other files automatically!**

