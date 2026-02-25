"""
Encryption utilities for protecting suggestion data
"""
from config import cipher_suite

def encrypt_content(content):
    """
    Encrypt suggestion content using AES encryption (Fernet)
    
    Args:
        content (str): Plain text content to encrypt
        
    Returns:
        str: Encrypted content as base64-encoded string
    """
    if not content:
        return None
    encrypted_bytes = cipher_suite.encrypt(content.encode('utf-8'))
    return encrypted_bytes.decode('utf-8')

def decrypt_content(encrypted_content):
    """
    Decrypt suggestion content using AES decryption
    
    Args:
        encrypted_content (str): Encrypted content as base64-encoded string
        
    Returns:
        str: Decrypted plain text content
    """
    if not encrypted_content:
        return None
    try:
        decrypted_bytes = cipher_suite.decrypt(encrypted_content.encode('utf-8'))
        return decrypted_bytes.decode('utf-8')
    except Exception as e:
        raise ValueError(f"Decryption failed: {str(e)}")

