import hashlib

password = "admin123"

hash_object = hashlib.sha256(password.encode())
hashed_password = hash_object.hexdigest()

print("Original Password:", password)
print("SHA-256 Hash:", hashed_password)