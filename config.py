"""
Configuration file for the Encrypted Campus Suggestion Box
"""
import os
from cryptography.fernet import Fernet

# Flask configuration
SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
DATABASE_URI = 'sqlite:///campus_suggestions.db'

# Encryption key for AES (Fernet uses AES-128 in CBC mode)
# In production, this should be loaded from environment variables or a secure key management service
# Generate a key if not provided
if os.environ.get('ENCRYPTION_KEY'):
    ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY')
else:
    # Generate a new key and save it (in production, use a key management service)
    ENCRYPTION_KEY = Fernet.generate_key().decode()

# Initialize Fernet cipher suite
try:
    cipher_suite = Fernet(ENCRYPTION_KEY.encode())
except Exception:
    # If key is invalid, generate a new one
    new_key = Fernet.generate_key()
    cipher_suite = Fernet(new_key)
    ENCRYPTION_KEY = new_key.decode()

