"""
Main Flask application for Encrypted Campus Suggestion Box
"""
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from database import db, init_db
from models import User, Suggestion
from auth import create_user, authenticate_user, validate_password_strength
from encryption import encrypt_content, decrypt_content
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Initialize database
init_db(app)

# Helper function to check if user is logged in
def require_login():
    """Check if user is logged in, redirect to login if not"""
    if 'user_id' not in session:
        return redirect(url_for('index'))

@app.route('/')
def index():
    """Login page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validation
        if not username or not email or not password:
            flash('All fields are required', 'error')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('register.html')
        
        # Create user
        user, error_msg = create_user(username, email, password)
        if user:
            flash('Registration successful! Please log in.', 'success')
            return redirect(url_for('index'))
        else:
            flash(error_msg, 'error')
            return render_template('register.html')
    
    return render_template('register.html')

@app.route('/login', methods=['POST'])
def login():
    """User login"""
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')
    
    if not username or not password:
        flash('Username and password are required', 'error')
        return redirect(url_for('index'))
    
    user = authenticate_user(username, password)
    if user:
        session['user_id'] = user.id
        session['username'] = user.username
        flash('Login successful!', 'success')
        return redirect(url_for('dashboard'))
    else:
        flash('Invalid username or password', 'error')
        return redirect(url_for('index'))

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    """User dashboard showing their suggestions"""
    if 'user_id' not in session:
        return redirect(url_for('index'))
    
    user_id = session['user_id']
    suggestions = Suggestion.query.filter_by(user_id=user_id).order_by(Suggestion.created_at.desc()).all()
    
    # Decrypt suggestions for display
    decrypted_suggestions = []
    for suggestion in suggestions:
        try:
            decrypted_content = decrypt_content(suggestion.encrypted_content)
            decrypted_suggestions.append({
                'id': suggestion.id,
                'content': decrypted_content,
                'admin_response': suggestion.admin_response,
                'response_date': suggestion.response_date.strftime('%Y-%m-%d %H:%M:%S') if suggestion.response_date else None,
                'created_at': suggestion.created_at.strftime('%Y-%m-%d %H:%M:%S'),
                'updated_at': suggestion.updated_at.strftime('%Y-%m-%d %H:%M:%S')
            })
        except Exception as e:
            # If decryption fails, skip this suggestion
            continue
    
    return render_template('dashboard.html', suggestions=decrypted_suggestions, username=session.get('username'))

@app.route('/suggestions/create', methods=['POST'])
def create_suggestion():
    """Create a new suggestion"""
    if 'user_id' not in session:
        return redirect(url_for('index'))
    
    content = request.form.get('content', '').strip()
    if not content:
        flash('Suggestion content cannot be empty', 'error')
        return redirect(url_for('dashboard'))
    
    # Encrypt the content before storing
    encrypted_content = encrypt_content(content)
    
    suggestion = Suggestion(
        user_id=session['user_id'],
        encrypted_content=encrypted_content
    )
    db.session.add(suggestion)
    db.session.commit()
    
    flash('Suggestion created successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/suggestions/<int:suggestion_id>/update', methods=['POST'])
def update_suggestion(suggestion_id):
    """Update an existing suggestion (only by owner)"""
    if 'user_id' not in session:
        return redirect(url_for('index'))
    
    suggestion = Suggestion.query.get_or_404(suggestion_id)
    
    # Access control: only the owner can update
    if suggestion.user_id != session['user_id']:
        flash('You do not have permission to update this suggestion', 'error')
        return redirect(url_for('dashboard'))
    
    content = request.form.get('content', '').strip()
    if not content:
        flash('Suggestion content cannot be empty', 'error')
        return redirect(url_for('dashboard'))
    
    # Encrypt the updated content
    suggestion.encrypted_content = encrypt_content(content)
    suggestion.updated_at = datetime.utcnow()
    db.session.commit()
    
    flash('Suggestion updated successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/suggestions/<int:suggestion_id>/delete', methods=['POST'])
def delete_suggestion(suggestion_id):
    """Delete a suggestion (only by owner)"""
    if 'user_id' not in session:
        return redirect(url_for('index'))
    
    suggestion = Suggestion.query.get_or_404(suggestion_id)
    
    # Access control: only the owner can delete
    if suggestion.user_id != session['user_id']:
        flash('You do not have permission to delete this suggestion', 'error')
        return redirect(url_for('dashboard'))
    
    db.session.delete(suggestion)
    db.session.commit()
    
    flash('Suggestion deleted successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/admin')
def admin_login():
    """Admin login page"""
    if 'admin_id' in session:
        return redirect(url_for('admin_dashboard'))
    return render_template('admin_login.html')

@app.route('/admin/login', methods=['POST'])
def admin_login_post():
    """Admin login handler"""
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')
    
    if not username or not password:
        flash('Username and password are required', 'error')
        return redirect(url_for('admin_login'))
    
    user = authenticate_user(username, password)
    if user and user.is_admin:
        session['admin_id'] = user.id
        session['admin_username'] = user.username
        flash('Admin login successful!', 'success')
        return redirect(url_for('admin_dashboard'))
    else:
        flash('Invalid admin credentials', 'error')
        return redirect(url_for('admin_login'))

@app.route('/admin/logout')
def admin_logout():
    """Admin logout"""
    session.pop('admin_id', None)
    session.pop('admin_username', None)
    flash('Admin logged out', 'info')
    return redirect(url_for('admin_login'))

@app.route('/admin/dashboard')
def admin_dashboard():
    """Admin dashboard showing all suggestions"""
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    suggestions = Suggestion.query.join(User).order_by(Suggestion.created_at.desc()).all()
    
    # Decrypt suggestions for display
    decrypted_suggestions = []
    for suggestion in suggestions:
        try:
            decrypted_content = decrypt_content(suggestion.encrypted_content)
            decrypted_suggestions.append({
                'id': suggestion.id,
                'content': decrypted_content,
                'username': suggestion.user.username,
                'email': suggestion.user.email,
                'admin_response': suggestion.admin_response,
                'response_date': suggestion.response_date.strftime('%Y-%m-%d %H:%M:%S') if suggestion.response_date else None,
                'created_at': suggestion.created_at.strftime('%Y-%m-%d %H:%M:%S'),
                'updated_at': suggestion.updated_at.strftime('%Y-%m-%d %H:%M:%S')
            })
        except Exception as e:
            continue
    
    return render_template('admin_dashboard.html', suggestions=decrypted_suggestions, admin_username=session.get('admin_username'))

@app.route('/admin/respond/<int:suggestion_id>', methods=['POST'])
def admin_respond(suggestion_id):
    """Admin response to suggestion"""
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    suggestion = Suggestion.query.get_or_404(suggestion_id)
    response = request.form.get('response', '').strip()
    
    if not response:
        flash('Response cannot be empty', 'error')
        return redirect(url_for('admin_dashboard'))
    
    suggestion.admin_response = response
    suggestion.response_date = datetime.utcnow()
    db.session.commit()
    
    flash('Response added successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

