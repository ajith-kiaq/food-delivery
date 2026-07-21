from app.core.password import hash_password

password = "Password@123"

hashed = hash_password(password)

print("Original :", password)
print("Hashed   :", hashed)