from werkzeug.security import generate_password_hash

# Generate a secure password hash for 'admin123'
password_hash = generate_password_hash('admin123')
print(f"Replace the hash in USERS dict with: '{password_hash}'")